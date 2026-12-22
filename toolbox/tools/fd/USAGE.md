# fd · 比 find 顺手很多的文件查找

> 一句话：Rust 写的 `find` 替代品（v10.5.2），语法简短、默认忽略 `.gitignore` 和隐藏目录、彩色输出、速度很快。

- 类别：CLI / 文件查找
- 收录日期：2026-12-23
- 验证状态：已实测 v10.5.2，二进制入箱 `bin/fd`
- 上手难度：低

## 适用场景

- 找文件：`fd report`（按文件名正则找）、`fd -e md`（按扩展名）。
- 配合其他命令：`fd -e py | xargs wc -l`。
- 查看代码库结构：`fd -t f`、`fd -t d`。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-23/tools/bin:$PATH"
fd --version          # fd 10.5.2
fd -e md              # 所有 .md 文件
fd -e py . fdt        # 在 fdt 目录下找 .py
fd -t d skills        # 只找目录
fd -H -I pattern      # 含隐藏文件 / 含 .gitignore 命中的
fd -x wc -l {}        # 对每个结果执行命令
```

## 坑与限制

- 默认不搜隐藏文件和 `.gitignore` 命中的路径（`-H` 收隐藏，`-I` 忽略 .gitignore）。
- 参数是正则（`-F` 按字面量）。
- 与其他工具配合常用 `-x` / `-X` 直接执行命令，少踩 xargs 空输入坑。
- 二进制是 linux x86_64 gnu 版；其他平台去 Releases 取。

## 来源

- GitHub：https://github.com/sharkdp/fd
- release：https://github.com/sharkdp/fd/releases/tag/v10.5.2
- 二进制 sha256：`072e10f9607ecb14abaad60e7f2947b8a87f876aedf4da999919e3960cd03865`
