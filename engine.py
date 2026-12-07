import re
from engine_base import estimate_bill, compare_plans

_W = {"one":1,"two":2,"three":3,"four":4,"five":5,"six":6,"seven":7,"eight":8,"nine":9}
def parse_kwh(text: str):
    m = re.search(r"\d[\d,]*(\.\d+)?", text)
    if m:
        return float(m.group(0).replace(",", ""))
    return None

def bill(kwh: float):
    b = estimate_bill(kwh)
    best = min(compare_plans(kwh), key=lambda p: p.get("total_uah", 1e18))
    return {"total": b.total, "best": best}
