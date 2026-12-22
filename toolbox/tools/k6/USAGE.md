# k6 · 开发者友好的 API 负载测试

> 一句话：用 JavaScript 写压测脚本，`k6 run` 模拟并发用户打接口，输出 QPS、延迟分位数、失败率（Grafana 出品，v2.4.0）。

- 类别：CLI / 性能测试
- 收录日期：2026-12-22
- 验证状态：已实测 v2.4.0（本地接口 2 VU、5 次迭代跑通，输出延迟与吞吐）；**二进制 67MB 未入箱**，按需从官方下载
- 上手难度：中

## 适用场景

- 想知道接口能扛多少并发、延迟 p95 是多少。
- 改版后回归性能：同一份脚本跑前后对比。
- CDN/网关/API 的冒烟压测。

## 上手步骤

二进制较大未入箱；下载（~31MB tar.gz，解压得 k6）：

```bash
curl -LO https://github.com/grafana/k6/releases/download/v2.4.0/k6-v2.4.0-linux-amd64.tar.gz
tar xzf k6-v2.4.0-linux-amd64.tar.gz && ./k6-v2.4.0-linux-amd64/k6 version
```

写 `k6-demo.js`：

```javascript
import http from 'k6/http';
import { check } from 'k6';
export const options = { vus: 2, iterations: 5 };
export default function () {
  const res = http.get('http://127.0.0.1:8767/data.json');
  check(res, { 'status 200': (r) => r.status === 200 });
}
```

```bash
k6 run k6-demo.js
```

## 实测记录（2026-12-22）

```
default ✓ [ 100% ] 2 VUs  5/5 shared iters
iteration_duration: avg=3.6ms  p(95)=7.69ms
```

## 坑与限制

- 压测只打你自己的或已获授权的服务，别对公网陌生地址压。
- 默认 VU 和时长较大时注意资源；先 `--vus 2 --iterations 5` 试跑。
- 本机没有存 k6 二进制，要用时按上面命令下；版本以官方 release 为准。

## 来源

- 官网：https://k6.io
- GitHub：https://github.com/grafana/k6
- release：https://github.com/grafana/k6/releases/tag/v2.4.0
