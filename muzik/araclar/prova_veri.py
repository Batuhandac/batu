"""Zamanlama dosyasından prova (karaoke) sayfasının verisini üretir.

Kullanım: python3 prova_veri.py <zamanlama_orijinal.json> <cikti.json>
Her satırı, yazılışı bozmadan (büyük harf, noktalama, şapka, kesme işareti) hecelere böler.
"""
import sys, json

src, dst = sys.argv[1], sys.argv[2]
d = json.load(open(src, encoding="utf-8"))
low = lambda c: {"I": "ı", "İ": "i"}.get(c, c.lower())

lines = []
for ln in d["satirlar"]:
    text, pos, parts = ln["text"], 0, []
    for k, sy in enumerate(ln["syl"]):
        start = pos
        while pos < len(text) and not low(text[pos]).isalpha(): pos += 1   # baştaki tırnak vb.
        for ch in sy.get("y", sy["t"]):                                        # yazılışı (söylenişi farklıysa "y")
            if text[pos] == "'" and ch != "'": pos += 1                       # hecenin içindeki kesme (Müslüm'ü)
            assert low(text[pos]) == ch, (ln["key"], sy["t"], text[pos:])
            pos += 1
        if k == len(ln["syl"]) - 1: pos = len(text)
        else:
            while pos < len(text) and not low(text[pos]).isalpha(): pos += 1
        parts.append([text[start:pos], sy["n"][0][1], sy["n"][-1][2]])
    lines.append({"sec": ln["sec"], "p": parts})

# Vokalsiz bölümler (giriş, drop arası, çıkış) için etiketler
gaps, prev_end = [], 0.0
for l in lines:
    s = l["p"][0][1]
    if s - prev_end > 5: gaps.append([round(prev_end, 2), round(s - 0.3, 2), "Giriş" if prev_end == 0 else "Ara"])
    prev_end = l["p"][-1][2]
gaps.append([round(prev_end, 2), d["sure"] + 5, "Çıkış"])
json.dump({"bpm": d["bpm"], "lines": lines, "gaps": gaps}, open(dst, "w", encoding="utf-8"), ensure_ascii=False)
print(len(lines), "satır;", "boşluklar:", gaps)
