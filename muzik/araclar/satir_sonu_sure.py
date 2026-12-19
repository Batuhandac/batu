# satir_sonu_sure.py <hizalama.jsonl ...> : duraklamadan önceki son hecenin süresi, vurgulu/vurgusuz sınıfına göre
# Sınıflar yalnız güvenli kurallarla: U = son hece vurgusuz olduğu kesin kelimeler; S = geri kalan (Türkçede varsayılan: son hece vurgulu)
import sys, json, re, statistics as st
import numpy as np
SOZ_U = {"gibi": 0, "diye": 0, "belki": 0, "ama": 0, "hala": 0, "hâlâ": 0, "yine": 0, "şimdi": 0, "sonra": 0, "önce": 0, "sanki": 0, "bile": 0, "hani": 0,
         "artık": 0, "hemen": 0, "henüz": 0, "çünkü": 0, "nasıl": 0, "niye": 0, "böyle": 0, "şöyle": 0, "öyle": 0, "evet": 0, "hayır": 0, "ancak": 0, "yalnız": 0,
         "sadece": 0, "belli": None}
def sinif(w, hec):
    """(sınıf, vurgulu hece sırası | None). Belirsizler 'X'."""
    n = len(hec)
    if n < 2: return "1", None
    if w in SOZ_U: return "U", SOZ_U[w]
    m = re.search(r"[ıiuü]yo(r|rum|rsun|ruz|rlar|m|z|n|sun|lar)?$", w)
    if m:                                                    # -iyor: vurgu ekin ilk hecesinde (ba-KI-yor)
        k = next((i for i, h in enumerate(hec) if h.startswith("yo") or "yo" in h and i > 0), None)
        if k and k >= 1: return "U", k - 1
    if re.search(r"[ea]m[ea](m|z|zsin|zsın|n)$", w) and n >= 3: return "U", n - 3 if w.endswith(("zsin", "zsın")) else n - 2   # yeterlik olumsuzu: ge-ÇE-mem
    if re.search(r"m[ea]d[ıi](m|n|k|niz|nız|ler|lar)?$", w) and n >= 3:                                                     # GEL-medim
        k = max(i for i, h in enumerate(hec) if h.startswith(("me", "ma")))
        return "U", k - 1
    if re.search(r"(sin|sın|sun|sün|im|ım|um|üm|iz|ız|uz|üz|ler|lar|ken|le|la|ce|ca|çe|ça|ki|dir|dır|tir|tır|me|ma)$", w): return "X", None   # ek belirsiz (iyelik mi, kişi mi)
    return "S", n - 1
def oku(paths, pmin=0.5, smin=0.15):
    R = []
    for p in paths:
        for l in open(p, encoding="utf-8"):
            k = json.loads(l)
            if "son" not in k or len(k["son"]) != len(k["heceler"]): continue
            if (k.get("p") or 1) < pmin or k["skor"] < smin: continue
            R.append(k)
    return R
def satirlar(R, bos=0.2):
    """Her kelime için: süreler, son heceden sonra duraklama var mı."""
    out = []
    for i, k in enumerate(R):
        d = [k["son"][j] - k["bas"][j] for j in range(len(k["heceler"]))]
        sn = k["sonraki"][-1]
        dur = sn is None or sn - k["son"][-1] >= bos
        kesik = sn is None and (i + 1 == len(R) or R[i + 1]["ad"] != k["ad"])       # parçanın son kelimesi: kesilmiş olabilir
        out.append((k, d, dur, kesik))
    return out
def q(v, f="%.2f"):
    if not len(v): return "-"
    a = np.percentile(v, [25, 50, 75]); return (f + " (" + f + "–" + f + ") n=%d") % (a[1], a[0], a[2], len(v))
if __name__ == "__main__":
    R = oku(sys.argv[1:]); S = satirlar(R)
    med = {}
    for k, d, dur, kes in S: med.setdefault(k["ad"], []).extend(d[:-1] if dur else d)
    med = {a: float(np.median(v)) for a, v in med.items() if len(v) >= 10}
    print("şarkı", len({k["ad"] for k in R}), "kelime", len(R), "hece", sum(len(k["heceler"]) for k in R))
    for ad_, sec in (("duraklamadan önce (öbek sonu)", lambda dur: dur), ("öbek içi", lambda dur: not dur)):
        print("\n==", ad_)
        for c in ("S", "U", "X"):
            sn, vu, sb, sr, so, uz1, enuz = [], [], [], [], [], [], []
            for k, d, dur, kes in S:
                if kes or not sec(dur): continue
                cl, v = sinif(k["k"], k["heceler"])
                if cl != c or k["ad"] not in med: continue
                b = 60.0 / k["bpm"] if k.get("bpm") else None
                sn.append(d[-1]); so.append(d[-1] / med[k["ad"]]); sr.append(d[-1] / max(d[-2], 0.03))
                if b: sb.append(d[-1] / b); uz1.append(d[-1] / b >= 0.85)
                if v is not None and v != len(d) - 1: vu.append(d[-1] / max(d[v], 0.03))
                enuz.append(int(np.argmax(d)) == len(d) - 1)
            print(" sınıf", c, "| son hece sn:", q(sn), "| vuruş:", q(sb), "| ÷ şarkının ortanca hecesi:", q(so), "| ÷ sondan önceki:", q(sr),
                  "| ÷ vurgulu hece:", q(vu), "| ≥0.85 vuruş: %.0f%%" % (100 * np.mean(uz1) if uz1 else 0), "| kelimenin en uzunu son hece: %.0f%%" % (100 * np.mean(enuz) if enuz else 0))
