# jq · 命令行 JSON 处理器

> 一句话：API 返回的 JSON 用它切字段、过滤、重排、格式化，一条命令搞定（v1.8.2，单文件二进制）。

- 类别：CLI / JSON 处理
- 收录日期：2026-12-22
- 验证状态：已实测 v1.8.2，二进制入箱 `bin/jq`
- 上手难度：低

## 适用场景

- 从接口响应里取字段：`curl ... | jq '.data.items[].name'`。
- 筛选、排序、统计：`jq '[.[] | select(.status=="ok")] | length'`。
- 美化 / 压缩 / 改格式：`jq .`、`jq -c .`、`jq -r`。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"
jq --version                 # jq-1.8.2
echo '{"a":{"b":[1,2]}}' | jq '.a.b[1]'      # 2
curl -s https://api.example.com/x | jq -r '.data[].id'
```

常用：`-r` 输出裸字符串、`-c` 紧凑输出、`-e` 结果为空/ false 时返回非 0 退出码、`-S` 键排序。

## 坑与限制

- 表达式要单引号包起来，避免 shell 展开 `$`。
- 非 JSON 输入会直接报错；先 `head -c 300` 看一眼返回是不是错误页。
- 本机 `bin/jq` 是 linux amd64 版；其他平台去 GitHub Releases 下对应 `jq-linux64`/`jq-macos-amd64`。

## 来源

- GitHub：https://github.com/jqlang/jq
- release：https://github.com/jqlang/jq/releases/tag/jq-1.8.2（`jq-linux-amd64`）
- 二进制 sha256：`b1c22172dd303f3be49e935aa56aa48a8b7a46e0bc838b4997d3bb451495870f`
