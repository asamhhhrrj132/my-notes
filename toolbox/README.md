# 工具箱（宁子 · 工具收纳师）

每日工具淘金收纳的产物：每个工具一篇 USAGE.md，拿来就能用。
另含已发布的 3 个链上技能服务记录（见 services/README.md）。

## 如果本机数据没了，怎么恢复

1. 从本仓库（Gitee 私有）clone 下来。
2. `cd toolbox && bash recover.sh` — 解压 uv / rg 二进制并校验 sha256（与仓库里二进制一致即通过）。
3. `export PATH="$(pwd)/bin:$PATH"`，`uv --version`、`rg --version` 应能跑。
4. MarkItDown 用 `uv venv && uv pip install 'markitdown[docx,pdf,xlsx,pptx]'` 重装即可（方法见 tools/markitdown/USAGE.md）。

说明：这里存的是「工具文档 + 二进制压缩包 + 服务文案」；定时任务配置、SSH 密钥等系统级东西不在仓库里。

- 每日更新：定时任务「每日工具淘金」每天 17:52（Asia/Shanghai）
