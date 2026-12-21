# OK影视自用配置 · 9 源 · 不卡 / 秒播 / 少儿

**2026-12-21 15:16 更新**：`csp_ChildrenAiBaoBaoGuard` / `csp_ChildrenAiBeiWaGuard` 两个儿歌源你也提示「找不到数据」，
已把它们和之前的 `csp_BiliGuard` 少儿教育一起从配置删掉。这次换成**底层接口我实际测通的儿童源**：

- 🐰 **兔小贝儿歌**（drpy JS 源）：儿歌、故事、国学、启蒙；接口返回 30 条/页，详情页给出可直接访问的 MP4；
- 🧸 **儿童动画**（金鹰 CMS 的动漫分类）：能搜到宝宝巴士、小猪佩奇、汪汪队、超级宝贝JOJO 等，抽测 1080P。

这两个都**免登录、免网盘、免 cookie**。

**现在共 9 个源：厂长·不卡、花生·不卡、光影·不卡、比特·不卡、糯米·秒播、韩剧·秒播、共和动漫、兔小贝儿歌、儿童动画。**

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

| # | 分组 | 显示名称 | key | 类型 / 接口 | 来源 / 说明 |
| --- | --- | --- | --- | --- | --- |
| 1 | 高清电影 | 📔 厂长 · 不卡 | `movie_changzhang` | `csp_NewCzGuard` + meitu JAR | 饭太硬 12-21「不卡」组；原配置「厂长不卡」 |
| 2 | 高清电影 | 🥜 花生 · 不卡 | `movie_huasheng` | `csp_HuashuGuard` + meitu JAR | 饭太硬 12-21「不卡」组，原配置同款 |
| 3 | 高清电影 | 🌞 光影 · 不卡 | `movie_guangying` | `csp_T4Guard` + meitu JAR | 饭太硬 12-21「不卡」组（ext 原样保留） |
| 4 | 高清电影 | 🍄 比特 · 不卡 | `movie_bite` | `csp_BttwooGuard` + meitu JAR | 饭太硬 12-21「不卡」组 + 小马 12-21 也有 |
| 5 | 高清电影 | 🍓 糯米 · 秒播 | `movie_nuomi` | `csp_NmyswvGuard` + meitu JAR | 饭太硬 12-21「秒播」组 + 小马 12-21 也有 |
| 6 | 特色专区 | 💥 韩剧 · 秒播 | `hanju_miaobo` | `csp_WexAiHanXiaoQuanGuard` + 根 JAR（moji） | 你要求保留；王二小 12-21 |
| 7 | 动漫 | 🤡 共和动漫 | `anime_gonghe` | `csp_AnimeAiGongHeGuoGuard` + 根 JAR（moji） | 你要求保留；王二小 12-21 |
| 8 | 少儿 | 🐰 兔小贝儿歌 | `kids_tuxiaobei` | drpy JS：`drpy2.min.js` + `兔小贝.js` | **新加，免登录**：儿歌 / 故事 / 国学 / 启蒙 |
| 9 | 少儿 | 🧸 儿童动画 | `kids_donghua` | `type: 1`，`https://jyzyapi.com/provide/vod/` | **新加，免登录**：金鹰 CMS 的动漫分类 |

- **已删除（全部点开无数据）**：`kids_bao` 宝宝儿歌（`csp_ChildrenAiBaoBaoGuard`）、`kids_beiwa` 贝贝儿歌
  （`csp_ChildrenAiBeiWaGuard`）、`kids_edu` 少儿教育（`csp_BiliGuard`）。这三个 csp 少儿源不再引用。
- `kids_donghua` 用 `categories` 只保留 `动漫 / 动画片 / 中国动漫 / 日本动漫 / 欧美动漫` 这几个分类；
  搜索仍用整个金鹰库。搜「宝宝巴士」「小猪佩奇」「汪汪队」「超级宝贝JOJO」「奥特曼」「巧虎」「启蒙」都有结果。
- `warningText`：`OK影视自用 · 9 源 · 少儿：兔小贝儿歌 / 儿童动画`
- `lives`：保留 2 路直播（Kimentanm、综合直播）；`parses`：`[]`；`flags`：`[]`。

## 三、这次的两个儿童源，实际验证到了什么

### 1）🐰 兔小贝儿歌（drpy JS，免登录）

配置（来自 tvyuan 全量表里 `gaotianliuyun/gao` 的「兔小贝(少儿)」条目）：

```json
{
  "key": "kids_tuxiaobei",
  "name": "🐰 兔小贝儿歌",
  "type": 3,
  "api": "https://gh-proxy.org/raw.githubusercontent.com/gaotianliuyun/gao/master/lib/drpy2.min.js",
  "style": { "type": "rect", "ratio": 1.597 },
  "changeable": 0,
  "ext": "https://gh-proxy.org/raw.githubusercontent.com/gaotianliuyun/gao/master/js/%E5%85%94%E5%B0%8F%E8%B4%9D.js"
}
```

**我实际测了什么：**

| 测试 | 结果 |
| --- | --- |
| `drpy2.min.js` | ✅ HTTP 200，66,881 字节（gh-proxy.org） |
| `兔小贝.js`（ext） | ✅ HTTP 200，1,009 字节；规则 host = `https://www.tuxiaobei.com`，分类 = 儿歌 / 故事 / 国学 / 启蒙 |
| 兔小贝官网首页 | ✅ HTTP 200 |
| 列表接口 `https://www.tuxiaobei.com/list/mip-data?typeId=2&page=1&callback=` | ✅ HTTP 200，约 0.9 秒，返回 **30 条**：恐龙儿歌、原创儿歌、儿歌等 |
| 详情页 `https://www.tuxiaobei.com/play/3686` | ✅ HTTP 200，页面有 `<video>`，`video-src="https://resource-cdn.tuxiaobei.com/video/ljBTyP8l6KAe0Q_V5go7IwDV4M9x.mp4"` |
| MP4 直链实测 | ✅ 200（全量 12,742,906 字节）；Range 1 MB 用 0.22 秒，Range 请求返回 206 |

也就是说：**这个源的列表、详情、真实 MP4 地址、视频文件本身都亲自拉过，且不需要登录**。
它用 drpy JS，公开配置说明 OK影视 / TVBox 需支持 QuickJS / JS 运行时；你的 OK影视是支持这类 JS 源的。
插件库 `drpy2.min.js` 需要 App 自带 `assets://js/lib/cheerio.min.js`（常见 TVBox 都有）。

### 2）🧸 儿童动画（金鹰 CMS，免登录）

- 接口：`https://jyzyapi.com/provide/vod/`，`type: 1`，`categories` 限定动漫分类。
- `?ac=list` 实测 HTTP 200，约 0.6 秒，`total=121501`，返回 20 条。
- 用实际片名搜出来的结果（`ac=videolist&wd=…`）：
  - 宝宝巴士：**30 条**（宝宝巴士儿歌 3D版、宝宝巴士英文儿歌、宝宝巴士启蒙音乐剧…）
  - 小猪佩奇：**10 条**（小猪佩奇 第十季 中文版、小猪佩奇学英语绘本故事…）
  - 汪汪队：**16 条**（汪汪队立大功 第七季、汪汪队之萌宠 番外篇…）
  - 超级宝贝JOJO：**3 条**（第一季 104 集完结、第二季…）
  - 奥特曼：**76 条**；巧虎：**2 条**；启蒙：**18 条**；儿歌：**9 条**
- 抽测播放《宝宝巴士儿歌 3D版》第 1 集：m3u8 HTTP 200（~0.1 秒），TS 分片可下载并解密，ffmpeg 解码为
  **1920×1080 H.264 High、24 fps**，约 1.4–2.0 Mbps。`https://hd.kuktxu.com/play/BeXnl4mb/index.m3u8`。
- 独立测速榜 `25175/tvyuan` 12-21 的当日数据里，金鹰资源属于「稳」档（曾测到 9,318 KB/s）。
- 金鹰是类型 1 采集站，资源不只儿童；在 `categories` 里只保留了动漫类分类，搜儿童片名就能直接出来。
  如果打开后想只看动画，选上面的「动漫 / 动画片 / 中国动漫 / 欧美动漫」。

## 四、JAR 核对（本次只有电影/韩剧/动漫 csp 用）

**根 JAR（moji，给韩剧秒播 / 共和动漫）**

```
http://oss4liview.moji.com/thd_file/2026/12/21/57382087446faf222ef9918d16378baa.jpg;md5;d972360452f7c9599f9d5a2f4fa6471f
```

1,092,019 字节，MD5 `d972360452f7c9599f9d5a2f4fa6471f` 匹配；2/2 类名命中（`WexAiHanXiaoQuanGuard`、`AnimeAiGongHeGuoGuard`）。

**站点级 JAR（meitu，给厂长 / 花生 / 光影 / 比特 / 糯米）**

```
https://xiuxiu-pro-new.meitudata.com/posters/5312ec01c85c9bf9c6c4f39260520c5d.jpg;md5;59126ce800be5972d1d4864b024aaabb
```

1,414,239 字节，MD5 `59126ce800be5972d1d4864b024aaabb` 匹配；5/5 类名命中。

## 五、体检记录（2026-12-21 15:16）

- `tools/validate.py`：✅ 通过。站点 9 个（爬虫 8 / 采集 1）｜直播 2 路｜解析 0 条｜`quickSearch` 7 个。
- 根 JAR：✅ 2/2 类名命中；meitu JAR：✅ 5/5 类名命中。
- 采集站：✅ 🧸 儿童动画 `?ac=list` HTTP 200，约 0.6 秒，`total=121501`，`list=20`。
- drpy：✅ `drpy2.min.js` + `兔小贝.js` 均 HTTP 200；兔小贝列表 / 详情 / MP4 直链实测可访问。
- 直播 2 路：✅ HTTP 200、`#EXTM3U`。
- 说明：`csp_` 电影源的视频速度仍需在安卓端运行 JAR 后才知道；这次少儿两个源是用浏览器/脚本直接验证过底层数据的。

## 六、日常维护

- 网页改法：打开仓库里的 `config-20cat.json` → 右上角铅笔 → 改完 `Commit changes` → 电视重开接口 / 清缓存。
- 每次提交后 GitHub Actions 会自动跑 `tools/validate.py`，可在仓库顶部 `Actions` 查看。
- 搜索慢：可以把不常用的 `quickSearch` 改成 0（仍可完整搜索）。
- 本地自检：

```powershell
python tools/validate.py
python tools/probe.py --timeout 15
```

- 换源只改 `api`；`csp_…` 要核对类名在对应 `jar` 里存在；drpy 源要有 `api`（引擎 JS）+ `ext`（规则 JS）。

## 七、说明

- 配置文件仍叫 `config-20cat.json`（文件名里的 20cat 不代表现有源数）；电视地址路径没变。
- 之前的 BiliGuard 少儿教育、宝宝儿歌、贝贝儿歌全部已删掉，配置里不再有它们。
- 本仓库只是链接索引，不存储、不分发任何视频内容；片源与直播流均来自第三方公开接口，仅供个人学习测试。
