# satir_sonu_bicim.py <cikti.jsonl> <is.json ...> -- <hizalama.jsonl ...> : duraklamadan önceki son hecenin biçimi (seviye düşüşü, perde hareketi) ve vurgulu heceyle ilişkisi
import sys, json, numpy as np, soundfile as sf, parselmouth
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from satir_sonu_sure import sinif
a = sys.argv[2:]; i = a.index("--"); WAV = {}
for p in a[:i]:
    for j in json.load(open(p, encoding="utf-8")): WAV[j["ad"]] = j["wav"]
def st(f): return 12 * np.log2(f / 55.0)
onb = {}
def yukle(ad):
    if ad not in onb:
        onb.clear()
        x, fs = sf.read(WAV[ad]); x = x.mean(1) if x.ndim > 1 else x
        snd = parselmouth.Sound(x, fs); p = snd.to_pitch_ac(time_step=0.01, pitch_floor=70, pitch_ceiling=700)
        f = p.selected_array["frequency"]; t = p.xs()
        n = int(0.03 * fs); h = int(0.01 * fs)
        E = np.array([np.sqrt(np.mean(x[k * h:k * h + n] ** 2) + 1e-12) for k in range(max(1, (len(x) - n) // h))])
        onb[ad] = (t, f, 20 * np.log10(E + 1e-9))
    return onb[ad]
def parca(ad, t0, t1):
    t, f, E = yukle(ad); m = (t >= t0) & (t < t1); ff = f[m]; ff = ff[ff > 0]
    e = E[int(t0 / 0.01):max(int(t0 / 0.01) + 1, int(t1 / 0.01))]
    return (st(ff) if len(ff) else np.array([])), e
out = open(sys.argv[1], "w", encoding="utf-8")
for p in a[i + 1:]:
    R = [json.loads(l) for l in open(p, encoding="utf-8")]
    for n_, k in enumerate(R):
        n = len(k["heceler"])
        if "son" not in k or len(k["son"]) != n or n < 2 or k["ad"] not in WAV: continue
        sn = k["sonraki"][-1]; dur = sn is None or sn - k["son"][-1] >= 0.2
        kesik = sn is None and (n_ + 1 == len(R) or R[n_ + 1]["ad"] != k["ad"])
        if k.get("ek"): v = k["ek"]["vurgu"]; cl = "S" if (v is None or v == n - 1) else "U"; v = n - 1 if v is None else v
        else: cl, v = sinif(k["k"], k["heceler"])
        d = [k["son"][j] - k["bas"][j] for j in range(n)]
        if d[-1] > 2.5 or d[-1] < 0.06: continue
        fs_, es = parca(k["ad"], k["unlu"][-1], k["son"][-1])
        r = {"ad": k["ad"], "k": k["k"], "sinif": cl, "dur": bool(dur), "kesik": bool(kesik), "skor": k["skor"], "p": k.get("p"), "d_son": round(d[-1], 3), "key": (k.get("ek") or {}).get("key")}
        if len(es) >= 6:
            h = len(es) // 2; r["sev_yari"] = round(float(np.mean(es[h:]) - np.mean(es[:h])), 2)          # ikinci yarı − ilk yarı (dB): düz tutuş ≈ 0, sönme < 0
            r["sev_son"] = round(float(np.mean(es[-max(2, len(es) // 5):]) - np.max(es)), 2)               # son beşte bir − tepe
        if len(fs_) >= 9:
            u = len(fs_) // 3; r["perde_kay"] = round(float(np.median(fs_[-u:]) - np.median(fs_[:u])), 2)   # son üçte bir − ilk üçte bir (yarım ses)
            x_ = np.arange(len(fs_)); tr = np.polyval(np.polyfit(x_, fs_, 1), x_); r["perde_oynak"] = round(float(np.std(fs_ - tr)), 2)
            r["perde_aralik"] = round(float(np.percentile(fs_, 95) - np.percentile(fs_, 5)), 2)
            orta = np.median(fs_[u:len(fs_) - u]); r["giris"] = round(float(np.median(fs_[:max(2, len(fs_) // 6)]) - orta), 2); r["cikis"] = round(float(np.median(fs_[-max(2, len(fs_) // 6):]) - orta), 2)
            ad_ = np.abs(np.diff(fs_)); r["basamak"] = int(np.sum(ad_ > 0.7))
        if v is not None and v != n - 1:
            fv, ev = parca(k["ad"], k["unlu"][v], k["son"][v])
            r["tepe_fark"] = round(k["tepe_db"][-1] - k["tepe_db"][v], 2); r["d_oran"] = round(d[-1] / max(d[v], 0.03), 2)
            if len(fv) >= 3 and len(fs_) >= 3: r["perde_fark"] = round(float(np.median(fs_) - np.median(fv)), 2)
        elif n >= 2:
            fv, ev = parca(k["ad"], k["unlu"][-2], k["son"][-2])
            r["tepe_fark_onceki"] = round(k["tepe_db"][-1] - k["tepe_db"][-2], 2)
            if len(fv) >= 3 and len(fs_) >= 3: r["perde_fark_onceki"] = round(float(np.median(fs_) - np.median(fv)), 2)
        out.write(json.dumps(r, ensure_ascii=False) + "\n")
out.close()

# ---- özet: son hecenin perde biçimi (eşik 0,7 yarım ses) ----
def bicim(r):
    if "giris" not in r: return None
    g, c, a = r["giris"], r["cikis"], r["perde_aralik"]
    if c <= -0.7: return "sonda düşüş"
    if c >= 0.7: return "sonda çıkış"
    if g <= -0.7: return "alttan giriş"
    if g >= 0.7: return "üstten giriş"
    if a >= 1.0 or r["perde_oynak"] >= 0.3: return "titreşim/süs"
    return "düz"
R = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8")]
R = [r for r in R if r["skor"] >= 0.15 and (r.get("p") or 1) >= 0.5 and not r["kesik"] and r["dur"]]
for ad, L in (("hepsi", R), ("son hece vurgulu", [r for r in R if r["sinif"] == "S"]), ("son hece vurgusuz", [r for r in R if r["sinif"] == "U"]), ("0,45 sn'den uzun", [r for r in R if r["d_son"] >= 0.45])):
    b = [x for x in map(bicim, L) if x]
    if not b: continue
    print("%-18s n=%-4d" % (ad, len(b)), " | ".join("%s %.0f%%" % (k, 100 * b.count(k) / len(b)) for k in ("sonda düşüş", "sonda çıkış", "alttan giriş", "üstten giriş", "titreşim/süs", "düz")),
          "| süre %.2f sn" % np.median([r["d_son"] for r in L]))
