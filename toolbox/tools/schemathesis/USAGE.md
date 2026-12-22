# Schemathesis · 按 OpenAPI 规范自动测接口

> 一句话：给一份 OpenAPI/Swagger 定义，它自动生成大量请求去怼你的接口，检查有没有 500、有没有不符合规范的返回（Python 工具，用 uv 临时跑）。

- 类别：CLI / API 自动化测试
- 收录日期：2026-12-22
- 验证状态：已实测（用 `uv tool run` 临时安装，对本地示例 OpenAPI 3.0 规范跑通，能报出 ST101/ST204 问题）
- 上手难度：中

## 适用场景

- 已有一份 OpenAPI（swagger）文档，想快速看看接口有没有明显 bug。
- 接口改版后做回归：自动发请求并校验响应是否符合 schema。
- 找边界问题：空值、超长字符串、异常参数类型。

## 上手步骤

不用预装，借助工具箱的 uv：

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"
uv tool run --python 3.11 schemathesis run openapi.json --url http://127.0.0.1:8765 --checks all
```

想长期用可以装成命令：`uv tool install schemathesis`，之后用 `st run ...`（新版 CLI 名）或 `schemathesis run ...`。

常用参数：

```bash
st run openapi.json --url https://api.example.com        # 指定服务地址
st run openapi.json --url ... --checks all              # 开启全部检查
st run openapi.json --url ... -H "Authorization: Bearer TOKEN"   # 带鉴权头
st run openapi.json --url ... --max-examples 50         # 控制发请求数量
```

## 实测记录（2026-12-22）

对一个本地示例规范（GET /data.json）运行：

```
Test Phases: ❌ Coverage  ✅ Fuzzing
Failures:  ❌ ST101 Server error: 1   ❌ ST204 Wrong response to undeclared method: 1
Test cases: 3 generated, 1 found 2 unique failures
```

（示例用的 Python 自带静态服务，不认识的请求方法返回 501，被它当成问题报出来——正好说明检查生效。）

## 坑与限制

- 发请求量大，对线上服务要加 `--max-examples` 或先用测试环境。
- 报出的 failure 有误报可能（服务端对 OPTIONS/HEAD 等方法的处理未声明），看 `st explain ST204` 这类说明再判断。
- 第一次用会下载较多 Python 依赖（uv 缓存后很快）。
- 只支持规范驱动的测试，复杂的业务逻辑断言还得靠 hurl/pytest 这类补。

## 来源

- 官网：https://schemathesis.io
- GitHub：https://github.com/schemathesis/schemathesis
- PyPI：https://pypi.org/project/schemathesis/
