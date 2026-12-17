#!/usr/bin/env python3
"""Şarkıyı kâğıt üstünde denetler: vurgu-ezgi uyumu, ezgi-akor uyumu, nefes yerleri, ses aralığı, uzun notadaki ünlüler, satır sonu kafiyesi.
Kullanım: python3 denetim.py <sarki_klasoru> [ton]    (tanim.json, zamanlama_orijinal.json, vurgu.json okur; hiçbir şey yazmaz)"""
import json, sys, os, re
D = sys.argv[1]; TON = int(sys.argv[2]) if len(sys.argv) > 2 else 0
T = json.load(open(os.path.join(D, "tanim.json"), encoding="utf-8"))
Z = json.load(open(os.path.join(D, "zamanlama_orijinal.json"), encoding="utf-8"))
V = json.load(open(os.path.join(D, "vurgu.json"), encoding="utf-8"))
PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
def midi(n):
    m = re.match(r"([A-G])([#b]?)(-?\d)", n); return 12 * (int(m.group(3)) + 1) + PC[m.group(1)] + {"#": 1, "b": -1, "": 0}[m.group(2)]
AD = ["Do", "Do#", "Re", "Mi♭", "Mi", "Fa", "Fa#", "Sol", "La♭", "La", "Si♭", "Si"]
AKOR = {"Gm": [7, 10, 2], "F": [5, 9, 0], "Eb": [3, 7, 10], "D7": [2, 6, 9, 0], "Dm7": [2, 5, 9, 0], "Cm": [0, 3, 7],
        "Ebmaj7": [3, 7, 10, 2], "Abmaj7": [8, 0, 3, 7]}
GAM = {7, 9, 10, 0, 2, 3, 5}
def toks(k):
    out = []
    for t in T["L"][k][1].split("|"):
        s, n, a, b = t.split(); out.append([s, midi(n), float(a), float(b)])
    return out
BEAT = 60 / Z["bpm"]
print("== 1. VURGU–EZGİ ==  (ağırlık = süre + vuruş payı + perde payı; vurgulu hece kelimenin en ağır hecesi olmalı)")
def agirlik(tk, word):
    ort = sum(x[1] for x in word) / len(word)
    w = []
    for s, m, a, b in word:
        vur = 0.5 if abs(a % 2) < 1e-6 else 0.25 if abs(a % 1) < 1e-6 else 0.0
        w.append((b - a) + vur + 0.1 * (m - ort))
    return w
sorun = 0
for k, words in V.items():
    if k.startswith("_"): continue
    tk = [x for x in toks(k) if x[0] != "~"]; i = 0
    assert sum(w[0] for w in words) == len(tk), (k, sum(w[0] for w in words), len(tk))
    for wi, (n, st, ad) in enumerate(words):
        word = tk[i:i + n]; i += n
        if st is None or n == 1: continue
        w = agirlik(tk, word); son_kelime = (wi == len(words) - 1)
        diger = [(j, w[j]) for j in range(n) if j != st and not (son_kelime and j == n - 1)]
        if not diger: continue
        j, wm = max(diger, key=lambda x: x[1])
        if wm > w[st] + 0.2:
            sorun += 1
            print(f"  {k:4s} {ad:14s} vurgu '{word[st][0]}' ({w[st]:.2f}) < '{word[j][0]}' ({wm:.2f})   " + " ".join(f"{s}:{b - a:.2f}@{a:g}" for s, m, a, b in word))
print(f"  işaretlenen kelime: {sorun}")

print("\n== 2. EZGİ–AKOR ==  (akor sesi olmayan, 0,75 vuruştan uzun ya da güçlü vuruşta 0,5+ vuruş süren notalar)")
say = {"akor": 0, "gam": 0, "gam_disi": 0}; sure = dict(say)
gorulen = set()
for sec in T["SONG"]:
    kod, ad, olcu, akorlar, satirlar = sec[0], sec[1], sec[2], sec[3], sec[4]
    bir_olcu = (sec[6] == 4)
    for li, k in enumerate(satirlar):
        tk = toks(k); n = len(tk)
        for ti, (s, m, a, b) in enumerate(tk):
            ak = akorlar[li] if bir_olcu else akorlar[min(2 * li + int(a // 4), len(akorlar) - 1)]
            pc = m % 12; tur = "akor" if pc in AKOR[ak] else "gam" if (pc in GAM or (ak == "D7" and pc == 6)) else "gam_disi"
            say[tur] += 1; sure[tur] += b - a
            guclu = abs(a % 2) < 1e-6
            if tur != "akor" and ((b - a) >= 0.75 or (guclu and (b - a) >= 0.5)) and (kod.rstrip("123"), k, ti) not in gorulen:
                gorulen.add((kod.rstrip("123"), k, ti))
                sonra = tk[ti + 1] if ti + 1 < n else None
                coz = ""
                if sonra:
                    ak2 = akorlar[li] if bir_olcu else akorlar[min(2 * li + int(sonra[2] // 4), len(akorlar) - 1)]
                    coz = "→ adımla akor sesine çözülüyor" if abs(sonra[1] - m) <= 2 and sonra[1] % 12 in AKOR[ak2] else "→ çözülmüyor"
                print(f"  {ad:16s} {k:4s} '{s}' {AD[pc]:4s} / {ak:6s} süre {b - a:.2f} başlangıç {a:g} {'(güçlü vuruş)' if guclu else ''} {tur} {coz}")
top = sum(sure.values())
print("  süreye göre: akor sesi %.0f%% | gam içi geçiş %.0f%% | gam dışı %.0f%%" % (100 * sure["akor"] / top, 100 * sure["gam"] / top, 100 * sure["gam_disi"] / top))

print("\n== 3. NEFES ==  (en az 0,30 sn boşluklar arasındaki kesintisiz söyleme)")
H = []
for ln in Z["satirlar"]:
    for sy in ln["syl"]:
        H.append((sy["n"][0][1], sy["n"][-1][2], ln["sec"], ln["text"], sy.get("s", "")))
H.sort()
parca = []; bas = H[0][0]; n = 1; ilk = H[0]
for i in range(1, len(H)):
    gap = H[i][0] - H[i - 1][1]
    if gap >= 0.30:
        parca.append((bas, H[i - 1][1], n, ilk[2], gap)); bas = H[i][0]; n = 0; ilk = H[i]
    n += 1
parca.append((bas, H[-1][1], n, ilk[2], 9))
uzun = sorted(parca, key=lambda p: p[0] - p[1])[:6]
for a, b, n, sec, gap in uzun: print(f"  {a:6.1f}–{b:6.1f} sn  {b - a:4.1f} sn kesintisiz, {n:2d} hece ({sec}); ardından {gap:.2f} sn boşluk")
kisa = sorted([p for p in parca if p[4] < 9], key=lambda p: p[4])[:5]
print("  en kısa nefes boşlukları:", ", ".join(f"{p[1]:.1f}. sn {p[4]:.2f} sn" for p in kisa))
# satır aralarındaki boşluklar
ara = []
S = Z["satirlar"]
for i in range(len(S) - 1):
    e = S[i]["syl"][-1]["n"][-1][2]; b = S[i + 1]["syl"][0]["n"][0][1]
    if S[i]["sec"] == S[i + 1]["sec"]: ara.append((b - e, S[i]["sec"], S[i]["text"][:28]))
ara.sort(); print("  aynı bölümde satır arası en kısa boşluklar:", "; ".join(f"{g:.2f} sn ({sec}: {t}…)" for g, sec, t in ara[:5]))

print("\n== 4. SES ARALIĞI ==  (ton %+d; erkek sesi bir oktav aşağıda söyler)" % TON)
def nota(m): m = m + TON - 12; return "%s%d" % (AD[m % 12], m // 12 - 1)
ORT = {}; gorulen_b = set()
for sec in T["SONG"]:
    if tuple(sec[4]) in gorulen_b or sec[0] == "tag": continue
    gorulen_b.add(tuple(sec[4]))
    ms = [(b - a, m) for k in sec[4] for s, m, a, b in toks(k)]
    ORT[sec[0]] = sum(d * m for d, m in ms) / sum(d for d, m in ms)
    lo, hi = min(m for _, m in ms), max(m for _, m in ms); tot = sum(d for d, _ in ms)
    ms.sort(key=lambda x: x[1]); acc = 0; med = None
    for d, m in ms:
        acc += d
        if acc >= tot / 2: med = m; break
    ust = sum(d for d, m in ms if m >= hi - 2) / tot
    print(f"  {sec[1]:16s} {nota(lo)}–{nota(hi)}  ağırlık merkezi {nota(med)}  ortalama perde {ORT[sec[0]] + TON - 12:.1f}  en üst iki perdede geçen süre %{100 * ust:.0f}")
kitalar = [v for k, v in ORT.items() if k.startswith("verse")]; nak = [v for k, v in ORT.items() if k.startswith("chorus")]
if kitalar and nak:
    print("  nakarat ortalaması kıtalardan %.1f yarım ses yukarıda (kıtalar %s; nakarat %.1f)" % (nak[0] - sum(kitalar) / len(kitalar), ", ".join("%.1f" % (v + TON - 12) for v in kitalar), nak[0] + TON - 12))

print("\n== 5. UZUN NOTALAR VE TEPE NOTALAR ==")
UNLU = "aeıioöuüâî"
gor = set()
for k in T["L"]:
    tk = toks(k); son_hece = None
    for ti, (s, m, a, b) in enumerate(tk):
        if s != "~": son_hece = s; bas = a
        bit = b
        nxt = tk[ti + 1] if ti + 1 < len(tk) else None
        if nxt and nxt[0] == "~": continue
        if bit - bas >= 1.0:
            u = [c for c in son_hece if c in UNLU]; kapali = not son_hece[-1] in UNLU
            print(f"  {k:4s} '{son_hece}' {bit - bas:.2f} vuruş, ünlü '{u[-1] if u else '?'}'{' + kapanış ünsüzü ' + son_hece[-1] if kapali else ''}")
allm = [(m, k, s) for k in T["L"] for s, m, a, b in toks(k)]
mx = max(m for m, _, _ in allm)
print("  en tiz nota", nota(mx), ":", ", ".join(sorted({f"{k} '{s}'" for m, k, s in allm if m == mx})), "| bir alt:", ", ".join(sorted({f"{k} '{s}'" for m, k, s in allm if m == mx - 1 or m == mx - 2})))

print("\n== 6. SATIR SONU SESLERİ ==")
def son(t):
    t = re.sub(r"[^a-zçğıöşüâî ]", "", t.lower().replace("İ", "i")).strip().split()[-1]
    v = [i for i, c in enumerate(t) if c in UNLU]
    return t[v[-1]:] if v else t, (t[v[-2]:] if len(v) > 1 else t)
gorulen_c = set()
for sec in T["SONG"]:
    if tuple(sec[4]) in gorulen_c or sec[0].startswith(("tag", "post")): continue
    gorulen_c.add(tuple(sec[4]))
    print(f"  {sec[1]:16s}", " / ".join(f"{T['L'][k][0].split()[-1].strip('?.,')} [-{son(T['L'][k][0])[0]}]" for k in sec[4]))
