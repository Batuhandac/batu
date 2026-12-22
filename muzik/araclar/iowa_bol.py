# 22 Aralık: Iowa Üniversitesi Elektronik Müzik Stüdyosu (MIS) keman kayıtlarını notalara böler.
# Kaynak dosyalarda bir telde sırayla (yarım ses yarım ses) çalınmış notalar ve aralarında sessizlik var (yankısız oda).
# Her notanın perdesi ölçülür, dosya adındaki aralıkla eşlenir; her telden (aynı nota farklı telde farklı renk) şu adla yazılır:
#   <çıkış>/IowaVn_<tel>_<nota><oktav>_<şiddet>.wav   (ör. IowaVn_sulA_c#5_mf.wav)
# Kayıtlar "1997'den beri kullanım kısıtı olmadan serbest" (L. Fritts); depoya konmaz. İndirilen veri: python3 -I ile.
# Kullanım: python3 -I iowa_bol.py <ham klasörü> <çıkış klasörü>
import sys, os, glob, re, numpy as np, soundfile as sf, librosa
HAM, CIK = sys.argv[1], sys.argv[2]; os.makedirs(CIK, exist_ok=True)
AD = ["c", "c#", "d", "d#", "e", "f", "f#", "g", "g#", "a", "a#", "b"]
NT = {"C": 0, "Db": 1, "D": 2, "Eb": 3, "E": 4, "F": 5, "Gb": 6, "G": 7, "Ab": 8, "A": 9, "Bb": 10, "B": 11}
def m_(s):
    r = re.match(r"([A-G]b?)(\d)", s); return 12 * (int(r.group(2)) + 1) + NT[r.group(1)]
ozet = []; json_ = {}
for p in sorted(glob.glob(os.path.join(HAM, "*.aif"))):
    b = os.path.basename(p).split("."); din, tel, ara = b[2], b[3], b[4]
    r = re.findall(r"[A-G]b?\d", ara); lo = m_(r[0]); hi = m_(r[1]) if len(r) > 1 else lo
    x, fs = sf.read(p, always_2d=True)
    if fs != 44100: x = librosa.resample(x.T, orig_sr=fs, target_sr=44100).T; fs = 44100
    mono = x.mean(1); h = 512
    rms = librosa.feature.rms(y=mono, frame_length=2048, hop_length=h)[0]; db = 20 * np.log10(rms + 1e-9)
    on = db > (db.max() - 38)
    # bölgeler: en az 0,25 sn ses, araları en az 0,15 sn sessizlik
    seg, i = [], 0
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and (on[j] or (j + int(0.15 * fs / h) < len(on) and on[j:j + int(0.15 * fs / h)].any())): j += 1
            if (j - i) * h / fs > 0.25: seg.append((i * h, j * h))
            i = j
        else: i += 1
    for a, e in seg:
        a = max(0, a - int(0.02 * fs)); e = min(len(mono), e + int(0.25 * fs))
        y = mono[a:e]; f0, vf, _ = librosa.pyin(y[:int(1.5 * fs)], fmin=180, fmax=2600, sr=fs, frame_length=2048, hop_length=256)
        if not np.any(vf): continue
        mm = float(np.nanmedian(69 + 12 * np.log2(f0[vf] / 440))); m = int(round(mm))
        if not (lo - 1 <= m <= hi + 1): continue
        st = x[a:e].copy(); k = int(0.004 * fs); st[:k] *= np.linspace(0, 1, k)[:, None]; k = int(0.2 * fs); st[-k:] *= np.linspace(1, 0, k)[:, None]
        ad = f"IowaVn_{tel}_{AD[m % 12]}{m // 12 - 1}_{din}.wav"
        if os.path.exists(os.path.join(CIK, ad)): continue                 # aynı telde aynı nota iki kez: ilki
        sf.write(os.path.join(CIK, ad), st.astype(np.float32), fs, subtype="FLOAT"); ozet.append((ad, mm - m, (e - a) / fs))
        json_.setdefault(ad, round(float(mm - m) * 100, 1))
for ad, c, s in sorted(ozet): print(f"{ad:32s} sapma {c * 100:+4.0f} c  süre {s:.1f} sn")
print(len(ozet), "nota")
import json; json.dump(json_, open(os.path.join(CIK, "sapma.json"), "w"), indent=0)      # her örneğin perde sapması (cent), akort için
