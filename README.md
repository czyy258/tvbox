# OK影视自用配置 · 21 源

给 OK影视（TVBox 内核）用的自用接口配置：放在 GitHub 仓库里，电视上填 Raw 地址即可。

**最近整理：2026-12-21** ｜ **配置本体：[config-20cat.json](config-20cat.json)**

> 只做链接索引，不存储、不分发任何视频内容；片源与直播流都来自第三方公开接口。

## 一、电视上填的地址

首选（gh-proxy 加速，国内一般能开）：

```
https://gh-proxy.com/raw.githubusercontent.com/czyy258/tvbox/main/config-20cat.json
```

GitHub 原始地址（国内时好时坏）：

```
https://raw.githubusercontent.com/czyy258/tvbox/main/config-20cat.json
```

jsDelivr 备用（有缓存，改完要手动刷）：

```
https://cdn.jsdelivr.net/gh/czyy258/tvbox@main/config-20cat.json
```

**电视端**：设置 → 配置地址 → 粘贴上面的地址 → 确定 → 重启 OK影视（或「重开接口」）。

三个地址指向同一个文件，只是线路不同；改了仓库里的 `config-20cat.json` 后重开接口即生效（jsDelivr 需先访问
`https://purge.jsdelivr.net/gh/czyy258/tvbox@main/config-20cat.json` 刷缓存）。

## 二、仓库文件

| 文件 | 作用 |
| --- | --- |
| `config-20cat.json` | 配置本体，电视上填的就是它 |
| `README.md` | 本说明 |
| `tools/validate.py` | 离线自检：JSON 语法、必填字段、key 唯一、JAR 引用格式 |
| `tools/probe.py` | 线上巡检：JAR 下载对 MD5、csp 类名核对、采集站 / 直播 / 扩展接口实测 |
| `.github/workflows/validate.yml` | 每次推送自动跑 `validate.py`（可选，网页上传时注意隐藏目录） |

## 三、源清单（21 个）

`type 3` 是依赖 JAR 的爬虫源（`csp_` 开头），`type 1` 是采集站（直接填 API）。
站点顺序就是 App 里「站点选择」的显示顺序：**直播 → 少儿教育 → 综合影视 → 4K 专区 → 特色专区 → 采集站 → 动漫**。

| # | 分组 | 显示名称 | key（原 key） | 类型 | 接口 | 依赖 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 直播 | 🐯 虎牙直播 | `live_huya`（k0） | 爬虫 | `csp_LiveAiHuYaGuard` | 主 JAR |
| 2 | 少儿教育 | 📚 少儿教育 | `kids_edu`（k1） | 爬虫 | `csp_BiliGuard` | 主 JAR |
| 3 | 综合影视 | 📔 厂长 · 不卡 | `movie_changzhang`（k2） | 爬虫 | `csp_NewCzGuard` | meitu JAR |
| 4 | 综合影视 | 🥜 花生 · 不卡 | `movie_huasheng`（k3） | 爬虫 | `csp_HuashuGuard` | meitu JAR |
| 5 | 综合影视 | 🌞 光影 · 不卡 | `movie_guangying`（k4） | 爬虫 | `csp_T4Guard` | meitu JAR |
| 6 | 综合影视 | 👀 瓜子 · 不卡 | `movie_guazi`（k16） | 爬虫 | `csp_AppgzGuard` | meitu JAR |
| 7 | 4K 专区 | 💓 玩偶 4K | `uhd_wanou`（k6） | 爬虫 | `csp_AiNewWoggGuard` | 主 JAR |
| 8 | 4K 专区 | 💓 观影 4K | `uhd_guanying`（k7） | 爬虫 | `csp_AiNewGuanYingGuard` | 主 JAR |
| 9 | 4K 专区 | 💓 七味 4K | `uhd_qiwei`（k8） | 爬虫 | `csp_AiQwMkvGuard` | 主 JAR |
| 10 | 4K 专区 | 💓 剧透 4K | `uhd_jutou`（k12） | 爬虫 | `csp_AiNewJuTouGuard` | 主 JAR |
| 11 | 特色专区 | 💥 韩剧 · 秒播 | `hanju_miaobo`（k5） | 爬虫 | `csp_WexAiHanXiaoQuanGuard` | 主 JAR |
| 12 | 特色专区 | 🦊 粤迷港剧 | `yuemi_gangju`（k9） | 爬虫 | `csp_MaiDuiDuiGuard` | meitu JAR |
| 13 | 特色专区 | 🧲 磁力 6V | `sixv_magnet`（k10） | 爬虫 | `csp_SixVGuard` | meitu JAR |
| 14 | 特色专区 | 🍩 赛文资源 | `saiwen_ziyuan`（k11） | 爬虫 | `csp_AppYsV2Guard` | meitu JAR |
| 15 | 采集站 | ⚡ 爱坤资源 | `cms_aikun`（k13） | 采集 | `https://ikunzyapi.com/api.php/provide/vod/from/ikm3u8/` | — |
| 16 | 采集站 | ⚡ 360资源 | `cms_360`（k14） | 采集 | `https://360zy.com/api.php/provide/vod/` | — |
| 17 | 采集站 | ⚡ 虎牙资源 | `cms_huya`（k15） | 采集 | `https://www.huyaapi.com/api.php/provide/vod/` | — |
| 18 | 动漫 | 🤡 共和动漫 | `anime_gonghe`（k17） | 爬虫 | `csp_AnimeAiGongHeGuoGuard` | 主 JAR |
| 19 | 动漫 | 🤡 次元动漫 | `anime_ciyuan`（k18） | 爬虫 | `csp_AnimeCiYuanChengGuard` | 主 JAR |
| 20 | 动漫 | 🎌 动漫系列 | `anime1`（k19） | 爬虫 | `csp_Anime1` | fan JAR |
| 21 | 动漫 | 🌀 异界动漫 | `anime_ysj`（k20） | 爬虫 | `csp_Ysj` | fan JAR |

其他保留字段：`kids_edu` 有 `style.ratio 1.433`、`filterable: 1` 和 `ext.json`；`movie_huasheng` 有 `style.ratio 1.597`；
`movie_changzhang` 有 `timeout: 10 / playerType: 1`；`movie_guangying` 有一串加密的 `ext`（原样保留，不能改）；
`movie_guazi` 有 `timeout: 15`；`yuemi_gangju` 有 `timeout: 10`；`sixv_magnet` 的 `ext` 是 `https://www.6vdy.org/`；
`saiwen_ziyuan` 的 `ext` 是 `http://xiutan.shiyifacai.com/zuoan/api.php/app/`；`anime1` / `anime_ysj` 有 `filterable: 1`。
原配置里 `searchable: 1`、`quickSearch: 1`、`changeable` 等开关全部照原样保留（共 18 个 `quickSearch: 1`）。

### JAR 三份（地址里的 `;md5;…` 是校验值，三份都实测匹配）

| 别名 | 用它的站点 | 地址 | MD5 |
| --- | --- | --- | --- |
| **主 JAR**（根级 `spider`） | 9 个 `csp_` 站点 | `http://oss4liview.moji.com/thd_file/2026/12/08/a716c5fba0a7500748630f33d94419f7.jpg` | `c46facad4c413b8e959aeedb1413e1ba` |
| **meitu JAR** | 7 个 `csp_` 站点，站点里单独写 `jar` | `https://xiuxiu-pro-new.meitudata.com/posters/59a04682429de6802fdea4cebf0d0e76.jpg` | `95f26899d1e3329c032aff66d595eed2` |
| **fan JAR** | 2 个 `csp_` 站点，站点里单独写 `jar` | `https://jihulab.com/clear1/yingmi/-/raw/main/jar/fan.jar` | `88c55af008dbd9344f3cf95e6f426a2a` |

### 直播（2 路）

| 名称 | 地址 | 参数 |
| --- | --- | --- |
| Kimentanm | `https://down.nigx.cn/raw.githubusercontent.com/Kimentanm/aptv/master/m3u/iptv.m3u` | `type: 0`、`playerType: 2` |
| 综合直播 | `http://193.123.86.190:14888/TV/iptv.php` | `type: 0`、`playerType: 2`、专用 `ua: "bingcha/1.1 (mianfeifenxiang) "`（原样保留，末尾有空格） |

### 解析（4 条，`type: 1`）

| 名称 | 地址 |
| --- | --- |
| 王 | `http://122.228.84.103:7777/api/?key=4Dk5tdayvY6NZufEMG&url=` |
| 二 | `http://110.42.7.182:880/api/?key=7e84f07dc78fbb3406d64a1ab7d966b3&url=` |
| 小 | `http://43.136.176.188:91/api/?key=4ef232e96172b0bda78d393c695fe7c4&url=` |
| 帅 | `http://pan.qiaoji8.com/tvbox/neibu.php?url=` |

`flags` 为空数组 `[]`。

## 四、这次整理改了什么

1. **按用途分成 7 组并重排顺序**（见上表）：直播 → 少儿教育 → 综合影视 → 4K 专区 → 特色专区 → 采集站 → 动漫。
   原来夹在采集站后面的「瓜子」移到综合影视，和厂长 / 花生 / 光影放一起。
2. **key 从 `k0`…`k20` 换成能看懂用途的英文标识**（表里括号标了原 key，例如 `uhd_wanou` = 原 k6）。
3. **统一显示名**：`emoji + 空格 + 名称`，去掉原来重复的 emoji 和零宽连接符；「不卡 / 秒播 / 4K」这些原标签保留在名字里。
4. **去掉重复的 jar**：和根级 `spider`（主 JAR）相同的 9 个站点不再重复写 `jar`，自动用根级 `spider`；
   用另外两份 JAR 的站点（meitu 7 个 + fan 2 个）保留各自的 `jar`。所有 `ext`、`timeout`、`playerType`、`style`、
   `searchable`、`quickSearch`、`filterable`、`changeable` 逐项原样保留。
5. **修了两个会导致站点空白的类名**（重点）：
   - `sixv_magnet`（原 k10）：`csp_SixV` → **`csp_SixVGuard`**
   - `saiwen_ziyuan`（原 k11）：`csp_AppYsV2` → **`csp_AppYsV2Guard`**

   这两个站点写的 `jar` 是 meitu JAR。解包它的 `classes.dex` 后，能找到的对外入口类只有 `SixVGuard` /
   `AppYsV2Guard`，没有不带 Guard 的 `SixV` / `AppYsV2`（不带 Guard 的旧类名是给非加固 JAR 用的），
   按原样写会 `ClassNotFound`。改完后 18 个 `csp_` 类名全部能在各自 JAR 里找到；其余 16 个站点类名核对过都正确。
6. **更新 `warningText`**：原来是 `21 源：+瓜子不卡（需 cookie）`，改为 `OK影视自用 · 21 源 · 更新 2026-12-21`。

没有改的：站点数量（21）、接口地址 / 域名、直播 2 路、解析 4 条、`flags`、`spider` 地址。
（原配置提示瓜子需要 cookie；瓜子 `csp_AppgzGuard` 也在 meitu JAR 里核对到类名，是否需要 cookie 以实际为准。）

## 五、2026-12-21 实测体检

用 `python tools/probe.py --timeout 15` 在本机跑的，**只代表这台机器的网络，不代表你电视的网络**，最终以电视实际打开为准。

| 项目 | 结果 |
| --- | --- |
| 主 JAR（moji） | ✅ 1,070,203 字节，MD5 匹配，该 JAR 下 9/9 个类名命中 |
| meitu JAR | ✅ 1,378,698 字节，MD5 匹配，7/7 个类名命中（修完类名后） |
| fan JAR | ✅ 694,376 字节，MD5 匹配，2/2 个类名命中 |
| ⚡ 360资源 | ✅ HTTP 200，`?ac=list` 返回 20 条，约 0.5 秒 |
| ⚡ 虎牙资源 | ✅ HTTP 200，`?ac=list` 返回 20 条，约 0.6 秒 |
| ⚡ 爱坤资源 | ⚠️ 本机 TLS 连接被重置，测不通（可能被墙或已停） |
| 📚 少儿教育 ext JSON | ✅ HTTP 200，正常 JSON（约 116 KB） |
| 🧲 磁力 6V ext `6vdy.org` | ✅ HTTP 200（和 `xb6v.com` 是同一个「新版 6v 电影」站） |
| 🍩 赛文资源 ext | ⚠️ HTTP 200 但页面是停放广告页（乱码公司名 + 百度统计脚本），大概率已失效 |
| 直播 Kimentanm | ✅ HTTP 200，`#EXTM3U`，约 22 KB |
| 直播 综合直播 | ✅ HTTP 200，`#EXTM3U`，约 43 KB |
| 解析 王 / 二 / 小 / 帅 | ⚠️ 本机 4 个全部连不上（2 个超时、2 个拒绝连接） |

标 ⚠️ 的几条我**没有删**（源是你给的，我这里连不上不排除是地域 / 网络原因）：
如果电视上打开也是空白或报错，直接在 `config-20cat.json` 的 `sites` 里删掉对应 `{ … }` 整块
（解析则在 `parses` 里删）。赛文的 `ext` 域名跳到停放页，判断为失效的把握较大。

## 六、日常维护

### 网页上改

1. 打开仓库里的 `config-20cat.json` → 右上角铅笔图标（Edit this file）→ 改完 → `Commit changes`。
2. 电视上重开接口 / 清缓存即可。每次提交后 GitHub Actions 的「校验配置」会自动跑一遍（绿勾 = 结构没问题）。

### 换一个源

只改那个站点的 `api`（采集站改 URL，爬虫源改 `csp_…` 类名）；**`key` 不要动**（它是唯一标识）。
换的是不同家族的爬虫时，记得同时看 `jar` 对不对：和根级 `spider` 相同的可以不写 `jar`，别的 JAR 必须单独写 `jar`。

### 加一个采集站

在 `sites` 数组里插一块（注意上一块结尾要有逗号），`key` 不能和现有重复：

```json
{
  "key": "cms_example",
  "name": "⚡ 示例资源",
  "type": 1,
  "api": "https://example.com/api.php/provide/vod/",
  "searchable": 1,
  "quickSearch": 0
}
```

判断采集站活不活：浏览器打开 `API地址?ac=list`，能看到 `{"list":[...]}` 就是活的。

### 搜索慢怎么办

现在 21 个站里有 18 个开了 `quickSearch: 1`（边打字边并发搜，站点多会互相拖慢）。只留 1~2 个最快的为 `1`，
其他改成 `0` —— 改 0 后仍可被「完整搜索」搜到，只是不参与边打边搜。

### 本地自检

```powershell
# 离线：语法 + 字段 + key 唯一 + JAR 引用格式，几秒钟
python tools/validate.py

# 线上：下载三份 JAR 对 MD5、核对类名，并实测采集站 / 直播 / 扩展接口
python tools/probe.py --timeout 15
```

需要 Python 3.8+，只用标准库。`probe.py` 的结果受本机网络影响，失败不代表电视上也失败。

### GitHub Actions（可选）

仓库里带了一份工作流：`.github/workflows/validate.yml`。网页上传时隐藏目录容易漏，可以在仓库首页
`Add file` → `Create new file`，文件名直接输入 `.github/workflows/validate.yml`，粘贴内容提交。
之后每次 `config-20cat.json` 有改动都会自动校验。

## 七、说明

- 站点 `key` 这次全部换名了，如果 OK影视的历史收藏 / 记录是按 `key` 记的，旧记录可能对不上，重新收藏一次即可。
- `ext` 里那串 `rfOIzPk…` 是原配置的加密字符串（光影用的），属于原样搬运，不要手改。
- 采集站寿命通常按月计；某天某个站没数据了很正常，按上面「换一个源 / 删掉」处理。
- 本仓库只是链接索引，不存储、不分发任何视频内容；片源与直播流均来自第三方公开接口，仅供个人学习测试。
