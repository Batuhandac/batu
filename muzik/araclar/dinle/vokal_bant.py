"""Vokal kanalının tınısı: dokuz bantta enerji payı, yalnız vokalin olduğu yarım saniyelik dilimlerde.
Kullanım: python3 -I vokal_bant.py hit <htdemucs klasörü> <vokal_perde.py çıktısı (tsv)>   (indirilmiş veri: -I ile)
          python3 vokal_bant.py biz <vokal.wav>...   (vokal_isle.py'nin <tmp>/<ad>_vokal.wav dosyası)
  hit: şarkılar vokalin ortanca perdesine göre üç öbekte özetlenir (kalın: MIDI <= 52, orta: 52-58, ince: > 58), çünkü kalın sesin
  tınısı ince sesinkiyle aynı değil. 19 Aralık (4), 82 hit (kalın 17, orta 29, ince 36); ortanca (çeyrekler):
    bant (Hz)      kalın               orta                ince
    0-150          0,08 (0,04-0,11)    0,02 (0,01-0,05)    0,00
    150-250        0,10 (0,06-0,18)    0,21 (0,14-0,29)    0,02 (0,01-0,05)
    250-500        0,30 (0,20-0,39)    0,31 (0,23-0,38)    0,24 (0,19-0,32)
    500-1000       0,26 (0,16-0,31)    0,21 (0,16-0,27)    0,32 (0,28-0,39)
    1000-2000      0,11 (0,07-0,13)    0,10 (0,07-0,18)    0,19 (0,16-0,26)
    2000-4000      0,03 (0,02-0,06)    0,04 (0,03-0,06)    0,08 (0,06-0,12)
    4000-6500      0,02 (0,01-0,03)    0,01 (0,01-0,02)    0,02 (0,01-0,04)
    6500-10000     0,03 (0,02-0,05)    0,02 (0,01-0,04)    0,03 (0,02-0,04)
    10000 üstü     0,02 (0,01-0,02)    0,01 (0,00-0,02)    0,01 (0,01-0,02)
  Sınır: hit vokalleri karışımdan ayırma modeliyle çıkarıldı (htdemucs), bizimki gerçek vokal kanalı; yön gösterir, terazi değildir.
  Kullanımı: kayıt cihazı değişince vokal_isle.py zincirinin parlaklığı da değişir; fark buradan okunur, --eq ile kapatılır."""
import sys, os, glob, numpy as np, soundfile as sf
BANT = [(0, 150), (150, 250), (250, 500), (500, 1000), (1000, 2000), (2000, 4000), (4000, 6500), (6500, 10000), (10000, 22050)]
def pay(p):
    y, sr = sf.read(p, always_2d=True); y = y.mean(1); w = sr // 2
    db = lambda x: 10 * np.log10(np.mean(x ** 2) + 1e-12)
    idx = [i for i in range(0, len(y) - w, w) if db(y[i:i + w]) > db(y) - 10]
    if len(idx) < 10: return None
    v = np.concatenate([y[i:i + w] for i in idx]); P = np.abs(np.fft.rfft(v)) ** 2; f = np.fft.rfftfreq(len(v), 1 / sr); T = P.sum()
    return [float(P[(f >= a) & (f < b)].sum() / T) for a, b in BANT]
bas = "".join(f"{a}-{b}".rjust(11) for a, b in BANT)
if sys.argv[1] == "hit":
    med = {l.split("\t")[0]: float(l.split("\t")[1]) for l in open(sys.argv[3])}
    G = {"kalın (ortanca<=52)": [], "orta (52-58)": [], "ince (>58)": []}
    for d in sorted(glob.glob(sys.argv[2] + "/*")):
        k = os.path.basename(d)
        if k not in med or len(k) != 22 or not os.path.exists(d + "/vocals.wav"): continue
        r = pay(d + "/vocals.wav")
        if r: G["kalın (ortanca<=52)" if med[k] <= 52 else "orta (52-58)" if med[k] <= 58 else "ince (>58)"].append(r)
    print(" " * 30 + bas)
    for g, R in G.items():
        R = np.array(R)
        for ad, p in (("p25", 25), ("ort", 50), ("p75", 75)): print(f"{g:22s} n={len(R):2d} {ad} " + "".join(f"{v:11.3f}" for v in np.percentile(R, p, axis=0)))
else:
    print(" " * 30 + bas)
    for p in sys.argv[2:]:
        r = pay(p); print(f"{os.path.basename(p)[:29]:30s}" + ("".join(f"{v:11.3f}" for v in r) if r else " yetersiz"))
