# Iowa MIS Bb klarnet kayıtlarını notalara böler: <çıkış>/IowaCl_<nota><oktav>_<şiddet>.wav ; perde ölçülür (çalan perde)
# Kayıtlar "1997'den beri kullanım kısıtı olmadan serbest" (L. Fritts); depoya konmaz. İndirilen veri: python3 -I ile.
# Kullanım: python3 -I klarnet_bol.py <ham klasörü> <çıkış klasörü>
import sys, os, glob, json, numpy as np, soundfile as sf, librosa
HAM, CIK = sys.argv[1], sys.argv[2]; os.makedirs(CIK, exist_ok=True)
AD = ["c", "c#", "d", "d#", "e", "f", "f#", "g", "g#", "a", "a#", "b"]; ozet = {}
for p in sorted(glob.glob(os.path.join(HAM, "*.aiff"))):
    din = os.path.basename(p).split(".")[1]
    x, fs = sf.read(p, always_2d=True); mono = x.mean(1)
    if fs != 44100: mono = librosa.resample(mono, orig_sr=fs, target_sr=44100); fs = 44100
    h = 512; db = 20*np.log10(librosa.feature.rms(y=mono, frame_length=2048, hop_length=h)[0] + 1e-9); on = db > db.max() - 40
    seg, i, g = [], 0, int(0.15*fs/h)
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and (on[j] or on[j:j+g].any()): j += 1
            if (j - i)*h/fs > 0.4: seg.append((i*h, j*h))
            i = j
        else: i += 1
    for a, b in seg:
        s = mono[max(0, a - int(0.02*fs)):min(len(mono), b + int(0.15*fs))]
        f0, v, _ = librosa.pyin(s[:int(min(len(s), 1.5*fs))], fmin=120, fmax=2200, sr=fs, frame_length=2048)
        f0 = f0[v] if np.any(v) else np.array([])
        if len(f0) < 10: continue
        mi = 69 + 12*np.log2(np.median(f0)/440); m = int(round(mi)); ad = f"{AD[m % 12]}{m//12 - 1}"
        o = os.path.join(CIK, f"IowaCl_{ad}_{din}.wav")
        if os.path.exists(o): continue
        sf.write(o, s.astype(np.float32), fs, subtype="FLOAT"); ozet[os.path.basename(o)] = {"sapma_c": round((mi - m)*100), "sure": round(len(s)/fs, 2)}
json.dump(ozet, open(os.path.join(CIK, "ozet.json"), "w"), indent=0)
print(len(ozet), "nota"); [print(k, v) for k, v in sorted(ozet.items())]
