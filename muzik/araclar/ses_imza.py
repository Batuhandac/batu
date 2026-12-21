# Ses imzası (prototip): hazır vokal veriyolu (2,N) üzerinde. Hedefler 117 hitin vokal kanalından:
# oynaklık (400 ms düzey std) ~3,1 dB, yan/orta ~-13 dB, tını bantları ortancaya yakın.
# 1) sürücü (rider): 400 ms düzeyini hedefe doğru yarı yarıya çeker (±4 dB, 150 ms yumuşatma) → sabit, önde
# 2) ton: 2,2 kHz -2 dB (genizden), 200 Hz alt raf +1 dB (gövde), 4,5 kHz +1 dB (netlik)
# 3) paralel doygunluk: 200 Hz–5 kHz bandı tanh ile sürülür, -14 dB karışır (yoğunluk, "eril" gövde)
# 4) mikro ikizleme: iki modülasyonlu kısa gecikme (12/17 ms ±1,2 ms, 0,23/0,31 Hz) sol/sağ, -15 dB → genişlik
import numpy as np
from scipy.signal import butter, sosfiltfilt, sosfilt
from pedalboard import Pedalboard, PeakFilter, LowShelfFilter
def _db(x): return 10 * np.log10(np.mean(x ** 2) + 1e-12)
def surucu(v, fs, oran=0.5, sinir=4.0, pencere=0.4):
    m = v.mean(0); h = int(0.05 * fs); n = len(m)
    rms = np.sqrt(np.convolve(m ** 2, np.ones(int(pencere * fs)) / int(pencere * fs), "same") + 1e-12)
    L = 20 * np.log10(rms + 1e-9); var = L > (np.percentile(L, 95) - 22)
    hedef = np.median(L[var]); g = np.where(var, np.clip((hedef - L) * oran, -sinir, sinir), 0.0)
    k = int(0.15 * fs); g = np.convolve(g, np.ones(k) / k, "same")
    return v * 10 ** (g / 20)
def ton(v, fs, genizden=-2.0, govde=1.0, netlik=1.0):
    pb = Pedalboard([PeakFilter(2200, genizden, 0.8), LowShelfFilter(200, govde, 0.7), PeakFilter(4500, netlik, 1.0)])
    return pb(v.astype(np.float32), fs)
def doygunluk(v, fs, db=-14.0, surme=4.0):
    s = butter(2, [200, 5000], "band", fs=fs, output="sos"); b = sosfilt(s, v, axis=1)
    pk = np.percentile(np.abs(b), 99.5) + 1e-9; y = np.tanh(surme * b / pk) * pk / surme
    y = y * 10 ** ((_db(b) - _db(y)) / 20)
    return v + y * 10 ** (db / 20)
def _mod_gec(x, fs, ms, sap, hz, faz):
    n = len(x); t = np.arange(n) / fs; d = (ms + sap * np.sin(2 * np.pi * hz * t + faz)) * fs / 1000
    i = np.arange(n) - d; i0 = np.floor(i).astype(int); fr = i - i0
    i0 = np.clip(i0, 0, n - 2); return x[i0] * (1 - fr) + x[i0 + 1] * fr
def ikiz(v, fs, db=-15.0):
    m = v.mean(0); s = butter(2, 180, "high", fs=fs, output="sos"); m = sosfilt(s, m)
    l = _mod_gec(m, fs, 12, 1.2, 0.23, 0.0); r = _mod_gec(m, fs, 17, 1.2, 0.31, 1.7)
    g = 10 ** (db / 20); return v + g * np.stack([l, r])
def imza(v, fs, **k):
    v = surucu(v, fs); v = ton(v, fs); v = doygunluk(v, fs); v = ikiz(v, fs)
    return v
if __name__ == "__main__":
    import sys, soundfile as sf
    x, fs = sf.read(sys.argv[1], always_2d=True); y = imza(x.T, fs)
    y = y * 10 ** ((_db(x.T) - _db(y)) / 20)
    sf.write(sys.argv[2], y.T.astype(np.float32), fs, subtype="FLOAT")
