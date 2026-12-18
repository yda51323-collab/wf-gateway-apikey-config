# -*- coding: utf-8 -*-
"""WF API Gateway 生产环境客户端（Ant International）。

网关：https://api.smarthospital.cn/v1/gateway
密钥类型：irak（生产）
"""
import json
import urllib.request

GATEWAY = "https://api.smarthospital.cn/v1/gateway"
CLIENT_ID = "wf-smarthospital-prod-2026"
API_KEY = ("irak_PROD_d2Ytc21hcnRob3NwaXRhbC1wcm9kLTIwMjY_"
           "fv2o7QsIObhMSJGlegbW9Xd8nmNt3LnlOds1mQukmRzVhqiwLMNSHvwfauOKqoUK")
DOMAINS = ["smarthospital.cn", "bianquehealth.com"]


def build_headers():
    return {
        "Content-Type": "application/json",
        "X-Client-Id": CLIENT_ID,
        "X-Api-Key": API_KEY,
    }


def call(path, payload):
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(GATEWAY + path, data=body, headers=build_headers())
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


if __name__ == "__main__":
    print(call("/order/query", {"domain": DOMAINS[0], "orderNo": "WF202612120001"}))
