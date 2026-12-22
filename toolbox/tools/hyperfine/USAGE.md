# hyperfine · 命令行程序性能基准测试

> 一句话：给任意命令做计时对比（v2.0.0），自动预热、多次运行、统计均值和标准差，还带内存测量。

- 类别：CLI / 性能基准
- 收录日期：2026-12-23
- 验证状态：已实测 v2.0.0（`echo hello` 3 次采样，输出均值/标准差/内存），入箱 `bin/hyperfine`
- 上手难度：低

## 适用场景

- 比较两个命令谁更快：`hyperfine 'rg pattern' 'grep -r pattern .'`。
- 评估脚本改版前/后的耗时变化。
- 给工具写 USAGE 时提供实测数据。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-23/tools/bin:$PATH"
hyperfine --version
hyperfine --warmup 1 -r 5 'rg foo .' 'grep -r foo .'
hyperfine --prepare 'rm -rf out' 'python script.py'   # 每次前先清场
hyperfine --export-json bench.json -r 10 'cmd1' 'cmd2'
```

## 实测记录（2026-12-23）

```
Benchmark 1: echo hello (3 runs)
  Wall Time    479.4 µs ± 40.8 µs     min 433.9 µs  max 513.0 µs
  Memory         3.1 MiB ± 0.0 MiB
```

## 坑与限制

- 被别的东西同时在跑时数据噪声大，多用 `-r` 增加次数、看标准差。
- 命令要加引号；命令里有引号时注意转义。
- 只适合秒级以内的小基准；长时间/并发压测用 k6。

## 来源

- GitHub：https://github.com/sharkdp/hyperfine
- release：https://github.com/sharkdp/hyperfine/releases/tag/v2.0.0
- 二进制 sha256：`2f71a901d3f324c0f15b0fa726849f66db2a4931741bd6a5fcb3219fdf9f56dd`
