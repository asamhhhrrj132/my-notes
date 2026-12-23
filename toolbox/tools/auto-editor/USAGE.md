# auto-editor · 自动剪掉视频/音频里的静音段

> 一句话：一条命令分析音轨响度，把静音/空白段自动剪掉（或加速），零 API Key、纯本地跑（v23.32.1）。

- 类别：CLI / 音视频处理
- 收录日期：2026-12-23
- 验证状态：已实测 v23.32.1（自造 15s「有声-静音-有声」MP4 → 剪成 10.4s，`.venv` 临时安装，未入 `bin/`）
- 上手难度：中（安装有版本坑，见下）

## 适用场景

- 录屏/口播/会议录像里停顿太多，一键剪掉死气沉沉的静音段。
- 给音频/视频做粗剪，输出剪完的成片或时间线（导出给剪辑软件）。
- 批量整理素材：留说话、去空白。

## 上手步骤

> 重要：新版（31.x）内置二进制要求 GLIBC ≥ 2.38，这台 Debian 12 是 2.36 跑不起来。
> 下面这套 **23.32.1（纯 Python 版）** 实测可用。

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"   # 用工具箱的 uv
uv venv .venv-ae --python 3.11
source .venv-ae/bin/activate
# ① 先 --no-deps 装 auto-editor（它的 av==10.0.0 依赖在 py3.11 没有轮子，会去编译失败）
uv pip install --no-deps 'auto-editor==23.32.1'
# ② 再补依赖：numpy 必须 <2（脚本用了已删除的 np.float_）；av 用新版即可
uv pip install 'numpy==1.26.4' av pillow
auto-editor --version     # 23w32a (23.32.1)
```

依赖：本机已有 **ffmpeg 5.1.9**（必需）。

基本用法：

```bash
auto-editor input.mp4 --output trimmed.mp4 --no-open
auto-editor input.mp4 --output trimmed.mp4 -m 0.2s --no-open   # 说话前后多留 0.2s
auto-editor input.mp4 -s 10 --no-open -o fast.mp4               # 静音段不剪掉，改成 10 倍速
auto-editor input.mp4 -ex audio -o out.wav --no-open            # 只导出音频（-ex 换导出模式）
```

## 实测记录（2026-12-23）

用 ffmpeg 造了 15s 测试视频：5s 440Hz 正弦 → 5s 静音 → 5s 正弦。

```
$ ffprobe -v error -show_entries format=duration -of csv=p=0 input.mp4
15.000000

$ auto-editor input.mp4 --output trimmed.mp4 --no-open
Finished. took 0.61 seconds (0:00:01)

$ ffprobe -v error -show_entries format=duration -of csv=p=0 trimmed.mp4
10.400000
```

15.0s → 10.4s，5 秒静音被剪掉（两侧留了一点默认余量）。

## 坑与限制

- **新版 31.13.0 在 Debian 12 跑不起来**：内置二进制要 `GLIBC_2.38`，本机是 2.36 → 用 `auto-editor==23.32.1`。
- **直接 `uv pip install auto-editor==23.32.1` 会失败**：它依赖 `av==10.0.0`，cp311 没有轮子且要 pkg-config 编译 → 改用 `--no-deps` + 单独装新版 `av`。
- **numpy 必须 1.26.x**：numpy 2.x 删了 `np.float_`，运行时报 AttributeError。
- 不加 `--no-open` 时剪完会尝试调 `xdg-open` 打开成片，无桌面环境会刷一堆报错 → 一定加 `--no-open`。
- 纯 Python 版逐帧分析，**大视频慢**（实测 15s 视频 0.6 秒，长片要等）；高要求场景用新版（glibc 新系统）或桌面版。
- 默认按音轨响度判断静音；纯画面变化（无声）不会被剪。可用 `--edit` / `--mark-as-silent` 等参数调整。
- 剪完是重新编码，画质/码率看参数（`-c:v`、`-crf` 等按 auto-editor 文档）。

## 来源

- GitHub：https://github.com/WyattBlue/auto-editor
- PyPI：https://pypi.org/project/auto-editor/（实测版本 23.32.1）
- MetaWeb 上的技能介绍（含实测记录）：pin://7aabbbd10cbae03d8cafb071f45429997fa7d64cdc85f9f8234f2008bfb9da37i0
