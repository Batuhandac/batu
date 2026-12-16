"""Konvolüsyon yankısı için darbe tepkisi (IR) üretir: Freeverb'den daha doğal bir oda ya da plaka.

Gerçek odalarda tizler basslardan önce söner ve iki kulağa gelen yansımalar birbirinden farklıdır.
Burada da öyle: stereo ilintisiz gürültü, frekans bandına göre farklı sönüm süresi (RT60), erken yansımalar
ve ön gecikme. Çıktı pedalboard.Convolution'a verilecek bir WAV dosyasıdır.
"""
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt

def ir_uret(path, fs=44100, rt60=1.6, on_gecikme_ms=18, parlaklik=0.6, genislik=1.0, erken=True, seed=5):
    rng = np.random.default_rng(seed)
    n = int(fs * rt60 * 1.3); t = np.arange(n) / fs
    bands = [(None, 250, 1.15), (250, 1000, 1.0), (1000, 4000, 0.8), (4000, 9000, 0.55 * (0.6 + parlaklik)), (9000, None, 0.35 * (0.6 + parlaklik))]
    out = np.zeros((2, n))
    for ch in range(2):
        nz = rng.normal(0, 1, n)
        for lo, hi, k in bands:
            if lo is None: sos = butter(4, hi, "lp", fs=fs, output="sos")
            elif hi is None: sos = butter(4, lo, "hp", fs=fs, output="sos")
            else: sos = butter(4, [lo, hi], "bp", fs=fs, output="sos")
            rt = rt60 * k
            out[ch] += sosfilt(sos, nz) * np.exp(-6.91 * t / rt)
    # yumuşak başlangıç (yoğunluk birikimi)
    out *= np.minimum(1, t / 0.025) ** 1.5
    if erken:                                   # erken yansımalar: birkaç seyrek, kısılmış darbe
        for ch in range(2):
            for _ in range(10):
                d = rng.uniform(0.004, 0.045); i = int(d * fs)
                out[ch, i] += rng.choice([-1, 1]) * rng.uniform(0.3, 0.8) * np.exp(-d / 0.03)
    mid, side = (out[0] + out[1]) / 2, (out[0] - out[1]) / 2
    out = np.stack([mid + genislik * side, mid - genislik * side])
    pre = np.zeros((2, int(on_gecikme_ms / 1000 * fs)))
    out = np.concatenate([pre, out], axis=1)
    out /= np.sqrt((out ** 2).sum(axis=1).max())          # enerji 1
    sf.write(path, out.T.astype(np.float32), fs)
    return path

if __name__ == "__main__":
    import sys
    ir_uret(sys.argv[1] if len(sys.argv) > 1 else "oda.wav")
