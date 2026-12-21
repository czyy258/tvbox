#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""OK影视 / TVBox 配置「线上体检」：下载 JAR 对 MD5、核对 csp 类名，并实测采集站 / 直播 / 扩展接口。

只探测「能不能连、返回对不对」，不判断视频内容。结果只代表你当前这台机器的网络。
只用 Python 标准库。

用法:
    python tools/probe.py                    # 检查仓库根目录的 config-20cat.json
    python tools/probe.py --timeout 20       # 网络慢就把超时调大（秒）
    python tools/probe.py 其它配置.json
"""
import argparse
import hashlib
import io
import json
import re
import ssl
import sys
import time
import urllib.error
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

try:
    sys.stdout.reconfigure(errors="replace")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent.parent
UA_OK = "okhttp/3.12.11"
UA_BROWSER = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
              "(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36")
CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE


def fetch(url, ua=UA_OK, timeout=15, limit=8_000_000):
    req = urllib.request.Request(
        url, headers={"User-Agent": ua, "Accept": "*/*", "Accept-Encoding": "identity"})
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
            body = r.read(limit)
            return r.status, int((time.time() - t0) * 1000), body, None
    except urllib.error.HTTPError as e:
        return e.code, int((time.time() - t0) * 1000), e.read(4000) or b"", f"HTTP {e.code}"
    except Exception as e:
        return None, int((time.time() - t0) * 1000), b"", str(e)[:140]


def split_jar(ref):
    """'url;md5;hash' -> (url, md5)"""
    if ";md5;" in ref:
        url, md5 = ref.rsplit(";md5;", 1)
        return url.strip(), md5.strip().lower()
    return ref.strip(), None


def short(text, n=110):
    text = re.sub(r"\s+", " ", str(text))
    return text[:n]


def probe_one_jar(ref, sites, timeout):
    """下载一个 JAR，返回 dict：ok/md5_ok/dex/err。"""
    url, expected = split_jar(ref)
    status, ms, body, err = fetch(url, timeout=timeout, limit=30_000_000)
    out = {"ref": ref, "url": url, "status": status, "ms": ms, "size": len(body),
           "md5_ok": None, "dex": b"", "err": err}
    if status != 200 or not body:
        return out
    md5 = hashlib.md5(body).hexdigest()
    out["md5"] = md5
    if expected:
        out["md5_ok"] = (md5 == expected)
    try:
        with zipfile.ZipFile(io.BytesIO(body)) as z:
            names = z.namelist()
            # 普通 dex 在 classes.dex；加固版在 classes.dex + assets/*.guard（类名看 classes.dex 的引用即可）
            out["dex"] = z.read("classes.dex") if "classes.dex" in names else b""
            out["entries"] = names
            out["is_zip"] = True
    except Exception as e:
        out["err"] = f"不是有效 zip/jar：{e}"
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("config", nargs="?", default=str(ROOT / "config-20cat.json"))
    ap.add_argument("--timeout", type=int, default=15)
    ap.add_argument("--workers", type=int, default=12)
    args = ap.parse_args()

    cfg = json.loads(Path(args.config).read_text(encoding="utf-8-sig"))
    sites = [s for s in cfg.get("sites", []) if isinstance(s, dict)]
    spider = str(cfg.get("spider", "") or "").strip()
    timeout = args.timeout

    print(f"配置：{args.config}")
    print(f"开始时间：{time.strftime('%Y-%m-%d %H:%M:%S')}  超时：{timeout}s\n")

    # ---------- 1) JAR：哪些站点用哪个 jar ----------
    by_jar = {}
    for s in sites:
        api = str(s.get("api", ""))
        if not api.startswith("csp_"):
            continue
        ref = str(s.get("jar") or spider).strip()
        by_jar.setdefault(ref, []).append(s)

    # ---------- 2) 其余网络探测任务 ----------
    cms_sites = [s for s in sites if s.get("type") == 1 and str(s.get("api", "")).startswith(("http://", "https://"))]
    ext_tasks, live_tasks, parse_tasks = [], [], []
    for s in sites:
        ext = s.get("ext")
        if isinstance(ext, str) and ext.startswith(("http://", "https://")):
            ext_tasks.append((s, ext))
        elif isinstance(ext, dict):
            for v in ext.values():
                if isinstance(v, str) and v.startswith(("http://", "https://")):
                    ext_tasks.append((s, v))
    for live in cfg.get("lives", []):
        live_tasks.append(live)
    for p in cfg.get("parses", []):
        parse_tasks.append(p)

    print("== ① JAR（spider）校验 ==")
    jars = {}
    if by_jar:
        with ThreadPoolExecutor(max_workers=min(args.workers, len(by_jar))) as ex:
            futs = {ref: ex.submit(probe_one_jar, ref, ss, timeout) for ref, ss in by_jar.items()}
            for ref, f in futs.items():
                jars[ref] = f.result()

    jar_ok = 0
    for ref, info in jars.items():
        users = by_jar[ref]
        if info.get("status") != 200 or not info.get("dex"):
            print(f"[FAIL] JAR {split_jar(ref)[0][:90]}")
            if info.get("err"):
                print(f"       {info['err']}")
            # 类名未知
            for s in users:
                s["_cls_ok"] = None
            continue
        ok = info.get("md5_ok")
        if ok is not False:
            jar_ok += 1
        dex = info["dex"]
        good = bad = 0
        for s in users:
            cls = str(s.get("api", ""))[4:]
            needle = ("Lcom/github/catvod/spider/%s;" % cls).encode("ascii", "replace")
            if needle in dex:
                s["_cls_ok"] = True
                good += 1
            else:
                s["_cls_ok"] = False
                bad += 1
        md5_txt = "md5 ✔" if ok else ("md5 ✘(期望 %s 实际 %s)" % (split_jar(ref)[1], info.get("md5")))
        print(f"[{'OK' if ok is not False and bad == 0 else 'FAIL'}] {info['size']:,} B  {md5_txt}  "
              f"{good}/{len(users)} 个类名命中  {split_jar(ref)[0][:88]}")
        for s in users:
            if s.get("_cls_ok") is False:
                print(f"       ✘ {s.get('name')} → api={s.get('api')} 在这个 JAR 的 classes.dex 里找不到")
    if not by_jar:
        print("(没有 csp_ 站点，跳过)")

    print("\n== ② 采集站（type 1，请求 ?ac=list）==")
    def do_cms(s):
        api = str(s["api"]).strip()
        url = api + ("&ac=list" if "?" in api else "?ac=list")
        st, ms, body, err = fetch(url, timeout=timeout, limit=500_000)
        count, note = None, err
        if st == 200:
            try:
                data = json.loads(body.decode("utf-8", "replace"))
                lst = data.get("list") or []
                count = len(lst)
                note = "" if lst else "list 为空"
            except Exception as e:
                note = f"返回不是 JSON：{short(body.decode('utf-8', 'replace'), 80)}"
        return s, st, ms, count, note, url

    if cms_sites:
        with ThreadPoolExecutor(max_workers=min(args.workers, len(cms_sites))) as ex:
            for s, st, ms, count, note, url in ex.map(do_cms, cms_sites):
                ok = st == 200 and count
                extra = f"list={count}" if count is not None else (note or "")
                print(f"[{'OK' if ok else 'FAIL'}] {s.get('name'):14} HTTP {st} {ms:>5}ms {extra}  {url}")
    else:
        print("(无)")

    print("\n== ③ 扩展接口（csp 站点 ext）==")
    def do_ext(t):
        s, url = t
        st, ms, body, err = fetch(url, ua=UA_OK, timeout=timeout, limit=1_000_000)
        desc = ""
        if st == 200:
            text = body.decode("utf-8", "replace").lstrip()
            if text.startswith("{") or text.startswith("["):
                try:
                    j = json.loads(text)
                    desc = "JSON"
                except Exception:
                    desc = "疑似 JSON（解析失败）"
            else:
                desc = short(re.sub(r"<[^>]+>", " ", body.decode("utf-8", "replace")), 70)
        return s, url, st, ms, len(body), desc, err

    if ext_tasks:
        with ThreadPoolExecutor(max_workers=min(args.workers, len(ext_tasks))) as ex:
            for s, url, st, ms, size, desc, err in ex.map(do_ext, ext_tasks):
                mark = "OK" if st == 200 else "FAIL"
                print(f"[{mark}] {s.get('name'):14} HTTP {st} {ms:>5}ms {size:>8} B  {url[:80]}")
                if desc or err:
                    print(f"       → {err or desc}")
    else:
        print("(无)")

    print("\n== ④ 直播 ==")
    def do_live(l):
        url = str(l.get("url", ""))
        ua = str(l.get("ua") or UA_OK).strip()
        st, ms, body, err = fetch(url, ua=ua, timeout=timeout, limit=2_000_000)
        m3u = body.lstrip().startswith(b"#EXTM3U")
        return l, st, ms, len(body), m3u, err

    if live_tasks:
        with ThreadPoolExecutor(max_workers=min(args.workers, len(live_tasks))) as ex:
            for l, st, ms, size, m3u, err in ex.map(do_live, live_tasks):
                mark = "OK" if st == 200 and size > 0 else "FAIL"
                print(f"[{mark}] {l.get('name'):14} HTTP {st} {ms:>5}ms {size:>8} B  "
                      f"{'#EXTM3U ✔' if m3u else '非 m3u/txt?'}  {str(l.get('url'))[:70]}")
                if err:
                    print(f"       {err}")
    else:
        print("(无)")

    print("\n== ⑤ 解析（parses，仅测域名连通性）==")
    def do_parse(p):
        st, ms, body, err = fetch(str(p.get("url", "")), ua=UA_BROWSER, timeout=timeout, limit=100_000)
        return p, st, ms, err

    if parse_tasks:
        with ThreadPoolExecutor(max_workers=min(args.workers, len(parse_tasks))) as ex:
            for p, st, ms, err in ex.map(do_parse, parse_tasks):
                mark = "OK" if st else "FAIL"
                print(f"[{mark}] 解析「{p.get('name')}」 HTTP {st} {ms:>5}ms  {err or ''}")
    else:
        print("(无)")

    # 总表：类名异常
    print("\n== 小结 ==")
    bad_cls = [s for s in sites if s.get("_cls_ok") is False]
    print(f"JAR 文件：{jar_ok}/{len(jars)} 个通过下载+MD5 校验")
    print(f"csp 站点类名：{sum(1 for s in sites if s.get('_cls_ok') is True)} 个命中，"
          f"{len(bad_cls)} 个找不到")
    if bad_cls:
        for s in bad_cls:
            print(f"  ✘ {s.get('key')} {s.get('name')} api={s.get('api')}")
    print("提示：采集站 / 扩展接口 / 直播 / 解析的探测结果只代表本机网络，"
          "电视上以实际打开为准。")


if __name__ == "__main__":
    main()
