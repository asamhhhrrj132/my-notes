# Hurl · 用纯文本写 HTTP 请求和断言

> 一句话：把 HTTP 请求写成 `.hurl` 纯文本文件，状态码、响应体断言直接写在请求下面，一条 `hurl --test` 就能当接口冒烟测试跑，还能进 CI（v8.1.0）。

- 类别：CLI / API 测试
- 收录日期：2026-12-22
- 验证状态：已实测 v8.1.0（Linux x86_64，官方 sha256 校验通过；本地 HTTP 服务 GET + jsonpath 断言跑通）
- 上手难度：低

## 适用场景

- 给接口写冒烟测试：一个 `.hurl` 文件 = 一组请求 + 期望，人能读、git 能管。
- 验证某个 API 是否按约定返回（状态码、JSON 字段、响应时间）。
- 链式请求（先登录拿 token，再带着 token 调下一个接口）。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"
hurl --version     # hurl 8.1.0
```

写一个 `demo.hurl`：

```hurl
GET http://127.0.0.1:8765/data.json
HTTP 200
[Asserts]
jsonpath "$.ok" == true
jsonpath "$.msg" == "hello hurl"
```

跑测试：

```bash
hurl --test demo.hurl
# 失败时退出码非 0，会指出哪条断言没过
```

其他常用：

```bash
hurl --test *.hurl          # 批量跑
hurl --json demo.hurl       # 输出 JSON 报告
hurl --variable host=https://api.example.com demo.hurl   # 传变量，用 {{host}} 引用
hurlfmt demo.hurl           # 格式化 .hurl 文件
```

## 实测记录（2026-12-22）

```
$ hurl --test demo.hurl
Success demo.hurl (1 request(s) in 3 ms)
Executed files: 1 / Succeeded files: 1 (100.0%) / Failed files: 0
```

## 坑与限制

- 断言用 jsonpath 语法（`$.a.b`），数组用 `$[0].id`。
- 上传文件/表单用 `[Multipart]` / `[FormParams]` 段；详细语法看官方文档 hurl.dev。
- 二进制是 linux x86_64 gnu 版，macOS/Windows 去 GitHub Releases 取对应包。
- `--test` 才返回非 0 退出码，普通 `hurl file` 只是打印响应。

## 来源

- 官网：https://hurl.dev
- GitHub：https://github.com/Orange-OpenSource/hurl
- release：https://github.com/Orange-OpenSource/hurl/releases/tag/8.1.0
- 发布包 sha256：`b497e7ab328100c507f1f3323ebe7cc5990d831ae4f9473b74d40b02971da4ca`（hurl-8.1.0-x86_64-unknown-linux-gnu.tar.gz）
