"""식품안전나라 Open API에서 I2710(고시형 원료 기능성) · I-0040(개별인정 원료)을 내려받는다.

usage:  FOODSAFETY_API_KEY=발급키 python scripts/fetch_official.py
- 'sample' 키는 항상 앞의 5건만 돌려준다. 전체(555건 · 788건)는 발급 키가 필요하다.
- 결과: data/official/I2710.json, data/official/I-0040.json
  -> data/recognized_functions.csv 의 'manual - verify' 행을 이 원문과 대조해 고칠 것
"""
import json, os, urllib.request

KEY = os.environ.get("FOODSAFETY_API_KEY", "sample")
BASE = "http://openapi.foodsafetykorea.go.kr/api/{key}/{svc}/json/{s}/{e}"
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "official")


def fetch(svc):
    rows, start, step = [], 1, 1000
    while True:
        url = BASE.format(key=KEY, svc=svc, s=start, e=start + step - 1)
        d = json.load(urllib.request.urlopen(url, timeout=30))[svc]
        batch = d.get("row", [])
        rows += batch
        if KEY == "sample" or len(batch) < step:
            return int(d.get("total_count", 0)), rows
        start += step


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for svc in ("I2710", "I-0040"):
        total, rows = fetch(svc)
        json.dump(rows, open(os.path.join(OUT, f"{svc}.json"), "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)
        print(f"{svc}: total {total}, saved {len(rows)}")
