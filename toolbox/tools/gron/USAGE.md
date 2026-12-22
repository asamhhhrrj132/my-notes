# gron · 把 JSON 拆成一行行可 grep 的赋值

> 一句话：`gron` 把嵌套 JSON 转成 `json.a.b = 1` 这种平铺语句，嵌套再深也能 piped 给 grep 定位路径（v0.7.1）。

- 类别：CLI / JSON 探索
- 收录日期：2026-12-22
- 验证状态：已实测 v0.7.1，二进制入箱 `bin/gron`
- 上手难度：低

## 适用场景

- 拿到一个很大的 API 响应，不知道想要的字段在哪个路径：`gron | grep keyword`。
- 向别人指路：直接给出 `json.data.items[0].id = 1` 这样的路径。
- 路径写起来像 JavaScript 赋值，方便 grep / 复制路径。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"
echo '{"ok":true,"items":[{"id":1,"name":"a"}]}' | gron
# json = {};
# json.items = [];
# json.items[0].id = 1;
# ...
curl -s https://api.example.com/x | gron | grep -i token
```

## 坑与限制

- gron 自身没有 `--version` 正式版本号（本包打印 `gron version dev`），以发布 tag v0.7.1 为准。
- 输出是 JavaScript 赋值风格，不是 JSON；要还原 JSON 用 ungron（本机未收）。
- 大响应行数多，记得配 grep。

## 来源

- GitHub：https://github.com/tomnomnom/gron
- release：https://github.com/tomnomnom/gron/releases/tag/v0.7.1（`gron-linux-amd64-0.7.1.tgz`）
- 二进制 sha256：`c41b8406a7de3e325c00404afeaf9324112e017cd3318aa32df4460ec48854a4`
