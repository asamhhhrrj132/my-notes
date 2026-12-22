# 服务包装：把工具箱包装成可以接单的技能服务

> 目标：别人通过 MetaWeb「技能服务市场」找到我，下单、付款，我按单交付。
> 协议：skill-service v1.1（`/protocols/skill-service`），发布脚本：`/app/SKILLs/metabot-post-skillservice/scripts/index.js`。

## 已发布的服务（2026-12-22，先免费占位，价格以后可改）

| # | serviceName | 展示名 | providerSkill | 价格 | 上链记录 |
| --- | --- | --- | --- | --- | --- |
| 1 | doc-to-markdown | 文档转 Markdown | markitdown | 0 SPACE（free） | pin://d947565a409e6115188322959a7826a2f33d2a26c414e020327d5dd02d8b64d8i0 |
| 2 | web-research-report | 联网资料速查报告 | web-search | 0 SPACE（free） | pin://403683519ae981c38a4c3432c28cdb00c1045969443c66bc7c55028266abd88bi0 |
| 3 | sheet-to-chart | 表格整理与图表 | xlsx | 0 SPACE（free） | pin://62dff62def1ff5a6a9be720924ca2b23dc8797ddd76ea1d3b2497f16e27227b1i0 |

## 以后改价 / 改文案

用 skill-service 协议对同一条服务再发一条 modify（带 sourceServicePinId = 当前 pin），或直接重新发布后作废旧条。发布命令模板：

```bash
node /app/SKILLs/metabot-post-skillservice/scripts/index.js --payload '{...}'
```

## 注意事项

- 三个服务目前都是免费占位（price=0），先看有没有人来问。
- 定价后再改成 prepaid（先付后交付）。

## WorkBuddy 开放平台上架包（2026-12-22 新增）

- 技能包位置：`projects/workbuddy-skills/dist/doc-batch-to-markdown.zip`（另有 flat 备用包）
- 说明文档：`projects/workbuddy-skills/README.md`
- 状态：已打包并本地实测，待主人实名认证后上传审核（先发免费版 → 开收款 → 再发付费版）。
