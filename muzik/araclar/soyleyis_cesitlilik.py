"""Söyleyiş çeşitliliği: bir şarkının cümleleri (nefesten nefese) birbirinden ne kadar farklı söyleniyor?
Her cümle için hız (hece/sn), ortanca perde (yarım ses), düzey (dB) ve cümle içi perde aralığı ölçülür; 30 sn'lik pencerede
cümleler arası yayılım yazılır (hiz_oran = hızlı/yavaş cümle, perde_fark ve duzey_fark = en yüksek − en alçak cümle).
Girdi hece_hizala.py'nin iş dosyası ve çıktısıdır. Uzun kayıtlar 5 sn adımla kayan 30 sn'lik pencerelere bölünür.
Kullanım: python -I soyleyis_cesitlilik.py <is.json ...> -- <hizalama.jsonl ...>      (çıktı: satır başına bir JSON)
Gerekenler: numpy, soundfile, praat-parselmouth"""
import sys, json, numpy as np, soundfile as sf, parselmouth, collections
a = sys.argv[1:]; i = a.index("--"); WAV = {}
for p in a[:i]:
    for j in json.load(open(p, encoding="utf-8")): WAV[j["ad"]] = j["wav"]
H = collections.defaultdict(list)
for p in a[i + 1:]:
    for l in open(p, encoding="utf-8"):
        w = json.loads(l)
        for k in range(len(w["heceler"])): H[w["ad"]].append((w["bas"][k], w["son"][k], w["sonraki"][k] if w.get("sonraki") else None))
def st(f): return 12 * np.log2(f / 55.0)
def olc(ad):
    x, fs = sf.read(WAV[ad]); x = x.mean(1) if x.ndim > 1 else x
    snd = parselmouth.Sound(x, fs); pt = snd.to_pitch_ac(time_step=0.01, pitch_floor=70, pitch_ceiling=700)
    f = pt.selected_array["frequency"]; t = pt.xs()
    n = int(0.03 * fs); h = int(0.01 * fs)
    E = 20 * np.log10(np.array([np.sqrt(np.mean(x[k * h:k * h + n] ** 2) + 1e-12) for k in range(max(1, (len(x) - n) // h))]) + 1e-9)
    hs = sorted(H[ad]); cum = []; cur = [hs[0]]
    for q in hs[1:]:
        if q[0] - cur[-1][1] >= 0.30: cum.append(cur); cur = [q]
        else: cur.append(q)
    cum.append(cur); out = []
    for c in cum:
        if len(c) < 3: continue
        t0, t1 = c[0][0], c[-1][1]; m = (t >= t0) & (t < t1); ff = f[m]; ff = ff[ff > 0]
        if len(ff) < 10 or t1 - t0 < 0.5: continue
        e = E[int(t0 / 0.01):int(t1 / 0.01)]; s = st(ff)
        out.append(dict(t0=t0, t1=t1, hiz=len(c) / (t1 - t0), perde=float(np.median(s)), duzey=float(np.mean(e[e > e.max() - 25])), aralik=float(np.percentile(s, 90) - np.percentile(s, 10)), n=len(c)))
    return out
def yayilim(c):
    if len(c) < 4: return None
    hz = np.array([x["hiz"] for x in c]); return dict(n=len(c), hiz_cv=float(100 * hz.std() / hz.mean()), hiz_oran=float(np.percentile(hz, 90) / np.percentile(hz, 10)),
        perde_ss=float(np.std([x["perde"] for x in c])), perde_fark=float(max(x["perde"] for x in c) - min(x["perde"] for x in c)),
        duzey_ss=float(np.std([x["duzey"] for x in c])), duzey_fark=float(max(x["duzey"] for x in c) - min(x["duzey"] for x in c)),
        aralik_ort=float(np.median([x["aralik"] for x in c])), aralik_ss=float(np.std([x["aralik"] for x in c])))
for ad in H:
    c = olc(ad); dur = max(x["t1"] for x in c) if c else 0
    if dur <= 40:
        y = yayilim(c)
        if y: print(json.dumps(dict(ad=ad, pencere=None, **y)), flush=True)
    else:
        for b in np.arange(0, dur - 25, 5.0):
            y = yayilim([x for x in c if x["t0"] >= b and x["t1"] <= b + 30])
            if y: print(json.dumps(dict(ad=ad, pencere=float(b), **y)), flush=True)
