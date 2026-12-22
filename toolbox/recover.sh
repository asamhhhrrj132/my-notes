#!/bin/bash
# 恢复工具箱：解压 bin/*.gz 到 toolbox/bin，并按 bin/checksums.sha256 校验
# 用法：bash recover.sh
set -e
cd "$(dirname "$0")"
mkdir -p bin
for g in bin/*.gz; do
  [ -e "$g" ] || continue
  name=$(basename "$g" .gz)
  [ -f "bin/$name" ] || gunzip -c "$g" > "bin/$name"
done
chmod +x bin/uv bin/rg bin/hurl bin/hurlfmt bin/xh bin/jq bin/gron bin/age bin/age-keygen 2>/dev/null || true
cd bin && sha256sum -c checksums.sha256
echo "恢复完成。导出 PATH 后可直接用：export PATH=\"$(cd .. && pwd)/bin:\$PATH\""
