#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""OK影视 / TVBox 配置离线自检：JSON 语法 + 必填字段 + key 唯一 + JAR 引用格式。

只用 Python 标准库，本地和 GitHub Actions 都能跑。不联网。

用法:
    python tools/validate.py                 # 默认检查仓库根目录的 config-20cat.json
    python tools/validate.py 其它配置.json
"""
import json
import re
import sys
from pathlib import Path

# Windows 控制台默认可能是 GBK，输出 ✅ / ┃ 之类的字符会崩，这里兜一下
try:
    sys.stdout.reconfigure(errors="replace")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CONFIG = ROOT / "config-20cat.json"

ALLOWED_TOP = {
    "sites", "lives", "parses", "flags", "doh", "rules", "ijk", "ads",
    "spider", "wallpaper", "logo", "warningText", "notice", "header", "headers",
}
SITE_TYPES = {0, 1, 3}
PARSE_TYPES = {0, 1, 2, 3}
MD5_RE = re.compile(r"^[0-9a-fA-F]{32}$")


def check_jar_ref(ref, what, errors, warns):
    """JAR 引用形如：url;md5;32位十六进制。"""
    ref = str(ref or "").strip()
    if not ref:
        return
    if ";md5;" in ref:
        url, md5 = ref.rsplit(";md5;", 1)
        if not url.startswith(("http://", "https://")):
            errors.append(f"{what} 的 JAR 地址不是 http(s)：{url[:80]}")
        if not MD5_RE.match(md5):
            errors.append(f"{what} 的 JAR md5 不是 32 位十六进制：{md5!r}")
    elif not ref.startswith(("http://", "https://")):
        errors.append(f"{what} 的 JAR 引用格式不对：{ref[:80]}")
    else:
        warns.append(f"{what} 的 JAR 没写 ;md5;…… 校验值，App 不会校验完整性（能用但不够稳）")


def check(path: Path) -> int:
    errors, warns = [], []

    try:
        raw = path.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf"):
            warns.append("文件带 UTF-8 BOM，部分 App 可能解析失败（建议去掉）")
        cfg = json.loads(raw.decode("utf-8-sig"))
    except FileNotFoundError:
        print(f"::error::找不到文件 {path}")
        return 1
    except json.JSONDecodeError as e:
        print(f"::error::JSON 语法错误：第 {e.lineno} 行第 {e.colno} 列 → {e.msg}")
        print("常见原因：中文逗号、// 注释、最后一项多了逗号、引号没配对")
        return 1

    if not isinstance(cfg, dict):
        print("::error::顶层必须是对象 {}，不能是数组")
        return 1

    unknown = set(cfg) - ALLOWED_TOP
    if unknown:
        warns.append(f"存在未知的顶层字段（会被 App 忽略）：{sorted(unknown)}")

    spider = str(cfg.get("spider", "") or "").strip()
    if spider:
        check_jar_ref(spider, "根级 spider", errors, warns)

    sites = cfg.get("sites", [])
    if not isinstance(sites, list):
        errors.append("sites 必须是数组")
        sites = []

    keys, apis = [], []
    for i, s in enumerate(sites, 1):
        if not isinstance(s, dict):
            errors.append(f"第 {i} 个站点不是对象")
            continue
        name = s.get("name", f"#{i}")
        key = s.get("key")
        keys.append(key)
        if not key or not name:
            errors.append(f"第 {i} 个站点缺 key 或 name")
        if s.get("type") not in SITE_TYPES:
            errors.append(f"站点「{name}」type={s.get('type')} 非法（只能是 0/1/3）")
        api = str(s.get("api", "")).strip()
        apis.append(api)
        if not api:
            errors.append(f"站点「{name}」没有 api")
        elif not api.startswith(("http://", "https://", "csp_", "py_")):
            errors.append(f"站点「{name}」api 不是合法地址：{api}")
        if api.startswith("csp_"):
            if s.get("type") != 3:
                errors.append(f"站点「{name}」是 csp_ 爬虫源，type 应为 3")
            jar = s.get("jar")
            if jar:
                check_jar_ref(jar, f"站点「{name}」的 jar", errors, warns)
            elif not spider:
                errors.append(f"站点「{name}」是 csp_ 源，但既没有自己的 jar，根级 spider 也是空的")
        for k in ("searchable", "quickSearch", "filterable", "changeable"):
            if k in s and s[k] not in (0, 1):
                warns.append(f"站点「{name}」的 {k} 建议写 0 或 1（当前 {s[k]!r}）")
        ext = s.get("ext")
        if isinstance(ext, dict) and not ext:
            warns.append(f"站点「{name}」的 ext 是个空对象")

    dup = {k for k in keys if k and keys.count(k) > 1}
    if dup:
        errors.append(f"站点 key 重复：{sorted(dup)}（key 必须唯一）")
    dup_api = {a for a in apis if a and apis.count(a) > 1}
    if dup_api:
        warns.append(f"有站点用了相同的 api：{sorted(dup_api)}")

    for i, l in enumerate(cfg.get("lives", []), 1):
        if not isinstance(l, dict):
            errors.append(f"第 {i} 路直播不是对象")
            continue
        name = l.get("name", f"#{i}")
        url = str(l.get("url", ""))
        if l.get("type") not in (0, 1):
            errors.append(f"直播「{name}」type 非法（0/1）")
        if not url.startswith(("http://", "https://", "proxy://")):
            errors.append(f"直播「{name}」url 必须是 http(s):// 或 proxy:// 开头")

    for i, p in enumerate(cfg.get("parses", []), 1):
        if not isinstance(p, dict):
            errors.append(f"第 {i} 条解析不是对象")
            continue
        name = p.get("name", f"#{i}")
        if p.get("type") not in PARSE_TYPES:
            errors.append(f"解析「{name}」type 非法（0/1/2/3）")
        if not str(p.get("url", "")).startswith(("http://", "https://")):
            errors.append(f"解析「{name}」url 必须是 http(s):// 开头")

    flags = cfg.get("flags", [])
    if not isinstance(flags, list):
        errors.append("flags 必须是数组")
        flags = []

    quick = sum(1 for s in sites if isinstance(s, dict) and s.get("quickSearch") == 1)
    if quick > 10:
        warns.append(f"quickSearch 开了 {quick} 个，搜索时并发请求多、容易变慢；"
                     "可以把不常用的改成 0（仍可被完整搜索）")

    csp = sum(1 for s in sites if isinstance(s, dict) and str(s.get("api", "")).startswith("csp_"))
    print(f"配置：{path}")
    print(f"站点 {len(sites)} 个（爬虫 {csp} / 采集 {len(sites) - csp}） | "
          f"直播 {len(cfg.get('lives', []))} 路 | 解析 {len(cfg.get('parses', []))} 条 | "
          f"flags {len(flags)} 个 | quickSearch {quick} 个")

    for w in warns:
        print(f"::warning::{w}")
    for e in errors:
        print(f"::error::{e}")

    if errors:
        print(f"\n[FAIL] 有 {len(errors)} 个错误，App 可能加载失败或部分功能不可用")
        return 1
    print("\n[OK] 通过：配置结构没问题")
    return 0


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else str(DEFAULT_CONFIG)
    sys.exit(check(Path(arg)))
