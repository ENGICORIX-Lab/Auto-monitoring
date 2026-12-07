import os, sys, json
from datetime import datetime, timedelta
sys.path.insert(0, ".")
import update_data as u
targets = {n: (o, d, t) for n, o, d, t in json.load(open("probe/nod.json"))}
ops = {"물품": "getBidPblancListInfoThngPPSSrch02", "용역": "getBidPblancListInfoServcPPSSrch02", "공사": "getBidPblancListInfoCnstwkPPSSrch02"}
out, days = {}, sorted({(d, t) for o, d, t in targets.values()})[:6]
for day, typ in days:
    dt = datetime.strptime(day, "%Y-%m-%d")
    page = 1
    while page <= 6 and len(out) < 12:
        rows, total = u.g2b_items(ops[typ], {"numOfRows": 999, "pageNo": page, "inqryDiv": 1,
                                             "inqryBgnDt": dt.strftime("%Y%m%d0000"), "inqryEndDt": dt.strftime("%Y%m%d2359")})
        for r in rows:
            if r.get("bidNtceNo") in targets:
                out[r["bidNtceNo"]] = {k: v for k, v in r.items() if v and any(w in k for w in ("Dt", "dt", "Date", "Nm", "Mthd", "Kind"))}
        if page * 999 >= total:
            break
        page += 1
os.makedirs("out", exist_ok=True)
json.dump(out, open("out/close.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("found", len(out))
