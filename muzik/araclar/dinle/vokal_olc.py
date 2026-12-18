import sys, os, glob, numpy as np, soundfile as sf
"""Vokal kanalının (ayrılmış) üç ölçüsü, vokalin olduğu yarım saniyelik dilimlerde:
 1) vokal − geri kalan (geniş bant, dB)   2) vokal seviyesinin oynaklığı (400 ms RMS'in std'si, dB)
 3) vokal kanalının yan/orta oranı (dB; çift kayıt ve stereo yankı genişletir)
Kullanım: vokal_olc.py hit <htdemucs klasörü>  |  vokal_olc.py biz <karışım.wav stereo> <altyapi.wav stereo> <bas sn> <bit sn>
  hit: calistir.sh'in ayırdığı kanallar (her şarkı klasöründe vocals/bass/drums/other.wav). İndirilmiş veri: python3 -I ile çalıştır.
  biz: karışım = vokal + altyapı (ör. uretim.py'nin <ön ek>_rehber_vokal.wav ve <ön ek>_altyapi.wav dosyaları); vokal = karışım − altyapı.
18 Aralık, 117 hit: vokal − geri kalan ortanca -2,5 dB (-4,8 … -0,9), oynaklık 3,1 dB (2,2-4,2), yan/orta -13,2 dB (-17,1 … -9,8)."""
def db(x): return 10 * np.log10(np.mean(x ** 2) + 1e-12)
def olc(V, R, sr):
    Vm = V.mean(1); Rm = R.mean(1); w = sr // 2
    idx = [i for i in range(0, len(Vm) - w, w) if db(Vm[i:i + w]) > db(Vm) - 10]
    if len(idx) < 10: return None
    vv = np.concatenate([Vm[i:i + w] for i in idx]); rr = np.concatenate([Rm[i:i + w] for i in idx])
    VS = np.concatenate([V[i:i + w] for i in idx])
    k = int(0.4 * sr); seg = [db(vv[i:i + k]) for i in range(0, len(vv) - k, k)]
    mid = VS.mean(1); side = (VS[:, 0] - VS[:, 1]) / 2
    return db(vv) - db(rr), float(np.std(seg)), db(side) - db(mid)
if sys.argv[1] == 'hit':
    S = []
    for d in sorted(glob.glob(sys.argv[2] + '/*')):
        if not os.path.exists(d + '/vocals.wav'): continue
        V, sr = sf.read(d + '/vocals.wav', always_2d=True)
        R = sum(sf.read(d + '/%s.wav' % k, always_2d=True)[0] for k in ['bass', 'drums', 'other'])
        n = min(len(V), len(R)); r = olc(V[:n], R[:n], sr)
        if r: S.append(r)
    S = np.array(S); print('hit sayısı', len(S))
    for j, ad in enumerate(['vokal − geri kalan (dB)', 'vokal oynaklığı (dB)', 'vokal yan/orta (dB)']):
        q = np.percentile(S[:, j], [25, 50, 75]); print('%-26s ortanca %+.1f  (çeyrekler %+.1f … %+.1f)' % (ad, q[1], q[0], q[2]))
else:
    M, sr = sf.read(sys.argv[2], always_2d=True); A, _ = sf.read(sys.argv[3], always_2d=True)
    n = min(len(M), len(A)); s, e = int(float(sys.argv[4]) * sr), int(float(sys.argv[5]) * sr)
    V = (M[:n] - A[:n])[s:e]; R = A[:n][s:e]; r = olc(V, R, sr)
    print('vokal − geri kalan %+.1f dB | oynaklık %.1f dB | yan/orta %+.1f dB' % r)
