"""Hoparlörden mikrofona sızan altyapıyı kayıttan siler.

Kayıt sırasında altyapı kulaklık yerine hoparlörden çaldıysa mikrofon onu da alır. Altyapının kendisi elimizde olduğu
için sızıntı tahmin edilebilir (akustik yankı giderme): hoparlörden mikrofona giden yolun (hoparlör, kasa, oda) etkisi
kaydın kendisinden ölçülür, altyapı bu yoldan geçirilip kayıttan çıkarılır. Kalan küçük sızıntı (hoparlörün bozması,
odada kıpırdanma) zaman-frekans maskesiyle bastırılır; sesin baskın olduğu yerde maske açık kalır.

Kullanım:
  python3 sizinti.py <kayit> <altyapi.wav> <cikti.wav> [--zamanlama zamanlama_orijinal.json] [--parca 0]
                     [--taban 18] [--asiri 2] [--ir 0.4] [--ayir <demucs kurulu python>] [--yanki_kaydet yol.wav]
Kayıt ile altyapı aynı yerden başlamalı (REAPER'da ikisi de proje başından); ±5 sn'ye kadar kayma kendiliğinden bulunur.
--zamanlama verilirse satır dışı yerler "ses yok" bölgesi sayılır: yol orada ölçülür, orada sızıntı tamamen bastırılır.
--ayir     doğrusal adımdan sonra Demucs (htdemucs, MIT) ile ses ayrılır; kalan sızıntı müzik gibi olduğu için onu
           atar. Benzetimde (temiz kayıt + yapay hoparlör sızıntısı) ses/bozulma oranı: ham 0,4 dB, yalnız yol 13,5 dB,
           yalnız Demucs 12,8 dB, yol + Demucs 21,4 dB.
--parca N  yolu N saniyelik parçalarda yeniden ölçer (kayıt sırasında laptop ya da baş yer değiştirdiyse); 0 = tek yol.
Çıktı kaydın örnekleme hızında, aynı anda başlar; kayit_sec.py / vokal_isle.py ile olağan kayıt gibi işlenir.
Rapor: boşluklarda (söylenmeyen yerlerde) sızıntı ne kadar indi; çıktının altyapıyla ilintisi önce/sonra.
Not: sızıntının tamamen gitmesi beklenmez; karışımda aynı altyapı önde çaldığı için kalan iz örtülür. Asıl çözüm kulaklık.
"""
import argparse, json, subprocess
import numpy as np, soundfile as sf
from scipy.signal import resample_poly, fftconvolve, correlate

ap = argparse.ArgumentParser()
ap.add_argument("kayit"); ap.add_argument("altyapi"); ap.add_argument("cikti")
ap.add_argument("--zamanlama", default=None, help="zamanlama_orijinal.json: satır dışı yerler ölçüm bölgesi olur")
ap.add_argument("--kayma_ara", type=float, default=5.0, help="kayıt-altyapı kaymasını ± bu kadar saniyede ara")
ap.add_argument("--ir", type=float, default=0.4, help="hoparlör-mikrofon yolunun en uzun yankısı (sn)")
ap.add_argument("--parca", type=float, default=0.0, help="yolu bu kadar saniyelik parçalarda yeniden ölç (0 = tek yol)")
ap.add_argument("--taban", type=float, default=18.0, help="kalan sızıntı maskesi en çok bu kadar dB kısar")
ap.add_argument("--asiri", type=float, default=2.0, help="kalan sızıntı tahmini çarpanı (büyük = daha sert maske)")
ap.add_argument("--yanki_kaydet", default=None, help="tahmin edilen sızıntıyı da yaz (deneme için)")
ap.add_argument("--ayir", default=None, help="Demucs kurulu python yolu: doğrusal adımdan sonra sesi müzikten ayırır (önerilir)")
ap.add_argument("--bas", type=float, default=0.15, help="satır başından önce ses olabilir payı (sn)")
ap.add_argument("--son", type=float, default=0.45, help="satır sonundan sonra ses olabilir payı (sn)")
A = ap.parse_args()


def bilgi(yol):
    p = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries",
                        "stream=sample_rate,channels", "-of", "csv=p=0", yol], capture_output=True, text=True, check=True)
    fs, ch = p.stdout.strip().split("\n")[0].split(",")[:2]
    return int(fs), int(ch)


def oku(yol, fs, ch):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", yol, "-f", "f32le", "-ac", str(ch), "-ar", str(fs), "-"],
                       capture_output=True, check=True)
    return np.frombuffer(p.stdout, dtype=np.float32).reshape(-1, ch).astype(np.float64)


def db(x):
    return 10 * np.log10(max(float(x), 1e-20))


fs, ch = bilgi(A.kayit)
y = oku(A.kayit, fs, ch).mean(axis=1)
r = oku(A.altyapi, fs, 2).T                          # iki kanal: laptopun iki hoparlörü ayrı yollar
n = len(y)
if r.shape[1] < n:
    r = np.pad(r, ((0, 0), (0, n - r.shape[1])))
r = r[:, :n]

# --- 1. kaba kayma: 4 kHz'de çapraz ilinti
y4 =resample_poly(y, 4000, fs); r4 = resample_poly(r.mean(axis=0), 4000, fs)
c = correlate(y4, r4, mode="full", method="fft")
lags = np.arange(-len(r4) + 1, len(y4))
pen = np.abs(lags) <= A.kayma_ara * 4000
k = np.argmax(np.abs(c) * pen)
kayma = lags[k] / 4000.0                             # kayıt, altyapıdan bu kadar geç
pay = 0.02                                           # süzgece nedensel yer bırak
s = int(round((kayma - pay) * fs))
rs = np.zeros_like(r)
if s >= 0:
    rs[:, s:] = r[:, :n - s]
else:
    rs[:, :n + s] = r[:, -s:]

# --- ses yok bölgesi (satır dışı)
def bos_maske(t):
    if not A.zamanlama:
        return np.ones(len(t), bool)
    z = json.load(open(A.zamanlama))
    m = np.ones(len(t), bool)
    for st in z["satirlar"]:
        ns = [q for h in st["syl"] for q in h["n"]]
        b = min(q[1] for q in ns) + kayma - A.bas; e = max(q[2] for q in ns) + kayma + A.son
        m &= ~((t >= b) & (t <= e))
    # kayıt başlamadan ve bittikten sonraki sessiz uçlar ölçüme girmesin
    return m


def stft(x, N, H, w):
    pad = np.pad(x, (N, N + H))
    M = (len(pad) - N) // H
    idx = np.arange(N)[None, :] + H * np.arange(M)[:, None]
    return np.fft.rfft(pad[idx] * w, axis=1)


def istft(X, N, H, w, n):
    fr = np.fft.irfft(X, n=N, axis=1) * w
    M = X.shape[0]
    out = np.zeros(N + H * M); ws = np.zeros_like(out)
    for m in range(M):
        out[m * H:m * H + N] += fr[m]; ws[m * H:m * H + N] += w * w
    out = out / np.maximum(ws, 1e-8)
    return out[N:N + n]


# --- 2. yol ölçümü: uzun pencereli STFT, frekans başına iki hoparlörlü ağırlıklı en küçük kareler
N1 = int(2 ** round(np.log2(0.34 * fs))); H1 = N1 // 4
w1 = np.hanning(N1 + 1)[:N1]
Y = stft(y, N1, H1, w1)
R = np.stack([stft(rs[0], N1, H1, w1), stft(rs[1], N1, H1, w1)], axis=2)     # (M, K, 2)
M1 = Y.shape[0]
t1 = (np.arange(M1) * H1 + N1 / 2 - N1) / fs
bos1 = bos_maske(t1)
canli = (np.abs(R) ** 2).sum(axis=(1, 2)) > 1e-9 * (np.abs(R) ** 2).sum(axis=(1, 2)).max()
canli &= (np.abs(Y) ** 2).sum(axis=1) > 1e-9 * (np.abs(Y) ** 2).sum(axis=1).max()   # kaydın boş (sıfır) uçları ölçüme girmesin


def coz(W, Rr, Yy, onsel=None, lam_kat=1e-3):
    """W: (M,K) ağırlık. h (K,2) döner. onsel verilirse ona doğru yumuşak çekim (parça ölçümü)."""
    Aa = np.einsum("mk,mki,mkj->kij", W, Rr.conj(), Rr)
    bb = np.einsum("mk,mki,mk->ki", W, Rr.conj(), Yy)
    iz = np.real(np.trace(Aa, axis1=1, axis2=2)) / 2
    lam = lam_kat * iz + 1e-12
    Aa = Aa + lam[:, None, None] * np.eye(2)[None]
    if onsel is not None:
        bb = bb + lam[:, None] * onsel
    return np.linalg.solve(Aa, bb[..., None])[..., 0]


def yol_olc(sec):
    """sec: (M,) bool; bu çerçevelerle h (K,2) ölç; önce boş bölge, sonra sağlam ağırlıklı tüm çerçeveler."""
    W0 = (sec & bos1 & canli).astype(float)
    if W0.sum() < 20:
        W0 = (sec & canli).astype(float)
    h = coz(np.repeat(W0[:, None], Y.shape[1], 1), R, Y)
    for _ in range(2):
        E = Y - np.einsum("mki,ki->mk", R, h)
        g = W0 > 0
        sig = np.median(np.abs(E[g]) ** 2, axis=0) + 1e-20
        W = 1.0 / (1.0 + np.abs(E) ** 2 / (4 * sig[None]))
        W *= (sec & canli)[:, None]
        h = coz(W, R, Y)
    return h


def ir_yap(h):
    L = int(A.ir * fs)
    ir = np.fft.irfft(h, n=N1, axis=0)[:L]                     # (L, 2)
    kuy = int(0.2 * L)
    ir[-kuy:] *= np.hanning(2 * kuy)[kuy:][:, None]
    return ir


def yanki(ir, a=0, b=None):
    return sum(fftconvolve(rs[i, a:b], ir[:, i])[:(b or n) - a] for i in range(2))


hg = yol_olc(np.ones(M1, bool))
if A.parca <= 0:
    yh = yanki(ir_yap(hg))
else:
    P = int(A.parca * fs); adim = P // 2
    yh = np.zeros(n); top = np.zeros(n)
    for a in range(0, max(n - adim, 1), adim):
        b = min(a + P, n)
        sec = (t1 >= a / fs - 0.5) & (t1 <= b / fs + 0.5)
        az = (sec & bos1 & canli).sum()
        hl = yol_olc(sec) if az >= 8 else hg
        if az < 20:                                     # az boşluk: ölçüm gürültülü, ortak yola yaklaştır
            hl = 0.5 * hl + 0.5 * hg
        ir = ir_yap(hl)
        # parçanın yankısı: önceki örnekler de yansıdığı için IR boyu kadar geriden başla
        a0 = max(0, a - ir.shape[0])
        e = yanki(ir, a0, b)[a - a0:]
        pen = np.hanning(b - a + 2)[1:-1]
        yh[a:b] += e * pen; top[a:b] += pen
    yh /= np.maximum(top, 1e-6)
# kayıt başlamadan önceki / bittikten sonraki dijital sessizliğe sızıntı tahmini eklenmesin
from scipy.ndimage import maximum_filter1d
var = maximum_filter1d((np.abs(y) > 1e-7).astype(np.uint8), int(0.05 * fs)) > 0
yh = yh * var
e_lin = y - yh

# --- 2b. (isteğe bağlı) ses ayırıcı: doğrusal yoldan kalan sızıntı müzik gibi duyulur (hoparlörün kendi işlemesi,
# bozulması); Demucs onu "ses değil" diye ayırır. Altyapının kendisinde ses yok (ayırıcı onda -57 dB buluyor).
ara = e_lin
if A.ayir:
    import os, tempfile
    with tempfile.TemporaryDirectory() as td:
        g_yol = os.path.join(td, "lin.wav")
        sf.write(g_yol, e_lin.astype(np.float32), fs, subtype="FLOAT")
        # --float32 --clip-mode none: Demucs tepe 1'i aşınca bütün dosyayı kısmasın (her çalıştırmada başka kazanç çıkıyordu)
        subprocess.run([A.ayir, "-m", "demucs", "--two-stems", "vocals", "-n", "htdemucs", "-d", "cpu", "--float32",
                        "--clip-mode", "none", "-o", td, g_yol], check=True, capture_output=True)
        # iki kanalı numpy'da ortala: ffmpeg'in -ac 1 karışımı aynı iki kanalı +3 dB toplar
        v = oku(os.path.join(td, "htdemucs", "lin", "vocals.wav"), fs, 2).mean(axis=1)
    ara = np.zeros(n); ara[:min(n, len(v))] = v[:n]

# --- 3. kalan sızıntı maskesi (kısa STFT, karar yönlendirmeli Wiener)
N2 = int(2 ** round(np.log2(0.0213 * fs))); H2 = N2 // 4
w2 = np.sqrt(np.hanning(N2 + 1)[:N2])
E = stft(ara, N2, H2, w2); Pp = stft(yh, N2, H2, w2)
t2 = (np.arange(E.shape[0]) * H2 + N2 / 2 - N2) / fs
bos2 = bos_maske(t2)
PE, PP = np.abs(E) ** 2, np.abs(Pp) ** 2
g = bos2 & (PP.sum(1) > 1e-6 * PP.sum(1).max())
gam = np.clip(np.median(PE[g] / (PP[g] + 1e-20), axis=0), 1e-4, 1.0) if g.sum() > 20 else np.full(PE.shape[1], 0.1)
# odadaki kuyruk: sızıntı gücü hemen sönmez
dus = np.exp(-H2 / fs / 0.12)
Q = np.empty_like(PP); q = np.zeros(PP.shape[1])
for m in range(PP.shape[0]):
    q = np.maximum(PP[m], dus * q); Q[m] = q
Q = A.asiri * gam[None] * Q + 1e-14
Gmin = 10 ** (-A.taban / 20)
G = np.empty_like(PE); onceki = np.zeros(PE.shape[1])
a_dd = 0.92
for m in range(PE.shape[0]):
    post = PE[m] / Q[m]
    xi = a_dd * onceki / Q[m] + (1 - a_dd) * np.maximum(post - 1, 0)
    gm = np.maximum(xi / (1 + xi), Gmin)
    G[m] = gm; onceki = (gm ** 2) * PE[m]
cik = istft(G * E, N2, H2, w2, n)

# --- 4. rapor
t = np.arange(n) / fs
bm = bos_maske(t)
def seviye(x, m):
    return db(np.mean(x[m] ** 2)) if m.sum() else float("nan")
def ilinti(x):
    x4 = resample_poly(x, 4000, fs); rr = resample_poly(rs.mean(axis=0), 4000, fs)
    cc = correlate(x4, rr, mode="full", method="fft"); ll = np.arange(-len(rr) + 1, len(x4))
    p = np.abs(ll) <= int(0.1 * 4000)
    return float(np.max(np.abs(cc[p])) / np.sqrt(np.sum(x4 ** 2) * np.sum(rr ** 2) + 1e-20))
ses = ~bm
print(f"kayma {kayma*1000:.0f} ms, yol {'tek' if A.parca <= 0 else f'{A.parca:g} sn parçalı'}")
ayr = f", ayırıcıyla {{}}" if A.ayir else "{}"
print(f"boşluk (söylenmeyen yer, {bm.sum()/fs:.1f} sn): önce {seviye(y, bm):.1f} dB, "
      f"yol çıkınca {seviye(e_lin, bm):.1f} dB" + ayr.format(f"{seviye(ara, bm):.1f} dB" if A.ayir else "")
      + f", maskeyle {seviye(cik, bm):.1f} dB")
print(f"satırlar: önce {seviye(y, ses):.1f} dB, yol çıkınca {seviye(e_lin, ses):.1f} dB" +
      ayr.format(f"{seviye(ara, ses):.1f} dB" if A.ayir else "") + f", maskeyle {seviye(cik, ses):.1f} dB")
print(f"altyapıyla ilinti: önce {ilinti(y):.3f}, sonra {ilinti(cik):.3f}")
tepe = np.max(np.abs(cik))
if tepe > 0.999:                                     # 24 bit yazarken kırpılmasın
    cik *= 0.999 / tepe
    print(f"çıktı {20*np.log10(0.999/tepe):.1f} dB kısıldı (tepe 1'i aşıyordu)")
sf.write(A.cikti, cik.astype(np.float32), fs, subtype="PCM_24")
if A.yanki_kaydet:
    sf.write(A.yanki_kaydet, yh.astype(np.float32), fs, subtype="PCM_24")
