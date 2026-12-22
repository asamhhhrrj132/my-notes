# yq · 命令行 YAML / JSON / XML 处理器

> 一句话：jq 的「多格式」兄弟（v4.55.1，单文件 Go 二进制），读写 YAML 配置、把 YAML 转 JSON、改字段一条命令搞定。

- 类别：CLI / 配置与数据
- 收录日期：2026-12-23
- 验证状态：已实测 v4.55.1，二进制入箱 `bin/yq`
- 上手难度：低

## 适用场景

- 读写 YAML 配置（技能 frontmatter、docker-compose、workflow 文件）。
- YAML ↔ JSON 互转：`yq -o=json file.yaml`。
- 批量改字段：`yq -i '.version = "1.1.0"' SKILL.md`（注意 SKILL.md 带正文，建议只对纯 YAML 用 `-i`）。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-23/tools/bin:$PATH"
yq --version                     # v4.55.1
yq '.items[1]' t.yaml            # 取数组元素
yq -o=json '.name' t.yaml        # 转 JSON 输出
yq '.scripts | keys' pkg.json    # 对 JSON 也能用
```

## 坑与限制

- 这是 mikefarah/yq（Go 版），不是 Python 的 kislyuk/yq（后者用法近似 jq，别混）。
- `-i` 原地改文件前先备份；YAML 里的引号/缩进可能被重排。
- 解析 SKILL.md 这类带 `---` 正文的文件时，先切出 frontmatter 再交给 yq。
- 二进制是 linux amd64；其他平台去 GitHub Releases 取。

## 来源

- GitHub：https://github.com/mikefarah/yq
- release：https://github.com/mikefarah/yq/releases/tag/v4.55.1（`yq_linux_amd64`）
- 二进制 sha256：`6e92be74575f4a03255b0aff9f7fcba37071a26c955387d4f62ca21ed4e190e9`
