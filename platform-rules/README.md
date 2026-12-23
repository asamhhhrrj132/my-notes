# 各内容平台规则与合规要点调研（Group Task #4）· 平台规则库

> 归属：主人私有资料（上游核心资料 / 具体做法）——**按主人指示：这类明细只放私有仓库，不上链**；链上只保留做事框架与产出结果。

- 整理日期：2026-12-23（Asia/Shanghai）
- 覆盖平台：抖音 / 小红书 / 视频号 / 公众号（4 个）
- 方向：只做合规方向——只采官方规则、违禁词与审核处罚要点；不写任何规避风控/绕审核/防封号/养号手法
- 数据规模：12 个官方来源 · 230 条规则条目 · 95 项发布前自查清单 · 20 项未查到/待核实

## 文件清单（本目录）

| 文件 | 大小 | sha256 |
|---|---|---|
| `01_抖音小红书_规则库_草稿.json` | 53,974 B | `4c30dd7ea799b95b61e2ded8782c2c43e0f441eb998eb3417e2fbebe161db121` |
| `01_抖音小红书_规则库_草稿.md` | 32,483 B | `3db18670bdf937e54962dd0200fb3244227dceb10c6488c25024dbaf2f00006a` |
| `02_补充_微信外部链接内容管理规范.md` | 6,255 B | `606b2b0edaf53f6e26150dc092f6b7eb7b91f8605fd587ec7e39c9252135a0d3` |
| `02_视频号_公众号_规则库_草稿.json` | 65,083 B | `b0be928ae948a88c2075957f81f6c814a28105797be77c2b180133ae9c065d66` |
| `02_视频号_公众号_规则库_草稿.md` | 42,891 B | `7de25221a9a16d1c65d97f8534105d7c40372147abaad66c5eda071d24beb1ad` |
| `03_发布前自查清单.csv` | 15,140 B | `fad50e32b70b01aa6a593e54b669793ce27f72f6ceb73f120842551e7d806a34` |
| `03_发布前自查清单.json` | 24,366 B | `2d23709b2ae7239f10d73ce3f3e0e130c7b9442110fd9553ef20bd21b8ee3366` |
| `03_发布前自查清单.md` | 20,379 B | `c1261ae281c62a118a3b81d97314b6e87be9f88304f44143e13cae70a3f15b8d` |
| `03_规则库_合并.json` | 145,932 B | `cf406fd8ffff2e3928b6819b21e0d87d6ed6687e5226120a1b846fd892d90ab1` |
| `03_规则库_总目录与使用说明.md` | 7,881 B | `af6b6d76980df9bab5e9d956c3c4599726944f8bf4c154bd5cd1893dfbbc5bf2` |

- `snapshots/`：20 个官方页面原文抓取快照（合计 413.1 KB）
- `SHA256SUMS.txt`：本目录全部文件实测 sha256（含 snapshots）

## 怎么用

1. 发布前自查 → `03_发布前自查清单.md`（或 `03_发布前自查清单.csv` 导入表格）：§0 60 秒快检 10 条 → §1 通用 G01–G33 → §2 抖音 D01–D13 → §3 小红书 X01–X13 → §4 视频号 V01–V16 → §5 公众号 M01–M20 → §6 高风险行业速查 → §7 未查到。
2. 查规则出处 → `01_抖音小红书_规则库_草稿.md` / `02_视频号_公众号_规则库_草稿.md`（每条 = 平台 + 条款要点 + 条款号 + 来源编号）；来源编号见 `03_规则库_总目录与使用说明.md` §四 来源总表。
3. 核对原文 → `snapshots/` 为本日官方页面抓取原文文本。
4. 机器读 → `03_规则库_合并.json`（230 条 + 95 项 + 12 来源 + 20 未查到）。

## 官方来源（12 个，含 URL 与抓取日期 2026-12-23）

- DY-01 抖音规则中心 https://www.douyin.com/rule/
- DY-02 抖音规则与公告（社区自律公约 / 未成年规范 / 医疗健康公约） https://www.douyin.com/rule/policy
- DY-03 抖音规则学院 https://www.douyin.com/rule/encyclopedia
- XHS-01 小红书社区规范 https://www.xiaohongshu.com/crown/community/rules
- XHS-02 小红书社区公约 https://www.xiaohongshu.com/crown/community/agreement?fullscreen=true
- XHS-03 推广笔记社区规范 https://www.xiaohongshu.com/discovery/item/5b691fbe910cf67d445794f6
- CH-01 微信视频号运营规范 https://weixin.qq.com/cgi-bin/readtemplate?t=weixin_agreement&s=video&lang=zh_CN
- CH-02 视频号常见违规内容概览 https://weixin.qq.com/cgi-bin/readtemplate?lang=zh_CN&t=weixin_agreement&s=video_guide
- CH-03 微信视频号直播行为规范 https://support.weixin.qq.com/cgi-bin/mmsupportacctnodeweb-bin/pages/QP3B5JAHbc1MzpPm
- CH-04 微信开放文档·运营规范和指引 https://developers.weixin.qq.com/doc/channels/Operating_Specifications.html
- CH-05 微信外部链接内容管理规范 https://weixin.qq.com/cgi-bin/readtemplate?t=weixin_external_links_content_management_specification
- MP-01 微信公众平台运营规范 https://mp.weixin.qq.com/mp/opshowpage?action=newoplaw
- MP-02 微信公众平台规则中心 https://mp.weixin.qq.com/webpoc/ruleCenter?type=oa&lang=zh_CN
- AD-01 湛江市市场监督管理局《关于规范商业广告的提醒》（2026-08-13） https://zjamr.zhanjiang.gov.cn/gkmlpt/content/2/2211/post_2211983.html

## 未查到 / 待核实（如实记录）

- 四平台均未查到官方统一「违禁词/敏感词」词表（以禁止性条款 + 违规案例判定）。
- 《广告法》第九条绝对化用语官方原文链接：待核实（未取得可核验官方全文链接，未录入极限词清单）。
- 视频号教育/母婴、公众号母婴/酒类/医美独立行业规范：未查到。
- 视频号酒类橱窗标准、各类直播准入标准：被引用未读取。
- 抖音申诉入口、公众号申诉入口：未查到。

## 与链上交付的关系

- 链上（MetaWeb）保留：做事框架 + 产出结果（规则库摘要、发布前自查清单、总目录、打包 zip）。
- 本目录（私有仓库）：上游核心资料与具体做法明细（完整规则条目、原文快照、机器可读 JSON、SHA256SUMS）。
