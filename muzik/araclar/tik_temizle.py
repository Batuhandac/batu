"""Ağız tıkırtısı ve dijital tık temizleyici (stüdyodaki "mouth de-click" gibi).

Ham kayıtta, telefonla ya da dizüstüyle yakından alınan seste dudak/dil tıkırtıları ve tarayıcı kaydının kısa
kopmaları olur. Kendi başlarına kısıktırlar. Ama vokal zinciri (sıkıştırma, satır eşitleme, tiz rafı) sessiz yerleri
yükseltince "cızırtı" olarak duyulurlar.

Yöntem: 1 kHz üstünde doğrusal öngörü (LPC) artığı. Tık, artıkta çevresinin çok üstüne çıkan kısa bir tepedir.
Bulunan her tık için birkaç milisaniyelik bölge, iki yanındaki sesten AR (özbağlanımlı) ara değerle yeniden kurulur
(Janssen yöntemi). Sesli yerlerdeki uzun ünlülere ve ünsüzlere dokunmaz: ünsüzün (t, k, ç) artığı uzun ve geniştir,
tık birkaç örnektir.

kullanım: python3 tik_temizle.py <giriş> <çıkış.wav> [--esik 7] [--en_uzun_ms 3] [--rapor]
Giriş ffmpeg'in okuduğu her biçim olabilir (m4a, wav). Çıkış mono 44,1 kHz, 24 bit.
"""
import argparse, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt, lfilter
from scipy.linalg import solve_toeplitz, lstsq

ap = argparse.ArgumentParser()
ap.add_argument("giris"); ap.add_argument("cikis")
ap.add_argument("--esik", type=float, default=12.0, help="artık tepe / yerel ortanca mutlak sapma oranı")
ap.add_argument("--en_uzun_ms", type=float, default=3.0, help="bundan uzun olaylar tık sayılmaz (ünsüz olabilir)")
ap.add_argument("--komsu", type=float, default=2.5, help="tık tepesi, ±10 ms'deki en büyük komşu tepenin en az bu katı")
ap.add_argument("--rapor", action="store_true")
A = ap.parse_args()
FS = 44100
raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", A.giris, "-ac", "1", "-ar", str(FS), "-f", "f32le", "-"],
                     capture_output=True, check=True).stdout
x = np.frombuffer(raw, dtype=np.float32).astype(np.float64).copy()

P = 24                                    # LPC derecesi
CER, ADIM = 2048, 1024
hp = sosfiltfilt(butter(4, 1000, "hp", fs=FS, output="sos"), x)
art = np.zeros_like(x)
pen = np.hanning(CER)
for s in range(0, len(x) - CER, ADIM):    # çerçeve başına LPC artığı (üst üste ekleme)
    f = hp[s:s + CER] * pen
    r = np.array([f[:CER - k] @ f[k:] for k in range(P + 1)])
    if r[0] < 1e-12: continue
    r[0] *= 1.0001
    try: a = solve_toeplitz(r[:P], r[1:P + 1])
    except Exception: continue
    e = lfilter(np.concatenate([[1.0], -a]), [1.0], hp[s:s + CER])
    art[s:s + CER] += e * pen              # Hann, %50 örtüşme: toplam 1
ab = np.abs(art)
# yerel düzey: 20 ms'lik kayan ortanca mutlak değer (hızlı yaklaşık: blok ortancası, aradeğer)
B = int(0.02 * FS); nb = len(ab) // B
med = np.median(ab[:nb * B].reshape(nb, B), axis=1) + 1e-9
med = np.interp(np.arange(len(ab)), np.arange(nb) * B + B / 2, med)
oran = ab / med
aday = np.where(oran > A.esik)[0]
# olayları grupla (0,5 ms içinde birleşenler tek olay)
olay = []
for i in aday:
    if olay and i - olay[-1][1] <= int(0.0005 * FS): olay[-1][1] = i
    else: olay.append([i, i])
uzun = int(A.en_uzun_ms / 1000 * FS)
olay = [(a, b) for a, b in olay if b - a <= uzun]
# perdeli seste her gırtlak vuruşu artıkta da tepe yapar: tık, ±10 ms'deki komşu tepelerin hepsinden belirgin büyük olmalı
w10, w15 = int(0.010 * FS), int(0.0015 * FS)
def ayrik(a, b):
    pk = ab[a:b + 1].max()
    kom = np.concatenate([ab[max(0, a - w10):max(0, a - w15)], ab[b + w15:b + w10]])
    return kom.size == 0 or pk > A.komsu * kom.max()
olay = [(a, b) for a, b in olay if ayrik(a, b)]

def onar(y, a, b, p=32):
    """y[a:b] eksik; iki yandan 3p örnekle AR katsayısı tahmin edip en küçük öngörü hatasıyla doldurur."""
    L = 3 * p
    s0, s1 = max(0, a - L), min(len(y), b + L)
    seg = y[s0:s1].copy(); m0, m1 = a - s0, b - s0
    ctx = np.concatenate([seg[:m0], seg[m1:]])
    if len(ctx) < 2 * p + 2: return
    r = np.array([ctx[:len(ctx) - k] @ ctx[k:] for k in range(p + 1)])
    if r[0] < 1e-14: return
    r[0] *= 1.001
    try: c = solve_toeplitz(r[:p], r[1:p + 1])
    except Exception: return
    h = np.concatenate([[1.0], -c])
    n = len(seg); rows = n - p
    Am = np.zeros((rows, n))
    for k in range(p + 1): Am[np.arange(rows), np.arange(rows) + p - k] = h[k]
    eks = np.arange(m0, m1); bil = np.setdiff1d(np.arange(n), eks)
    sol = lstsq(Am[:, eks], -Am[:, bil] @ seg[bil], lapack_driver="gelsy")[0]
    seg[eks] = sol
    y[s0:s1] = seg

pay = int(0.0006 * FS)                     # tıkın iki yanından 0,6 ms daha
for a, b in olay:
    onar(x, max(0, a - pay), min(len(x), b + pay + 1))
sf.write(A.cikis, (x / max(1.0, np.abs(x).max() / 0.98)).astype(np.float32), FS, subtype="PCM_24")
dk = len(x) / FS / 60
print(f"{A.cikis}: {len(olay)} tık onarıldı ({len(olay) / dk:.0f}/dk)")
if A.rapor:
    print(" ".join(f"{a / FS:.3f}" for a, _ in olay[:40]))
