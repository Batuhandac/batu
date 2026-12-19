"""Vokal kanalının perde dağılımı: ortanca, %10 ve %90 (MIDI nota numarası; 48 = Do3, 57 = La3, 60 = Do4), sesli pay.
Kullanım: python3 -I vokal_perde.py <htdemucs klasörü>/*/vocals.wav > perde.tsv   (indirilmiş veri: -I ile)
Satır: klasör adı, ortanca, %10, %90, sesli pay. vokal_bant.py bu dosyayla hitleri kalın / orta / ince diye ayırır.
19 Aralık (4), 82 hit: ortancaların dağılımı %10-%50-%90 = 48,6 / 57,3 / 65,1. Erkek seslerde BLOK3 48,5-54 (iki şarkıda 57 ve 60),
Çakal 53-59, Poizi 50 ve 58, Emir Can İğrek 47-59. Yani "kalın" söylemek (ortanca Do3-Re#3) hit aralığının içinde, BLOK3'ün bölgesi;
82 hitin 9'unda ortanca 48,6 ya da altı, 17'sinde 52 ya da altı. Ölçü: 30 saniyelik önizlemenin (çoğunlukla nakarat) ayrılmış vokal kanalı, DIO + StoneMask."""
import sys, numpy as np, soundfile as sf, pyworld as pw
from scipy.signal import resample_poly
for p in sys.argv[1:]:
    try:
        x, sr = sf.read(p, always_2d=True); x = x.mean(1)
        x = resample_poly(x, 16000, sr) if sr != 16000 else x
        f0, t = pw.dio(x.astype(np.float64), 16000, f0_floor=65, f0_ceil=900, frame_period=10); f0 = pw.stonemask(x.astype(np.float64), f0, t, 16000)
        e = np.sqrt(np.convolve(x ** 2, np.ones(160) / 160, "same"))[::160][:len(f0)]
        ok = (f0[:len(e)] > 0) & (e > 0.1 * np.percentile(e, 95))
        st = 12 * np.log2(f0[:len(e)][ok] / 440) + 69
        if len(st) < 200: continue
        print(p.split("/")[-2], round(float(np.median(st)), 2), round(float(np.percentile(st, 10)), 2), round(float(np.percentile(st, 90)), 2), round(float(ok.mean()), 2), sep="\t", flush=True)
    except Exception as ex: print("HATA", p, ex, file=sys.stderr)
