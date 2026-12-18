"""Vokal kanallarında cümle başına perde aralığı (yarım ses, %10-%90) ve sesli payı. Kullanım: aralik_olc.py <wav>... (indirilmiş veri: python3 -I)"""
import sys, numpy as np, soundfile as sf, pyworld as pw
from scipy.signal import resample_poly
def cumleler(f0, fp=0.01, bos=0.30, enaz=1.5, encok=6.0):
    v = f0 > 0; out = []; i = 0; n = len(f0)
    while i < n:
        if not v[i]: i += 1; continue
        j = i; son = i
        while j < n:
            if v[j]: son = j
            elif (j - son) * fp > bos: break
            j += 1
        if (son - i) * fp >= enaz: out.append((i, min(son + 1, i + int(encok / fp))))
        i = j + 1
    return out
for p in sys.argv[1:]:
    x, sr = sf.read(p, always_2d=True); x = x.mean(1)
    if sr != 16000: x = resample_poly(x, 16000, sr); sr = 16000
    e = np.sqrt(np.convolve(x ** 2, np.ones(160) / 160, "same"))[::160]
    f0, t = pw.dio(x.astype(np.float64), sr, f0_floor=70, f0_ceil=700, frame_period=10); f0 = pw.stonemask(x.astype(np.float64), f0, t, sr)
    n = min(len(f0), len(e)); f0 = f0[:n]; f0[20 * np.log10(e[:n] + 1e-9) < 20 * np.log10(np.percentile(e[:n], 99) + 1e-9) - 35] = 0
    R = []
    for a, b in cumleler(f0):
        m = 12 * np.log2(f0[a:b][f0[a:b] > 0] / 440)
        if len(m) > 40: R.append(np.percentile(m, 90) - np.percentile(m, 10))
    if R: print("%s\t%d\t%.2f" % (p, len(R), np.median(R)))
