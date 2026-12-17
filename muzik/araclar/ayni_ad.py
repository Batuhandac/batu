#!/usr/bin/env python3
"""Bir başlığı Deezer'da arar; adı birebir aynı olan kayıtları sanatçıya göre tekilleştirir, sıra değerlerinin dağılımını yazar.
Kullanım: ayni_ad.py cikti.json "Başlık" ...   (ağ: api.deezer.com; yalnız başlık metni gönderilir)"""
import json, sys, urllib.parse, urllib.request, time, re, unicodedata
UA = "title-check/1.0"
def norm(s):
    s = s.replace("İ", "i").replace("I", "ı").lower()
    s = s.translate(str.maketrans("ığüşöçâîû", "igusocaiu"))
    s = unicodedata.normalize("NFKD", s); s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"\(.*?\)|\[.*?\]", " ", s); s = re.sub(r"[^a-z0-9 ]+", " ", s); return re.sub(r" +", " ", s).strip()
out = {}
for q in sys.argv[2:]:
    rows = {}; total = None
    for idx in (0, 100, 200):
        url = "https://api.deezer.com/search?" + urllib.parse.urlencode({"q": q, "limit": 100, "index": idx})
        try: d = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40).read())
        except Exception as e: print("HATA", q, e); break
        total = d.get("total")
        for r in d.get("data", []):
            if norm(r.get("title", "")) != norm(q): continue
            a = r["artist"]["name"]
            if a not in rows or r.get("rank", 0) > rows[a]: rows[a] = r.get("rank", 0)
        if len(d.get("data", [])) < 100: break
        time.sleep(0.4)
    rk = sorted(rows.items(), key=lambda x: -x[1])
    taban = sum(1 for _, v in rk if v <= 150000); orta = sum(1 for _, v in rk if 150000 < v < 400000); ust = sum(1 for _, v in rk if v >= 400000)
    print("%-22s aynı adla %3d sanatçı | tabanda %3d | arada %2d | 400 bin üstü %2d | en yüksek: %s" % (q, len(rk), taban, orta, ust, ", ".join("%s %d" % (a[:18], v) for a, v in rk[:3])))
    out[q] = {"toplam_api": total, "sanatci": len(rk), "taban": taban, "arada": orta, "ust": ust, "ilk": rk[:5]}
    time.sleep(0.4)
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
