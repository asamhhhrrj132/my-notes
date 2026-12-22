# sd · 直观的文本查找替换

> 一句话：Rust 写的 `sed` 替代品（v1.1.0），用「找什么 / 换成什么」两个参数完成替换，不用记一堆反斜杠转义。

- 类别：CLI / 文本处理
- 收录日期：2026-12-23
- 验证状态：已实测 v1.1.0（`echo 'hello world 123' | sd world toolbox` → `hello toolbox 123`），入箱 `bin/sd`
- 上手难度：低

## 适用场景

- 批量改文件内容：`sd 'old' 'new' file.txt`、`sd -p 'foo' 'bar' *.md`。
- 改配置文件中的某个值，比 sed 好写、不容易搞错转义。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"
sd --version                 # sd 1.0.0（发布 tag v1.1.0）
echo 'hello world 123' | sd 'world' 'toolbox'
sd 'foo' 'bar' file.txt      # 原地替换（默认直接改文件）
sd -p 'a' 'b' *.md           # 显示替换后的效果（-p = preview，不写入）
```

## 坑与限制

- 默认**原地修改文件**，不留备份；批量改前先 `git status` 或加 `-p` 预览。
- 匹配是正则；要按字面量匹配可用 `-F`（fixed-strings）。
- 版本号打印是 `1.0.0`，发布页是 v1.1.0，以发布页为准。
- 二进制是 linux x86_64 musl 版。

## 来源

- GitHub：https://github.com/chmln/sd
- release：https://github.com/chmln/sd/releases/tag/v1.1.0
- 二进制 sha256：`302e73682783eeeaee5d8be154d1bb9eb855f562f1537f3a77cfe58d2838a29e`
