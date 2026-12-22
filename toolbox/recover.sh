#!/bin/bash
# 恢复工具箱：解压本地二进制到 toolbox/bin，并校验 sha256
# 用法：bash recover.sh
set -e
cd "$(dirname "$0")"
mkdir -p bin
[ -f bin/uv ] || gunzip -c bin/uv.gz > bin/uv
[ -f bin/rg ] || gunzip -c bin/rg.gz > bin/rg
chmod +x bin/uv bin/rg
echo "uv: $(sha256sum bin/uv | awk '{print $1}')  (期望 5ef099434875a9c9178db4c6d058b829f9b0619aaf9258ee38dec848acc216b9)"
echo "rg: $(sha256sum bin/rg | awk '{print $1}')  (期望 54268ab4643c00a290a29b0086066d64b3f56236dd805ec64629a86f9bd29fd0)"
echo "恢复完成。导出 PATH 后可直接用：export PATH=\"$(pwd)/bin:\$PATH\""
