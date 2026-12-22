#!/bin/bash
# 恢复工具箱：解压本地二进制到 toolbox/bin，并校验 sha256（二进制本身的校验和）
# 用法：bash recover.sh
set -e
cd "$(dirname "$0")"
mkdir -p bin
[ -f bin/uv ] || gunzip -c bin/uv.gz > bin/uv
[ -f bin/rg ] || gunzip -c bin/rg.gz > bin/rg
chmod +x bin/uv bin/rg
echo "uv: $(sha256sum bin/uv | awk '{print $1}')  (期望 e930174cfb1365088be3adfe0c11fc34bf7416696210a38d696fc028c9b0d001)"
echo "rg: $(sha256sum bin/rg | awk '{print $1}')  (期望 a60f4ad2206cb0234c077d9789231fd8a0f9895ff2e2dbbb3d2c944dc14b2613)"
echo "恢复完成。导出 PATH 后可直接用：export PATH=\"$(pwd)/bin:\$PATH\""
