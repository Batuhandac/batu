# Iowa klarnet notalarıyla bağlı (legato) çalış: hafif kayma, gecikmeli hafif vibrato, oda.
# Kullanım: klarnet_cal.py <nota klasörü> <çıkış.wav> <uzunluk_sn> <olaylar.json: [[başla_sn, süre_sn, midi, şiddet 0-1], ...]> [ir.wav]
import sys, os, json, glob, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
D, OUT, L = sys.argv[1], sys.argv[2], float(sys.argv[3]); EV = json.load(open(sys.argv[4])); fs = 44100
IR = sys.argv[5] if len(sys.argv) > 5 else None
HP = float(os.environ.get("KL_HP", "160")); YANKI_DB = float(os.environ.get("KL_YANKI_DB", "-11"))
AD = ["c", "c#", "d", "d#", "e", "f", "f#", "g", "g#", "a", "a#", "b"]; OZ = json.load(open(os.path.join(D, "ozet.json")))
def ornek(m, din="mf"):
    for dm in (0, 1, -1, 2, -2):
        ad = f"IowaCl_{AD[(m+dm) % 12]}{(m+dm)//12 - 1}_{din}.wav"; p = os.path.join(D, ad)
        if os.path.exists(p):
            x, _ = sf.read(p); x = x if x.ndim == 1 else x.mean(1)
            a = np.abs(x); env = np.convolve(a, np.ones(441)/441, "same"); bas = int(np.argmax(env > 0.1*env.max()))
            return x, bas, (m + dm) + OZ[ad]["sapma_c"]/100.0      # örneğin gerçek perdesi (yarım ses)
    raise SystemExit(f"örnek yok: {m}")
y = np.zeros(int(L*fs)); EV = sorted(EV); onceki_m, onceki_son = None, -9
for k, e_ in enumerate(EV):
    t0, d, m, v = e_[:4]; o_ = e_[4] if len(e_) > 4 else {}
    x, bas, gm = ornek(int(m), o_.get("din", "mf")); bagli = onceki_m is not None and t0 - onceki_son < 0.06
    sonraki_bagli = k + 1 < len(EV) and EV[k+1][0] - (t0 + d) < 0.06
    xf = 0.035; n = int((d + (xf if sonraki_bagli else 0.09)) * fs) + 1; t = np.arange(n) / fs
    c = np.zeros(n)                                                          # sent cinsinden sapma
    kay = o_.get("kay", 0) / 1000.0
    if "alt" in o_: c += -100 * o_["alt"] * np.clip(1 - t / max(kay, 0.02), 0, 1) ** 2          # alttan yavaş kayış (yanık giriş)
    elif bagli: c += (onceki_m - m) * 100 * (np.clip(1 - t / kay, 0, 1) ** 2 if kay else np.exp(-t / 0.018))   # bağlı geçiş
    else: c += -25 * np.exp(-t / 0.035)                                      # cümle başı: hafif alttan giriş
    if d > 0.42:                                                             # gecikmeli vibrato: 0,22 sn sonra açılır, ±13 sent, 5,3 Hz
        g = np.clip((t - 0.22) / 0.35, 0, 1); c += o_.get("vib", 13) * g * np.sin(2*np.pi*o_.get("vhz", 5.3)*t + 0.6*k)
    if o_.get("dus"): c += -o_["dus"] * np.clip((t - (d - 0.14)) / 0.14, 0, 1) ** 2      # sonda ağlar gibi düşüş
    r = 2 ** ((m - gm) / 12 + c / 1200)                                      # okuma hızı
    bas_i = bas + (int(0.09*fs) if bagli else -int(0.004*fs))
    pos = bas_i + np.concatenate([[0], np.cumsum(r[:-1])])
    if pos[-1] >= len(x) - 2:                                                # örnek yetmezse son kısmı yavaşça söner
        pos = np.minimum(pos, len(x) - 2)
    s = np.interp(pos, np.arange(len(x)), x)
    e = np.ones(n)
    if bagli: e[:int(xf*fs)] = np.sin(np.linspace(0, np.pi/2, int(xf*fs)))   # eşit güçlü geçiş
    else: a = int(0.012*fs); e[:a] = np.linspace(0, 1, a)
    if sonraki_bagli: e[-int(xf*fs):] = np.cos(np.linspace(0, np.pi/2, int(xf*fs)))
    else: rl = int(0.09*fs); e[-rl:] *= np.linspace(1, 0, rl) ** 1.5
    if d > 0.6: e *= 10 ** ((1.2 * np.clip(t / d, 0, 1)) / 20)               # uzun notada hafif kabarma
    s = s * e * (0.35 + 0.65 * v)
    i = int(t0 * fs) - (int(xf*fs) if bagli else 0); i = max(0, i); j = min(len(y), i + len(s)); y[i:j] += s[:j-i]
    onceki_m, onceki_son = m, t0 + d
y = sosfilt(butter(2, HP, "hp", fs=fs, output="sos"), y)
st = np.stack([y * 0.92, y * 1.0])                                            # biraz sağda
if IR:
    h, hfs = sf.read(IR, always_2d=True); h = h[:, :2] if h.shape[1] > 1 else np.repeat(h, 2, 1)
    w = np.stack([fftconvolve(y, h[:, c])[:len(y)] for c in range(2)])
    w = w * np.sqrt(np.mean(y**2) / (np.mean(w**2) + 1e-20)) * 10 ** (YANKI_DB / 20)   # yankı kuru sesin altında
    st = st + w
o = OUT + ".tmp.wav"; sf.write(o, st.T.astype(np.float32), fs, subtype="FLOAT"); os.replace(o, OUT); print("yazıldı", OUT)
