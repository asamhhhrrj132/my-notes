# xh · 比 curl 顺手的命令行 HTTP 客户端

> 一句话：HTTPie 风格的现代替代品，Rust 写的单文件二进制（v0.26.3），语法短、JSON 自动高亮格式化、内置下载。

- 类别：CLI / API 调试
- 收录日期：2026-12-22
- 验证状态：已实测 v0.26.3（Linux x86_64 musl 静态版；本地 HTTP 服务 GET 请求返回正常）
- 上手难度：低

## 适用场景

- 临时调一个接口：`xh GET https://api.example.com/users`，比 curl 少敲一堆参数。
- POST JSON：`xh POST url name=张三 age:=30`（`=` 是字符串，`:=` 是原始 JSON 类型）。
- 看响应头 / 只取 body / 下载文件。
- 脚本里做简单接口调用（输出干净、退出码可靠）。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"
xh --version     # xh 0.26.3
```

常用姿势：

```bash
xh GET http://127.0.0.1:8765/data.json         # 自动格式化 JSON
xh --body GET http://127.0.0.1:8765/data.json  # 只要 body
xh post http://example.com/api name==张三 age:=30   # 发 JSON
xh -H "Authorization: Bearer TOKEN" GET https://api.example.com/me
xh --download https://example.com/file.zip -o out.zip
xh GET https://api.example.com 2>/dev/null     # 只看响应
```

## 实测记录（2026-12-22）

```
$ xh --body GET http://127.0.0.1:8765/data.json
{"ok":true,"msg":"hello hurl"}
```

## 坑与限制

- URL 头里的 `http://` 可以省略（`xh GET :8080/api`），但写全更保险。
- 没有自带断言测试功能——要写测试用 hurl。
- 传 header 用 `-H`；`curl -d @file` 对应 `xh POST url < json.txt` 或 `@file` 写法。
- 二进制是 linux x86_64 musl 版，其他平台去 GitHub Releases 取。

## 来源

- GitHub：https://github.com/ducaale/xh
- release：https://github.com/ducaale/xh/releases/tag/v0.26.3
- 本机二进制 sha256：`188e67ca70b7b8e4d894803b5bd8b4e0fc2a1616d6c5527587454f1f67d86c08`
