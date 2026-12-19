"""Sentez ses kütüphanesi: hype düzeninin bütün "bizim" sesleri (örnek kayıt kullanılmaz, lisans derdi yok).

Neden: 18 Aralık dinlemesinde kullanıcı "bizde tek gitar var, daha çok uğraşılmış, prodüksiyonlu bir iş lazım" dedi.
BLOK3 / Çakal / Poizi referanslarının ölçümü (hype/parmak_izi, AST etiketleri): hi-hat vuruş başına ~2,1 (sekizlik + on altılık,
Çakal'da triole ve rulo), 808 kayması 10 saniyede ~0,5, eşlikte gitarın yanında yaylı, pizzicato, kanun/saz benzeri telli,
org/synth tuşlu ve akordeon. Bu modül davul katmanlarını, kaymalı 808'i, telli, pad ve zil seslerini, efektleri ve
şarkının imzası olan telefon seslerini (titreşim, ekrana dokunma, yazma, genel bir bildirim sesi, çalma sesi) üretir.
Telefon sesleri hiçbir markanın sesini taklit etmez: basit sinüs ve gürültüden yapılır; çalma sesi telekom standardı 425 Hz.

Kullanım: import sesler as SS; SS.kick(FS, rng) -> np.ndarray (mono, float)
"""
import numpy as np
from scipy.signal import butter, sosfilt, resample_poly


def _f(x, kind, fc, fs, o=2):
    return sosfilt(butter(o, fc, kind, fs=fs, output="sos"), x)


def _t(fs, sure): return np.arange(int(sure * fs)) / fs


def hz(m): return 440.0 * 2 ** ((m - 69) / 12)


# ---------------- Davul ----------------
def kick(fs, rng):
    """Kısa ve tok: alt (perde 170 → 53 Hz, hızla iner), iki aşamalı sönüm (hızlı vuruş + kısa kuyruk), gövde (95-190 Hz) ve tık.
    18 Aralık (3) ölçümü (BLOK3 / Çakal / Poizi, davul kanalı): alt bölge 23 ms'de 10 dB, 82 ms'de 20 dB düşüyor ve vuruşun
    60-120 Hz payı 0,17. Eski kick 0,42 sn sürüyordu (100-145 ms / 240-275 ms; 60-120 Hz payı 0): uzun alt ses 808'in işi."""
    t = _t(fs, 0.26)
    f = 53 + 116 * np.exp(-t / 0.009)
    zarf = 0.68 * np.exp(-t / 0.012) + 0.32 * np.exp(-t / 0.035)      # kuyruk 42 → 35 ms: nakaratta 20 dB düşüş 104–113 ms ölçüldü (hitlerde 82; üst çeyrek 98)
    sub = np.sin(2 * np.pi * np.cumsum(f) / fs) * zarf
    govde = (np.sin(2 * np.pi * np.cumsum(95 + 95 * np.exp(-t / 0.012)) / fs)) * np.exp(-t / 0.02) * 0.3
    c = int(0.005 * fs); tik = np.zeros_like(t)
    tik[:c] = _f(rng.normal(0, 1, c), "bp", [1800, 7000], fs) * np.linspace(1, 0, c) ** 2 * 0.8
    y = np.tanh(2.6 * (sub + govde + tik)) / np.tanh(2.6)
    k = int(0.03 * fs); y[-k:] *= np.linspace(1, 0, k)
    return y


def snare(fs, rng):
    """Sıkı trap trampeti: gövde (200 Hz, perde hafif düşer, 30 ms) + tel gürültüsü iki aşamalı (çıtırtı 3 ms, kuyruk 22 ms).
    Hitlerde 1-5 kHz bandı 7 ms'de 10 dB, 34 ms'de 20 dB düşüyor; bütün bantta 20 dB 78 ms (eski trampet: 150-190 / 280 ms)."""
    t = _t(fs, 0.2)
    g = (np.sin(2 * np.pi * np.cumsum(200 + 70 * np.exp(-t / 0.008)) / fs) + 0.4 * np.sin(2 * np.pi * 345 * t)) * np.exp(-t / 0.032)
    nz = _f(rng.normal(0, 1, len(t)), "bp", [900, 8000], fs) * (0.9 * np.exp(-t / 0.003) + 0.10 * np.exp(-t / 0.022))
    y = np.tanh(1.8 * (0.4 * g + 1.0 * nz))
    k = int(0.02 * fs); y[-k:] *= np.linspace(1, 0, k)
    return y


def clap(fs, rng):
    """Üç kısa patlama (9 ms arayla, ilki baskın: hitlerde ilk 7 ms'de 10 dB düşüyor) ve kısa kuyruk; 700 Hz-5 kHz."""
    t = _t(fs, 0.18); env = np.zeros_like(t)
    for k, d in enumerate((0.0, 0.009, 0.018)):
        i = int(d * fs); n = int(0.008 * fs)
        env[i:i + n] = np.maximum(env[i:i + n], np.exp(-np.arange(n) / (0.002 * fs)) * (1.0, 0.4, 0.25)[k])
    i = int(0.024 * fs); env[i:] = np.maximum(env[i:], 0.14 * np.exp(-(t[i:] - t[i]) / 0.018))
    return _f(rng.normal(0, 1, len(t)), "bp", [700, 5000], fs) * env


def hat(fs, rng, acik=False, ton=1.0):
    """Altı kare dalga (metalik oranlar) + gürültü, 6,5-14 kHz. ton: perdeyi çarpar (rulolarda hafif yükseltmek için).
    Kapalı hi-hat hitlerde 44 ms'de 10 dB düşüyor (eskisi 16 ms: fazla kuru ve tık gibi)."""
    sure = 0.32 if acik else 0.14; t = _t(fs, sure)
    up = 4; tu = np.arange(len(t) * up) / (fs * up)
    met = sum(np.sign(np.sin(2 * np.pi * f * ton * tu)) for f in (205.3, 304.4, 369.6, 522.7, 540.0, 800.0))
    met = resample_poly(met, 1, up)[:len(t)] / 6
    x = 0.6 * met + 0.5 * rng.normal(0, 1, len(t))
    x = _f(x, "bp", [6500, 14000], fs, 4)
    return x * np.exp(-t / (0.11 if acik else 0.036))


def rim(fs):
    t = _t(fs, 0.08)
    return (np.sin(2 * np.pi * 820 * t) + 0.5 * np.sin(2 * np.pi * 1650 * t)) * np.exp(-t / 0.012)


def shaker(fs, rng):
    t = _t(fs, 0.09)
    return _f(rng.normal(0, 1, len(t)), "bp", [5000, 11000], fs) * np.minimum(1, t / 0.012) * np.exp(-t / 0.03)


def crash(fs, rng, sure=2.6):
    t = _t(fs, sure)
    x = _f(rng.normal(0, 1, len(t)), "hp", 3500, fs) * np.exp(-t / (sure / 4))
    return x + 0.3 * _f(rng.normal(0, 1, len(t)), "bp", [5000, 9000], fs) * np.exp(-t / 0.4)


def ters_crash(fs, rng, sure=1.6):
    """Ters çevrilmiş zil: bölüm başına doğru yükselir, vuruşta biter."""
    return crash(fs, rng, sure * 1.5)[:int(sure * fs)][::-1] * np.linspace(0.3, 1, int(sure * fs))


# ---------------- 808 ----------------
def tek_devir(y, fs, t=0.25, P=2048, harmonik=24):
    """Kaydedilmiş bir 808 vuruşundan tek devirlik dalga biçimi (dalga tablosu): t anındaki perde öz ilintiyle bulunur, iki devir
    P noktaya örneklenip ortalanır, doğru akım ve 'harmonik' üstü atılır. b808(dalga=...) bu biçimi kaymalı osilatörde kullanır:
    perde ve kayma bizim notalarımızdan, tını kayıttan gelir."""
    from scipy.signal import resample
    x = np.asarray(y, dtype=float)[int(t * fs):int((t + 0.15) * fs)]; x = x - x.mean()
    ac = np.correlate(x, x, "full")[len(x) - 1:]; lo, hi = int(fs / 200), int(fs / 28)
    per = lo + int(np.argmax(ac[lo:hi]))
    i = int(np.argmax(np.diff(np.sign(x[:per])) > 0))              # yükselen sıfır geçişinden başla
    tab = resample(x[i:i + 2 * per], 2 * P).reshape(2, P).mean(0)
    X = np.fft.rfft(tab); X[0] = 0; X[harmonik + 1:] = 0; tab = np.fft.irfft(X, P)
    return tab / (np.max(np.abs(tab)) + 1e-12)


def b808(fs, notalar, n, surme=0.09, surus=2.8, tau=1.1, dalga=None):
    """notalar: [(başlangıç_sn, süre_sn, midi, kayma)] sıralı. Tek sürekli osilatör: kaymalı notada genlik sürer, perde bir önceki
    notadan 'surme' sn'de kayar (808 glide); kaymasız notada 4 ms kısılıp yeniden vurur, başta kısa perde vuruşu (tok ses).
    Doygunluk (tanh) üst harmonik verir: telefon hoparlöründe de duyulsun.
    dalga: tek_devir() tablosu; verilirse sinüs yerine kaydedilmiş 808'in tınısı çalar (doygunluk 'surus' ile yine uygulanır)."""
    f = np.zeros(n); a = np.zeros(n); onceki = None
    for s, d, m, kay in sorted(notalar):
        i, j = int(s * fs), min(n, int((s + d) * fs))
        if i >= n or j <= i: continue
        t = np.arange(j - i) / fs; hedef = hz(m)
        if kay and onceki is not None:
            f0 = hz(onceki); f[i:j] = hedef + (f0 - hedef) * np.clip(1 - t / surme, 0, 1) ** 2
            a0 = a[i - 1] if i > 0 and a[i - 1] > 0 else 0.7
            a[i:j] = a0 * np.exp(-t / (tau * 1.5))
        else:
            f[i:j] = hedef * (1 + 0.2 * np.exp(-t / 0.006))   # kısa tık; uzun perde düşüşü kayma gibi duyulur (referanslarda 10 sn'de ~0,5 kayma)
            a[i:j] = np.minimum(1, t / 0.003) * np.exp(-t / tau)
            k = int(0.004 * fs)
            if i - k > 0: a[i - k:i] *= np.linspace(1, 0, k)
        r = min(int(0.03 * fs), j - i); a[j - r:j] *= np.linspace(1, 0, r)
        onceki = m
    ph = 2 * np.pi * np.cumsum(f) / fs
    if dalga is not None:
        P = len(dalga); osc = np.interp((ph / (2 * np.pi)) % 1.0 * P, np.arange(P + 1), np.append(dalga, dalga[0]))
    else:
        osc = np.sin(ph) + 0.18 * np.sin(2 * ph)
    y = np.tanh(surus * osc) / np.tanh(surus) * a
    return _f(y, "lp", 3000, fs)


# ---------------- Telli, pad, zil ----------------
def saz(fs, f, sure, rng, parlak=0.7, cift=True, carpma=0.0, titreme=0.0):
    """Toplamsal telli (saz / kanun rengi): yüksek harmonikler hızlı söner, çift tel (±4 cent), tezene gürültüsü.
    Karplus-Strong yerine toplamsal: perde tam doğru, notalar vektörle hesaplanır.
    carpma: nota bu kadar yarım ses yukarıdan (eksi: aşağıdan) başlar, 45 ms'de yerine iner (sazdaki çarpma / kaydırma).
    titreme: 0,12 sn'den sonra açılan perde titremesi, cent (5,5 Hz)."""
    t = _t(fs, sure); y = np.zeros_like(t)
    egim = carpma * np.exp(-t / 0.014) + (titreme / 100.0) * np.clip((t - 0.12) / 0.15, 0, 1) * np.sin(2 * np.pi * 5.5 * t)
    faz = 2 * np.pi * np.cumsum(2 ** (egim / 12.0)) / fs if (carpma or titreme) else 2 * np.pi * t
    K = int(min(28, 9000 / f))
    for ayar in ((-4, 4) if cift else (0,)):
        ff = f * 2 ** (ayar / 1200)
        for k in range(1, K + 1):
            fk = ff * k * (1 + 0.0004 * k * k)                        # hafif inharmoniklik: metalik tel
            amp = (1 / k ** (1.25 - 0.5 * parlak)) * (1.3 if k in (2, 3) else 1)
            y += amp * np.sin(fk * faz + rng.uniform(0, 6.28)) * np.exp(-t * (1.6 + 0.55 * k ** 1.3))
    c = int(0.006 * fs); y[:c] += _f(rng.normal(0, 1, c), "hp", 2500, fs) * np.linspace(1, 0, c) * 0.8
    r = min(int(0.04 * fs), len(t)); y[-r:] *= np.linspace(1, 0, r)
    return np.tanh(0.9 * y / (np.max(np.abs(y)) + 1e-9))


def _testere(fs, f, n, rng):
    up = 4; ph = (rng.uniform(0, 1) + f * np.arange(n * up) / (fs * up)) % 1
    return resample_poly(2 * ph - 1, 1, up)[:n]


def pad(fs, notalar, sure, rng, kesim=1800, atak=0.35, birakma=0.6, ses=5, sapma=12):
    """Ayarı kaydırılmış testereler (supersaw), alçak geçiren süzgeç. notalar: midi listesi."""
    n = int((sure + birakma) * fs); y = np.zeros(n)
    for m in notalar:
        for v in range(ses):
            c = (v - (ses - 1) / 2) / ((ses - 1) / 2) * sapma
            y += _testere(fs, hz(m) * 2 ** (c / 1200), n, rng)
    t = np.arange(n) / fs
    env = np.minimum(1, t / atak) * np.where(t > sure, np.exp(-(t - sure) / (birakma / 3)), 1)
    y = _f(y, "lp", kesim, fs, 2) * env
    return y / (len(notalar) * ses)


def zil(fs, f, sure, oran=3.5, indeks=2.5):
    """FM zil: taşıyıcı f, modülatör f·oran; indeks hızla söner."""
    t = _t(fs, sure); I = indeks * np.exp(-t / 0.25)
    return np.sin(2 * np.pi * f * t + I * np.sin(2 * np.pi * f * oran * t)) * np.exp(-t / (sure / 3)) * np.minimum(1, t / 0.002)


# ---------------- Efektler ----------------
def riser(fs, rng, sure):
    """Gürültü süpürmesi (300 Hz → 9 kHz) + yükselen testere; sonunda en yüksek."""
    n = int(sure * fs); nz = rng.normal(0, 1, n); out = np.zeros(n); blk = 2048
    for k in range(0, n, blk):
        fc = 300 * (9000 / 300) ** (k / n)
        out[k:k + blk] = sosfilt(butter(2, [fc * 0.7, min(fc * 1.4, 20000)], "bp", fs=fs, output="sos"), nz[k:k + blk])
    t = np.arange(n) / fs
    f = 110 * 2 ** (2.5 * t / sure); saw = 2 * ((np.cumsum(f) / fs) % 1) - 1
    return (out + 0.15 * _f(saw, "lp", 4000, fs)) * (t / t[-1]) ** 2


def dusus(fs, rng, sure=1.5):
    """Downlifter: yüksekten alçağa süpürme, sönerek."""
    return riser(fs, rng, sure)[::-1] * np.linspace(1, 0, int(sure * fs)) ** 0.5


def impact(fs, rng):
    t = _t(fs, 1.8)
    boom = np.sin(2 * np.pi * np.cumsum(36 + 50 * np.exp(-t / 0.07)) / fs) * np.exp(-t / 0.55)
    nz = _f(rng.normal(0, 1, len(t)), "lp", 1800, fs) * np.exp(-t / 0.2)
    return np.tanh(1.5 * (0.9 * boom + 0.35 * nz))


def bant_durdur(x, fs, sure=0.6):
    """Teyp durması: x'in son 'sure' saniyesi giderek yavaşlar ve perdesi düşer (çalma hızı 1 → 0)."""
    n = int(sure * fs)
    if n >= len(x): return x
    bas, son = x[:-n], x[-n:]
    hiz = np.linspace(1, 0, n) ** 1.5
    konum = np.cumsum(hiz); konum = konum / konum[-1] * (n * 0.55)
    yeni = np.interp(konum, np.arange(n), son) * np.linspace(1, 0, n) ** 0.5
    return np.concatenate([bas, yeni])


# ---------------- Telefon (şarkının imzası) ----------------
def titresim(fs, rng, darbe=2):
    """Masada titreşen telefon: 0,4 sn açık, 0,25 sn kapalı. Motor ~170 Hz, masa tıkırtısı üst harmonik."""
    sure = darbe * 0.65; t = _t(fs, sure)
    motor = np.sign(np.sin(2 * np.pi * 168 * t + 0.3 * np.sin(2 * np.pi * 7 * t)))
    on = ((t % 0.65) < 0.4).astype(float); on = np.convolve(on, np.ones(int(0.01 * fs)) / int(0.01 * fs), "same")
    x = _f(motor, "bp", [120, 2500], fs) + 0.25 * _f(rng.normal(0, 1, len(t)), "bp", [2000, 6000], fs) * motor
    return x * on * 0.6


def dokunma(fs, rng):
    """Ekrana dokunma: çok kısa, yumuşak tık (cam üstünde parmak)."""
    t = _t(fs, 0.03)
    return (_f(rng.normal(0, 1, len(t)), "bp", [1500, 5000], fs) * np.exp(-t / 0.004)
            + 0.4 * np.sin(2 * np.pi * 240 * t) * np.exp(-t / 0.008))


def yazma(fs, rng, sure, hiz=8.0):
    """Klavyede yazma: düzensiz aralıklı dokunmalar (saniyede ~hiz)."""
    n = int(sure * fs); y = np.zeros(n); s = 0.0
    while s < sure - 0.04:
        d = dokunma(fs, rng) * rng.uniform(0.6, 1.0); i = int(s * fs)
        y[i:i + len(d)] += d[:n - i]; s += rng.gamma(4, 1 / (4 * hiz))
    return y


def bildirim(fs):
    """Genel bir mesaj sesi: iki kısa sinüs (A6 → E7), zil gibi sönerek. Hiçbir uygulamanın sesi değil."""
    a = zil(fs, 1760, 0.25, oran=2.0, indeks=0.6); b = zil(fs, 2637, 0.35, oran=2.0, indeks=0.6)
    y = np.zeros(int(0.45 * fs)); y[:len(a)] += a; i = int(0.09 * fs); y[i:i + len(b)] += b
    return y * 0.5


def calma(fs, kez=1):
    """Arama çalıyor (karşı taraf açmadı): 425 Hz, 1 sn açık 4 sn kapalı (Türkiye ve Avrupa telekom standardı)."""
    t = _t(fs, kez * 5.0 - 4.0); on = ((t % 5.0) < 1.0).astype(float)
    k = int(0.01 * fs); on = np.convolve(on, np.ones(k) / k, "same")
    return np.sin(2 * np.pi * 425 * t) * on * 0.5
