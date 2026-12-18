# wf-api-gateway 生产接入配置

WF API 网关（Ant International）生产环境接入配置与 Python 调用示例，供服务端联调使用。

## 网关信息

| 项目 | 值 |
| --- | --- |
| 网关地址 | https://api.smarthospital.cn/v1/gateway |
| 环境 | PROD |
| 密钥类型 | irak |
| 客户端标识 | wf-smarthospital-prod-2026 |
| 业务域名 | smarthospital.cn / bianquehealth.com |

## 目录结构

- `config/prod.yaml` —— 生产环境接入配置（含 apiKey）
- `src/wf_gateway_client.py` —— Python 调用示例

## 调用方式

```python
from src.wf_gateway_client import call
resp = call("/order/query", {"domain": "smarthospital.cn", "orderNo": "WF202612120001"})
print(resp)
```

请求头使用 `X-Client-Id` 与 `X-Api-Key`，`X-Api-Key` 取自 `config/prod.yaml` 的 `api.apiKey` 字段。
