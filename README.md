# OK影视自用配置 · 9 源 · 不卡 / 秒播 / 少儿儿歌

**2026-12-21 12:57 更新**：你反馈 `csp_BiliGuard` 的「少儿教育」换 ext 后仍然点开没有视频。这个源依赖 B 站接口 /
登陆配置（[BiliGuard 的第一个 `登陆配置` 频道只是登录设置页](https://zread.ai/cyao2q/files/16-bilibili-channel-configs)），
**已把它从配置里彻底删掉**，换成两个免登录的独立少儿儿歌源：

- 👼 **宝宝儿歌** — `csp_ChildrenAiBaoBaoGuard`
- 👼 **贝贝儿歌** — `csp_ChildrenAiBeiWaGuard`

两个都来自 **王二小 12-21** 原配置的「👼宝宝┃儿歌👼」「👼贝贝┃儿歌👼」条目，走当前根 JAR（moji），
**没有 ext、没有 cookie、不需要登录网盘或 B 站**。

**现在共 9 个源：厂长·不卡、花生·不卡、光影·不卡、比特·不卡、糯米·秒播、韩剧·秒播、共和动漫、宝宝儿歌、贝贝儿歌。**
没有采集站、没有网盘源、没有 BiliGuard，全部是 `csp_` 爬虫源。

**配置本体：[config-20cat.json](config-20cat.json)** ｜ 文件名和路径没变。

> 只做链接索引，不存储、不分发任何视频内容；片源与直播流都来自第三方公开接口。

## 一、电视上填的地址

```
https://gh-proxy.org/raw.githubusercontent.com/czyy258/tvbox/main/config-20cat.json
```

设置 → 配置地址 → 粘贴 → 确定 → 重开接口 / 重启 OK影视。
（加速入口有 CDN 缓存，刚更新后几分钟内可能还返回旧版；若还是旧列表，请改用上面的 `gh-proxy.org` 或清缓存重开。）

备用：

```
https://raw.githubusercontent.com/czyy258/tvbox/main/config-20cat.json
```

```
https://cdn.jsdelivr.net/gh/czyy258/tvbox@main/config-20cat.json
```

## 二、最终源清单（9 个）

| # | 分组 | 显示名称 | key | 接口 | JAR | 来源 / 说明 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 高清电影 | 📔 厂长 · 不卡 | `movie_changzhang` | `csp_NewCzGuard` | meitu JAR | 饭太硬 12-21「不卡」组；原配置「厂长不卡」 |
| 2 | 高清电影 | 🥜 花生 · 不卡 | `movie_huasheng` | `csp_HuashuGuard` | meitu JAR | 饭太硬 12-21「不卡」组，原配置同款 |
| 3 | 高清电影 | 🌞 光影 · 不卡 | `movie_guangying` | `csp_T4Guard` | meitu JAR | 饭太硬 12-21「不卡」组，原配置同款（ext 原样保留） |
| 4 | 高清电影 | 🍄 比特 · 不卡 | `movie_bite` | `csp_BttwooGuard` | meitu JAR | 饭太硬 12-21「不卡」组 + 小马 12-21 也有 |
| 5 | 高清电影 | 🍓 糯米 · 秒播 | `movie_nuomi` | `csp_NmyswvGuard` | meitu JAR | 饭太硬 12-21「秒播」组 + 小马 12-21 也有 |
| 6 | 特色专区 | 💥 韩剧 · 秒播 | `hanju_miaobo` | `csp_WexAiHanXiaoQuanGuard` | 根 JAR（moji） | 你要求保留；来自王二小 12-21 |
| 7 | 动漫 | 🤡 共和动漫 | `anime_gonghe` | `csp_AnimeAiGongHeGuoGuard` | 根 JAR（moji） | 你要求保留；来自王二小 12-21 |
| 8 | 少儿儿歌 | 👼 宝宝儿歌 | `kids_bao` | `csp_ChildrenAiBaoBaoGuard` | 根 JAR（moji） | **新加**，王二小 12-21；免登录 |
| 9 | 少儿儿歌 | 👼 贝贝儿歌 | `kids_beiwa` | `csp_ChildrenAiBeiWaGuard` | 根 JAR（moji） | **新加**，王二小 12-21；免登录 |

- 前面 5 个是饭太硬 / 小马里标为「不卡 / 秒播」的电影、剧集源，不需要登录网盘。
- 后面两个儿歌源：`ext` 为空、不带 `cookie`、不是 BiliGuard；打开后直接是儿歌列表，**不需要先登录**。
- **已删除**：
  - `csp_BiliGuard` 的「📚 少儿教育」（`kids_edu`，点开无视频，已换成上面两个儿歌源）；
  - 上一版 4 个采集站（光速、豪华、非凡、360）；
  - 更早的网盘型 4K（玩偶 4K、花卷 4K、木偶 4K）。
- `warningText`：`OK影视自用 · 9 源 · 不卡秒播 · 更新 2026-12-21`
- `lives`：保留 2 路直播（Kimentanm、综合直播）；`parses`：`[]`；`flags`：`[]`。

## 三、两个 JAR（都已下载核对）

**根 JAR（moji，给韩剧秒播 / 共和动漫 / 宝宝儿歌 / 贝贝儿歌）**

```
http://oss4liview.moji.com/thd_file/2026/12/21/57382087446faf222ef9918d16378baa.jpg;md5;d972360452f7c9599f9d5a2f4fa6471f
```

1,092,019 字节，MD5 `d972360452f7c9599f9d5a2f4fa6471f` 实测匹配；`WexAiHanXiaoQuanGuard`、`AnimeAiGongHeGuoGuard`、
`ChildrenAiBaoBaoGuard`、`ChildrenAiBeiWaGuard` **4/4 类名命中**。

**站点级 JAR（meitu，给厂长 / 花生 / 光影 / 比特 / 糯米）**

```
https://xiuxiu-pro-new.meitudata.com/posters/5312ec01c85c9bf9c6c4f39260520c5d.jpg;md5;59126ce800be5972d1d4864b024aaabb
```

1,414,239 字节，MD5 `59126ce800be5972d1d4864b024aaabb` 匹配；`NewCzGuard`、`HuashuGuard`、`T4Guard`、
`BttwooGuard`、`NmyswvGuard` **5/5 类名命中**。JAR 里虽然还有 `BiliGuard` 类，但配置里**没有站点再用它**。

## 四、少儿教育为什么换成两个儿歌源

1. 原来的「少儿教育」是 `csp_BiliGuard`：第一个频道 `登陆配置`（`type_id: peizhi`）是 B 站登录设置页，不是片单。
   即使换成当前 qist/tvbox 的 ext，在你的 OK影视 上仍然没有视频；你要求**免登录**，所以这个源不再保留。
2. 新加的两个 `csp_ChildrenAiBaoBaoGuard` / `csp_ChildrenAiBeiWaGuard` 是王二小 12-21 配置里的独立少儿源，
   不是 B 站接口、不带 ext / cookie，两个类名都在当前 moji JAR 里核对命中。
3. 这两个源我这边 PC 测不了实际播放（`csp_` 需要在安卓端运行 JAR），能验证的是：源单来源、JAR 下载 + MD5、
   类名存在、配置结构校验。**如果电视上点开仍无内容，告诉我名字（宝宝儿歌还是贝贝儿歌），我马上换掉。**

## 五、体检记录（2026-12-21 12:57）

- `tools/validate.py`：✅ 通过。站点 9 个（爬虫 9 / 采集 0）｜直播 2 路｜解析 0 条｜`quickSearch` 6 个。
- 根 JAR（moji）：✅ 1,092,019 字节，MD5 匹配，**4/4** 类名命中。
- meitu JAR：✅ 1,414,239 字节，MD5 匹配，**5/5** 类名命中。
- `ext` 扩展接口：无（少儿儿歌源不需要 ext）；`parses`：空。
- 说明：`tools/probe.py` 对 `csp_` 源只能验证 JAR 和类名；实际打开速度以电视为准。

## 六、日常维护

- 网页改法：打开仓库里的 `config-20cat.json` → 右上角铅笔 → 改完 `Commit changes` → 电视重开接口 / 清缓存。
- 每次提交后 GitHub Actions 会自动跑 `tools/validate.py`，可在仓库顶部 `Actions` 查看。
- 搜索慢：可以把不常用的 `quickSearch` 改成 0（仍可完整搜索）。
- 本地自检：

```powershell
python tools/validate.py
python tools/probe.py --timeout 15
```

- 换源只改 `api`；**不要改 `key`**。`csp_…` 要核对类名在对应 `jar`（没写就用根 `spider`）里存在。

## 七、说明

- 配置文件仍叫 `config-20cat.json`（文件名里的 20cat 不代表现有源数）；电视地址路径没变。
- 本仓库只是链接索引，不存储、不分发任何视频内容；片源与直播流均来自第三方公开接口，仅供个人学习测试。
