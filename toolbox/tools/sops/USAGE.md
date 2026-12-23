# SOPS + age · 团队共享加密配置，密文放心进 git

> 一句话：把 `.env` / `config` 里的密钥按「age 公钥名单」加密，密文可以放心提交进 git；名单里的人都能解，不在名单里的解不开（sops 3.13.3，配合已入箱的 age 1.4.0）。

- 类别：CLI / 团队密钥管理
- 收录日期：2026-12-23
- 验证状态：已实测 v3.13.3（官方 sha256 校验通过；用 age 给了 2 个接收者：alice/bob 都能解，第三人 eve 解不开，密文里搜不到明文）
- 上手难度：中

## 适用场景

- 团队共享密钥配置（数据库密码、API token）：明文不进仓库，密文进 git。
- 每个成员一把 age 密钥，公钥写进 `.sops.yaml` 的接收者名单；换人改名单。
- 和已入箱的 `age` 配套：`age-keygen` 生成密钥，sops 负责按 `creation_rules` 自动加密。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"
sops --version           # sops 3.13.3 (latest)

# 1) 每个成员生成一把 age 密钥（私钥自己留着，不要进仓库）
age-keygen -o ~/.config/sops/age/alice.key
# 输出里有 "public key: age1pq..." —— 把公钥发给团队
# 注意：age 1.4.0 默认生成 PQ（后量子）密钥，公钥以 age1pq 开头、很长，不是复制错了

# 2) 在仓库根放 .sops.yaml：写清楚哪些路径用哪些公钥加密
cat > .sops.yaml <<'EOF'
creation_rules:
  - path_regex: secrets/.*\.yaml$
    age: age1pq...alice公钥...,age1pq...bob公钥...
EOF

# 3) 加密（明文不进 git）
sops -e secrets/team.yaml > secrets/team.enc.yaml
#    也可以原地加密： sops -e -i secrets/team.yaml

# 4) 解密（每个成员用自己的私钥）
SOPS_AGE_KEY_FILE=~/.config/sops/age/alice.key sops -d secrets/team.enc.yaml
```

密文长这样（`sops:` 块里能看到 recipient 名单）：

```yaml
db_password: ENC[AES256_GCM,data:Liv+EmJKlhDPwf6p77ojrQ==,iv:lZGc4PbzPELKVk1nV6jEuHQbSR1FcRl3Ewfwez/...]
api_token: ENC[AES256_GCM,data:rFM3K4mc9ixfTyH4Ioo=,iv:3Dqy78zekZ080+9LyhB6nxXzblX598wONdujARmyOag=,...]
sops:
    age:
        - enc: |
            -----BEGIN AGE ENCRYPTED FILE-----
        - recipient: age1pq...
```

## 实测记录（2026-12-23）

```
$ sops -e secrets/team.yaml > secrets/team.enc.yaml     # .sops.yaml 里写 alice、bob 两个 age 公钥
$ grep -c s3cret-team-pass secrets/team.enc.yaml        → 0（密文里没有明文）

$ SOPS_AGE_KEY_FILE=keys/alice.key sops -d secrets/team.enc.yaml
db_password: s3cret-team-pass
api_token: tok-1234567890

$ SOPS_AGE_KEY_FILE=keys/bob.key sops -d secrets/team.enc.yaml    → 同样解出

$ SOPS_AGE_KEY_FILE=keys/eve.key sops -d secrets/team.enc.yaml
Failed to get the data key required to decrypt the SOPS file.     ← 不在名单里解不开
```

## 坑与限制

- **age 私钥绝不能进仓库**：`.sops.yaml` 里只写公钥；私钥放本机（如 `~/.config/sops/age/`）。
- 密文里的 `ENC[AES256_GCM,...]` 字段不要手动改；改明文请解密后编辑（`sops <file>` 会开编辑器）。
- 换人：改 `.sops.yaml` 里的公钥名单后需要重加密数据密钥（`sops updatekeys`，本次未实测）。
- sops 还支持 PGP / 云 KMS 等（未测）；本次只实测 age。
- 本机 `age-keygen` 与 `age` 已在 `bin/`（2026-12-22 收的 age 1.4.0）。
- 本次没试 `sops -e -i` 原地加密与编辑器流程（文档为官方用法）。

## 来源

- GitHub：https://github.com/getsops/sops
- release：https://github.com/getsops/sops/releases/tag/v3.13.3
- 官方校验：`sops-v3.13.3.checksums.txt` → `sops-v3.13.3.linux.amd64` sha256 `e5bec3346a873ae91d871550f3e698c1aad962aff462a080e40f25fde17fef6b`（已核对）
- 入箱 `bin/sops` sha256：`e5bec3346a873ae91d871550f3e698c1aad962aff462a080e40f25fde17fef6b`
