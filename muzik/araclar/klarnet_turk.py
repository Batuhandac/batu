# Türk klarnet tavrı: bir cümle tek nefeste, sürekli bir perde eğrisiyle çalınır. Süsler (çarpma, mordan, hızlı geçit), alttan kayış,
# geniş vibrato, titreme (tril), sonda düşüş, koma inceliği. Ton: Iowa MIS Si♭ klarnet (ff/mf) örnekleri; kamışlı, parlak renk için
# hafif doyum, 2-4 kHz öne çıkış ve nefes sesi. Ezgi ve süsler olay listesinde (kimsenin cümlesi değil).
# Kullanım: klarnet_turk.py <nota klasörü[:ikinci klasör]> <çıkış.wav> <uzunluk_sn> <olaylar.json> [ir.wav]
# olay: [başla_sn, süre_sn, midi, şiddet 0-1, {seçenekler}]
#   kay: ms, önceki notadan kayış süresi | alt: yarım ses, alttan kayış (süresi kay, yoksa 100 ms) | vib: sent | vhz: Hz
#   tr: [aralık yarım ses, Hz] titreme | dus: sent, sonda düşüş | c: sent, koma inceliği | din: "ff"|"mf" | dil: 1 dille ayrı | aks: vurgu
#   hck: 0-1, notanın o yerinde hıçkırık (perde ve ses bir an kırılır)
import sys, os, json, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
from pedalboard import Pedalboard, PeakFilter, HighShelfFilter, HighpassFilter
DIRS, OUT, LEN = sys.argv[1].split(":"), sys.argv[2], float(sys.argv[3]); fs = 44100
EV = sorted(json.load(open(sys.argv[4])), key=lambda e: e[0]); IR = sys.argv[5] if len(sys.argv) > 5 else None
HP = float(os.environ.get("KT_HP", "110")); YANKI_DB = float(os.environ.get("KT_YANKI_DB", "-10")); DOYUM = float(os.environ.get("KT_DOYUM", "0.25"))
NEFES_DB = float(os.environ.get("KT_NEFES_DB", "-30")); rng = np.random.default_rng(5)
AD = ["c", "c#", "d", "d#", "e", "f", "f#", "g", "g#", "a", "a#", "b"]
OZ = {}
for d_ in DIRS:
    for k, v in json.load(open(os.path.join(d_, "ozet.json"))).items(): OZ[os.path.join(d_, k)] = v
_cache = {}
def ornek(m, din):
    for dm in (0, 1, -1, 2, -2):
        for d_ in DIRS:
            p = os.path.join(d_, f"IowaCl_{AD[(m+dm) % 12]}{(m+dm)//12 - 1}_{din}.wav")
            if p in OZ:
                if p not in _cache:
                    x, _ = sf.read(p); x = x if x.ndim == 1 else x.mean(1)
                    env = np.convolve(np.abs(x), np.ones(441)/441, "same"); o = int(np.argmax(env > 0.1*env.max()))
                    _cache[p] = (x, o, (m + dm) + OZ[p]["sapma_c"]/100.0)
                return _cache[p]
    raise SystemExit(f"örnek yok: {m} {din}")
N = int(LEN*fs); y = np.zeros(N); AMP = np.zeros(N)
def ss(x): x = np.clip(x, 0, 1); return x*x*(3 - 2*x)
# cümleler: aralarında 30 ms'den kısa boşluk olan notalar bağlı
cum, cur = [], []
for e in EV:
    if cur and e[0] - (cur[-1][0] + cur[-1][1]) > 0.03: cum.append(cur); cur = []
    cur.append(e)
if cur: cum.append(cur)
for ph in cum:
    t_bas = ph[0][0]; t_son = ph[-1][0] + ph[-1][1]; rel = 0.09
    i0, i1 = int(t_bas*fs), min(N, int((t_son + rel)*fs)); n = i1 - i0; t = np.arange(n)/fs
    P = np.zeros(n); A = np.zeros(n)
    sinir = [e[0] - t_bas for e in ph[1:]] + [t_son - t_bas + rel]
    for k, e in enumerate(ph):
        s, d, m, v = e[0] - t_bas, e[1], e[2], e[3]; o = e[4] if len(e) > 4 else {}
        a, b = int(s*fs), int(sinir[k]*fs); tt = t[a:b] - s; hedef = m + o.get("c", 0)/100.0
        p = np.full(b - a, hedef)
        if "alt" in o:
            g = o.get("kay", 100)/1000.0; p -= o["alt"] * (1 - np.clip(tt/g, 0, 1))**2
        elif k > 0:
            onc = ph[k-1][2] + (ph[k-1][4].get("c", 0) if len(ph[k-1]) > 4 else 0)/100.0
            g = o.get("kay", 12 if d < 0.12 else 28)/1000.0; p = onc + (hedef - onc)*ss(tt/g)
        uz = sinir[k] - s
        if uz > 0.25:
            vh = o.get("vhz", 6.0) * (1 + 0.04*np.sin(2*np.pi*0.7*tt + k))
            gv = np.clip((tt - 0.12)/0.18, 0, 1) * (1 - np.clip((tt - (uz - 0.05))/0.05, 0, 1))
            p += o.get("vib", 26)/100.0 * gv * np.sin(2*np.pi*np.cumsum(vh)/fs + 0.9*k)
        if "tr" in o:
            iv, hz = o["tr"]; kare = 0.5 + 0.5*np.tanh(6*np.sin(2*np.pi*hz*tt)); gt = ((tt > 0.1) & (tt < uz - 0.08)).astype(float)
            gt = np.convolve(gt, np.ones(441)/441, "same"); p += iv * kare * gt
        if o.get("dus"): p -= o["dus"]/100.0 * np.clip((tt - (d - 0.15))/0.15, 0, 1)**2
        P[a:b] = p
        L = 0.35 + 0.65*v; A[a:b] = L
        if d > 0.5: A[a:b] *= 10**((1.5*np.sin(np.pi*np.clip(tt/d, 0, 1)))/20)       # uzun notada kabarma
        if o.get("aks"): A[a:b] *= 1 + 0.4*np.exp(-tt/0.12)
        if o.get("dil") and k > 0: A[a:b] *= 1 - 0.5*np.exp(-tt/0.02)
        if o.get("hck"):                                                                  # hıçkırık: notanın ortasında perde ve ses bir an kırılır
            z = np.exp(-((tt - o["hck"]*d)/0.03)**2); P[a:b] -= 0.7*z; A[a:b] *= 1 - 0.65*z
    P += np.convolve(rng.normal(0, 1, n), np.ones(2205)/2205, "same") * 0.9                  # insan elinin küçük perde kayması (~±5 sent)
    sm = int(0.02*fs); A = np.convolve(A, np.ones(sm)/sm, "same")                            # notalar arası yumuşak geçiş
    at = int(0.018*fs); A[:at] *= np.linspace(0, 1, at)**1.5
    rl = int(rel*fs); A[-rl:] *= np.linspace(1, 0, rl)**1.6
    # kaynak bölgeleri: uzun notada ya da örneğin perdesinden 2,5 yarım sesten fazla uzaklaşınca yeni örnek
    bol, ref = [], None
    for k, e in enumerate(ph):
        uzun = (sinir[k] - (e[0] - t_bas)) >= 0.1
        if ref is None or uzun and abs(e[2] - ref) > 0.5 or abs(e[2] - ref) > 2.5:
            bol.append([k, e[2], (e[4].get("din") if len(e) > 4 else None) or "ff"]); ref = e[2]
    src = np.zeros(n); onceki = None
    A_ = [int((ph[k][0] - t_bas)*fs) for k, _, _ in bol] + [n]
    X = [0] + [int(min(0.03, 0.35*(A_[j+1] - A_[j])/fs, 0.35*(A_[j] - A_[j-1])/fs)*fs) for j in range(1, len(bol))] + [0]
    for j, (k, m, din) in enumerate(bol):
        a, b = A_[j] - X[j], min(n, A_[j+1] + X[j+1])
        x, on, gm = ornek(int(m), din); r = 2**((P[a:b] - gm)/12); cs = np.concatenate([[0], np.cumsum(r[:-1])])
        p0 = on if j == 0 else on + int(0.15*fs)
        oku = lambda q: np.interp(np.minimum(q + cs, len(x) - 2), np.arange(len(x)), x)
        if j > 0 and X[j] > 8:                     # geçişte dalga hizası: yeni örneğin okuma yeri, çıkan sesle en uyumlu olacak kadar kaydırılır
            per = int(fs / (440 * 2**((m - 69)/12))) + 1; ov = 2*X[j]; ref_ = onceki[1][a - onceki[0]:a - onceki[0] + ov]
            en_iyi, sk = 0, -2
            for lag in range(0, per, 3):
                c_ = oku(p0 + lag)[:ov]; k_ = np.dot(c_, ref_) / (np.linalg.norm(c_)*np.linalg.norm(ref_) + 1e-12)
                if k_ > sk: sk, en_iyi = k_, lag
            p0 += en_iyi
        ham = oku(p0); w = np.ones(b - a)
        if X[j]: w[:2*X[j]] = np.sin(np.linspace(0, np.pi/2, 2*X[j]))**2
        if X[j+1]: w[-2*X[j+1]:] *= np.cos(np.linspace(0, np.pi/2, 2*X[j+1]))**2
        src[a:b] += ham * w; onceki = (a, ham)
    src /= (np.sqrt(np.mean(src[np.abs(src) > 1e-4]**2)) + 1e-9)
    y[i0:i1] += (src * A)[:i1 - i0]; AMP[i0:i1] = np.maximum(AMP[i0:i1], A[:i1 - i0])
y *= 0.1
# kamışlı ton: hafif doyum, gövde 350 Hz'de biraz geri, 2,3 ve 4,2 kHz öne, en tiz yumuşak
pk = np.max(np.abs(y)) + 1e-9; ys = np.tanh(2.5*y/pk)/np.tanh(2.5)*pk; y = (1 - DOYUM)*y + DOYUM*ys
y = Pedalboard([HighpassFilter(HP), PeakFilter(350, -2.0, 0.9), PeakFilter(2300, 3.5, 1.0), PeakFilter(4200, 1.5, 1.2),
                HighShelfFilter(9000, -2.0, 0.7)])(y[None, :].astype(np.float32), fs)[0].astype(np.float64)
nz = sosfilt(butter(2, [1500, 7000], "bp", fs=fs, output="sos"), rng.normal(0, 1, N))
ea = np.convolve(AMP, np.ones(882)/882, "same"); nz = nz * ea
yr = np.sqrt(np.mean(y[np.abs(y) > 1e-4]**2)); nr = np.sqrt(np.mean(nz[ea > 0.05]**2)) + 1e-12
y = y + nz * (yr/nr) * 10**(NEFES_DB/20)
st = np.stack([y*0.92, y])
if IR:
    h, _ = sf.read(IR, always_2d=True); h = h[:, :2] if h.shape[1] > 1 else np.repeat(h, 2, 1)
    w = np.stack([fftconvolve(y, h[:, c])[:N] for c in range(2)]); w *= np.sqrt(np.mean(y**2)/(np.mean(w**2) + 1e-20)) * 10**(YANKI_DB/20)
    st = st + w
o = OUT + ".tmp.wav"; sf.write(o, st.T.astype(np.float32), fs, subtype="FLOAT"); os.replace(o, OUT); print("yazıldı", OUT, len(cum), "cümle")
