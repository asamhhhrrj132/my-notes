# restic · 加密去重的增量备份

> 一句话：一条命令把目录加密、去重、增量备份进仓库；可校验、列快照、恢复到任意版本（v0.20.0，单二进制，本地/SFTP/S3/B2 等多种后端）。

- 类别：CLI / 备份与恢复
- 收录日期：2026-12-23
- 验证状态：已实测 v0.20.0（官方 SHA256SUMS 校验通过；本地 `init → backup → check → restore` 跑通，恢复文件 sha256 一致；二次备份只增 812 B；错误口令被拒；二进制入箱 `bin/restic`）
- 上手难度：中

## 适用场景

- 工具箱 / 笔记 / 项目目录的本地或远程加密备份（SFTP、S3、B2、rclone 等后端）。
- 每日定时快照：第二次 `backup` 自动走增量（实测只新增 812 B）。
- 误删后回滚：`restic restore latest --target ...` 找回。
- 想验证备份「真能恢复」：`restic check` + 真 restore 对比 sha256。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"
restic version                       # restic 0.20.0 ...

export RESTIC_PASSWORD='你的仓库口令'   # 口令丢了数据就回不来（官方 warning）
restic -r /path/repo init            # 建仓库（本地目录）
restic -r /path/repo backup /path/src
restic -r /path/repo snapshots
restic -r /path/repo check
restic -r /path/repo restore latest --target /path/restore
restic -r /path/repo forget --keep-last 1 --prune   # 清理旧快照
```

不把口令放在命令行里：可用 `--password-file` 或环境变量。

## 最小可运行示例

```bash
export RESTIC_PASSWORD='demo-pass'
mkdir -p /tmp/src && echo "hello restic" > /tmp/src/a.txt
restic -r /tmp/repo init
restic -r /tmp/repo backup /tmp/src
restic -r /tmp/repo restore latest --target /tmp/restore
```

## 实测记录（2026-12-23）

```
$ restic -r repo init
created restic repository ... at repo

$ restic -r repo backup src
processed 3 files, 4.919 KiB in 0:00
snapshot e4926ba3 saved

$ restic -r repo check
no errors were found

$ restic -r repo restore latest --target restore
Summary: Restored 5 files/dirs (4.919 KiB) in 0:00
a.txt sha256 一致 / blob.bin sha256 一致

$ RESTIC_PASSWORD=wrong restic -r repo snapshots
Fatal: wrong password or no key found

# 改了 a.txt 一行后再备份：只增量 812 B
$ restic -r repo backup src
Added to the repository: 1.127 KiB (812 B stored)
snapshot abcfc8ee saved

$ restic -r repo forget --keep-last 1 --prune
removing 2 old packs
done
```

## 坑与限制

- **口令丢失 = 数据不可恢复**：没有找回机制。把口令存进密码管理器；`RESTIC_PASSWORD` 放 shell 命令里会留在 history 里。
- 本地 repo 就是本机一个目录，不是异地备份；要异地得配 SFTP/S3 等后端（本轮只测了本地目录）。
- 快照不会自动清理，需要自己用 `forget --keep-last N --prune` 定保留策略（实测可用）。
- `restore latest` 会恢复最新快照的整棵树到 `--target` 下（会带原路径层级）。
- 入箱二进制是 linux amd64 版（39MB）；其他平台去 Releases 下对应包。
- 许可：BSD-2-Clause。

## 来源

- GitHub：https://github.com/restic/restic
- 文档：https://restic.readthedocs.io/
- release：https://github.com/restic/restic/releases/tag/v0.20.0
- 下载包 `restic_0.20.0_linux_amd64.bz2` sha256：`0ccd9fa7885074a24603b051e01bf9bd8b5e45d6a1791e9d9887e9e9372107f7`（与官方 `SHA256SUMS` 一致）
- 入箱 `bin/restic` sha256：`c109579d3a1a4d26094bef5400ac5645fceb1043414c05f51b8fb48272001c72`
