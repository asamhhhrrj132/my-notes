# age · 给密钥和 .env 文件加密

> 一句话：现代的文件加密工具（v1.4.0，单文件二进制），用公钥加密、私钥解密，加密后的 `.env.age` 可以放心放仓库。

- 类别：CLI / 密钥与配置管理
- 收录日期：2026-12-22
- 验证状态：已实测 v1.4.0：生成密钥 → 加密 .env → 解密还原，通过；二进制入箱 `bin/age`、`bin/age-keygen`
- 上手难度：低

## 适用场景

- 要把含 API Key 的 `.env` / 配置文件放进 git 或备份：加密成 `.env.age` 再提交。
- 给同事/其他机器一份加密文件：用对方公钥加密，只有对方私钥能解。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"
age --version                  # v1.4.0

age-keygen -o key.txt          # 生成密钥，key.txt 里含私钥（别提交！）
# 公钥形如 age1...（用 age-keygen -y key.txt 查看公钥）

age -r age1xxxx... -o .env.age .env          # 用公钥加密
age -d -i key.txt .env.age > .env            # 用私钥解密
```

## 坑与限制

- **私钥文件（key.txt）丢了就解不回来了**，要单独安全备份，绝不能放进仓库。
- 本机 `age` 是 linux amd64 版（同包还有 age-keygen、age-inspect 等，本箱只收了 age 和 age-keygen）。
- 加密文件可以公开，解密只靠私钥；多人协作时用 `-R 公钥列表` 给多个人加密。

## 来源

- GitHub：https://github.com/FiloSottile/age
- release：https://github.com/FiloSottile/age/releases/tag/v1.4.0（`age-v1.4.0-linux-amd64.tar.gz`）
- 二进制 sha256：age `6626cb0c408c915ed7a0142e07a372407b7026acc851ae9850bdfed17f5707af`，age-keygen `bcc001aa922dd062ebc8a83385abac101737e3cab7e7efc316097c374fabb7e3`
