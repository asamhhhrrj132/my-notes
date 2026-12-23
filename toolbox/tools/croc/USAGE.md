# croc · 一句话口令，两台电脑直传文件

> 一句话：发送方一条 `croc send 文件` 出一个口令，接收方输口令就能收——端到端加密、不用账号、不用建房间（v11.7.5）。

- 类别：CLI / 团队文件传输
- 收录日期：2026-12-23
- 验证状态：已实测 v11.7.5（官方 sha256 校验通过；本地 relay 传 2 个文件，接收端 sha256 与发送端一致）
- 上手难度：低

## 适用场景

- 同事之间临时传大文件 / 整个文件夹，不开网盘、不加好友。
- 跨机器搬资料：一台 `croc send`，另一台 `CROC_SECRET=口令 croc`。
- 团队内网有隔离：自己起一个 `croc relay`，不依赖公共 relay。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"
croc --version     # croc version 11.7.5
```

**发送方**（自动生成口令）：

```bash
croc send 报告.pdf
croc send 文件夹/          # 文件夹也行
# 屏幕会打印口令（形如 1234-word-word-word）和一行 "On the other computer, run: croc ..."
```

**接收方**（v11.7.5 在 Unix 上要求把口令放进环境变量，命令行直接带口令会被拒）：

```bash
CROC_SECRET='1234-word-word-word' croc
# 或直接运行 croc，按提示输入口令
# 收文件：--yes 自动同意，--out 目录 指定保存位置
CROC_SECRET='1234-word-word-word' croc --yes --out ./downloads
```

**自定义口令**（同样用环境变量）：

```bash
CROC_SECRET=team-demo-7742 croc send 文件1 文件2
CROC_SECRET=team-demo-7742 croc --yes
```

**自建 relay（可选，团队内网）**：

```bash
croc relay --host 0.0.0.0 --port 9009        # 端口默认 9009–9013
croc --relay 127.0.0.1:9009 send 报告.pdf
CROC_SECRET='口令' croc --relay 127.0.0.1:9009 --yes
```

## 实测记录（2026-12-23）

```
# 1) 本地起 relay
croc relay --host 127.0.0.1 --port 9009 &
# 2) 发送端
CROC_SECRET=team-demo-7742 croc --relay 127.0.0.1:9009 --yes send team-notes.txt team-notes.bin
# 3) 接收端（另一个目录）
CROC_SECRET=team-demo-7742 croc --relay 127.0.0.1:9009 --yes
→ Receiving 2 files (195.4 kB) ... 2/2 100%
→ sha256 一致：team-notes.txt 8e400e2f… / team-notes.bin 8e8bf915…
```

## 坑与限制

- **v11.7.5 的 Unix 安全变更**：口令不能直接写在命令行参数里（`croc 口令`、`croc send --code ...` 都会被拒并提示），要 `CROC_SECRET=...`。旧教程里的 `croc --classic` 能用但作者标注不安全，别用。
- 口令就是密钥：只走可信渠道告诉对方，别贴群里；`--yes` 会跳过确认。
- 默认走公共 relay `croc.schollz.com:9009`；介意就走自建 relay（`--relay`）。
- 接收端已有同名文件会询问覆盖；`--overwrite` 直接覆盖，`--rename` 改名收下。
- 入箱只有 `bin/croc`（同包的 `croc-update` 未收，手动升级就重新下载）。

## 来源

- GitHub：https://github.com/schollz/croc
- release：https://github.com/schollz/croc/releases/tag/v11.7.5
- 官方校验文件：`croc_v11.7.5_checksums.txt` → `croc_v11.7.5_Linux-64bit.tar.gz` sha256 `ae26116c1d1ab787b976d34bdf1c44e7f13d07552015c1553146ed956e80282d`（已核对）
- 入箱 `bin/croc` sha256：`08ec10ee91f7b5687af598bfc8b0cbeffd838bc11b329631a53a6f8fe3b0c02b`
