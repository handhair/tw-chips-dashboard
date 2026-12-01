"""連線測試：從 GitHub 主機連證交所、期交所，把結果寫成公開註記（::notice:: / ::error::）"""
import time
import urllib.parse
import urllib.request

from chips import HEADERS, SSL_CONTEXT

TESTS = [
    ("證交所 指數", "GET", "https://www.twse.com.tw/rwd/zh/afterTrading/FMTQIK?date=20261101&response=json", None),
    ("證交所 法人", "GET", "https://www.twse.com.tw/rwd/zh/fund/BFI82U?type=day&dayDate=20261130&response=json", None),
    ("期交所 法人期貨", "POST", "https://www.taifex.com.tw/cht/3/futContractsDateDown",
     {"queryStartDate": "2026/11/30", "queryEndDate": "2026/11/30", "commodityId": "TXF"}),
    ("期交所 OpenAPI", "GET", "https://openapi.taifex.com.tw/v1/MarketDataOfMajorInstitutionalTradersDetailsOfFuturesContractsBytheDate", None),
]

for name, method, url, form in TESTS:
    data = urllib.parse.urlencode(form).encode() if form else None
    req = urllib.request.Request(url, data=data, headers=HEADERS, method=method)
    t = time.time()
    try:
        with urllib.request.urlopen(req, timeout=30, context=SSL_CONTEXT) as resp:
            body = resp.read()
        head = body[:60].decode("utf-8", "replace").replace("\n", " ").replace("\r", "")
        print(f"::notice title={name}::HTTP {resp.status}，{len(body)} bytes，{time.time() - t:.1f} 秒｜開頭：{head}", flush=True)
    except Exception as e:
        print(f"::error title={name}::{type(e).__name__}: {e}（{time.time() - t:.1f} 秒）", flush=True)
    time.sleep(3)
