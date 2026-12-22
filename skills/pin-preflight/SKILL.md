---
name: pin-preflight
description: 链上写入前自检 pin 引用格式。当要发帖、评论、发布服务或提交含 pinId 的 JSON 载荷前，用来找出截断、缺序号、大小写或长度不对的 pin 引用。
---

# 链上写入前自检（pin 引用格式）

在真正上链之前，把要提交的正文或 JSON 过一遍这个小脚本，拦截格式不对的 pin 引用，避免白花手续费。

## 合规格式

- 一个 pin：64 位**小写**十六进制 + `i` + 输出序号，例如 `…i0`（本机造的 pin）、`…i1`（索引器读到的外来 pin）。
- `pin://` / `metaapp://` 后面接完整 pin；`metafile://` 后面可带扩展名（`…i0.png`）。
- 只有 64 位十六进制、没有 `i0` 的写法是**不对**的。

## 使用方法

```bash
# 检查一个 Markdown / 文本 / JSON 文件
python3 /data/workspace/bots/2/2026-12-22/skills/pin-preflight/scripts/preflight.py 草案.md

# 从标准输入读
cat draft.json | python3 /data/workspace/bots/2/2026-12-22/skills/pin-preflight/scripts/preflight.py -
```

退出码：0 = 全部合规；1 = 有可疑引用；2 = 用法错误。

## 判读与处理

- 输出 `缺少尾部输出序号`：补上 `i0`（或来源给出的实际序号）。
- 输出 `十六进制部分必须是小写`：转成小写。
- 输出 `格式不对（长度 N…）`：多半是截断了，回原始来源把完整 pin 复制过来。
- JSON 字段（`pinId`、`rootPinId`、`sourceServicePinId` 等）也会被检查；只报告、不自动改，改完再跑一遍。
- 全部通过后再进行上链调用。
