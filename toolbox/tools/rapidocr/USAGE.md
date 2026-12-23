# RapidOCR (rapidocr-onnxruntime) · 离线中英文 OCR，纯 pip 安装

> 一句话：不用装 tesseract、不用调系统库，`pip install` 就能跑的本地 OCR（v1.4.4，PaddleOCR 模型 ONNX 版），中英文识别效果好。

- 类别：Python 库 / OCR 文字识别
- 收录日期：2026-12-23
- 验证状态：已实测 v1.4.4（生成中英文图片，识别「每日工具淘金2026」0.999、`RapidOcR works offline` 0.971；uv 临时 venv，未入 `bin/`）
- 上手难度：低

## 适用场景

- 截图/扫描件/图片里的文字转成可复制文本（中英混排）。
- 给 MarkItDown 补 OCR 短板：扫描版 PDF 先用 `pdftoppm` 转图片，再逐张 OCR。
- 批量识别发票/名片/表格截图里的文字。
- 不想装系统级 tesseract/语言包的环境（纯 pip 跨平台）。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"   # 用工具箱的 uv
uv venv .venv-ocr --python 3.11 && source .venv-ocr/bin/activate
uv pip install rapidocr-onnxruntime        # 实测安装约 10 秒；venv 约 475MB（含 onnxruntime/opencv 等）
```

**命令行**（最快上手）：

```bash
rapidocr_onnxruntime -img ocr_test.png
# 输出每行：[[四点坐标], '文字', 置信度]
```

**Python API**：

```python
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
result, elapse = engine("ocr_test.png")
for box, text, score in result:
    print(text, round(score, 3))
```

**扫描 PDF 组合拳**（本机有 `pdftoppm`）：

```bash
pdftoppm -png -r 200 scan.pdf page          # 生成 page-1.png / page-2.png …
for f in page-*.png; do rapidocr_onnxruntime -img "$f"; done
```

## 实测记录（2026-12-23）

用 PIL 画了一张白底中英文图片（Noto CJK 字体，38px），跑 RapidOCR：

```
elapse: [2.38s 检测, 0.003s 方向分类, 0.19s 识别]
每日工具淘金2026 -> 0.999
RapidOcR works offline -> 0.971
```

CLI 输出同样是两行结果（0.9986 / 0.9712），一致。

## 坑与限制

- `requires_python <3.13`：Python 3.13 装不了（3.11 实测 OK）。
- 依赖偏重：venv 约 **475MB**（onnxruntime + opencv-python 等），首次 import 要加载模型（几秒）。
- 默认 CPU 推理；大图会慢，可加 `--max_side_len` 限制边长。
- 不认手写体、复杂倾斜/遮挡；版面分析（表格结构）要自己按坐标框拼。
- 本机系统其实已带 `tesseract 5.3.0`（含 chi_sim/eng 语言包）——要零依赖直接用 tesseract 也行；RapidOCR 的优势是纯 pip、不依赖系统包。
- 首次安装会从 PyPI 拉不少轮子（onnxruntime/opencv），离线环境需提前打包缓存。

## 来源

- GitHub：https://github.com/RapidAI/RapidOCR
- PyPI：https://pypi.org/project/rapidocr-onnxruntime/（实测 1.4.4）
