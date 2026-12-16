"""Kanca demosu: aynı altyapının ilk nakaratına (Gm F Eb D7 x2 + nakarat sonrası) yeni bir
nakarat sözü ve melodisi koyar; yeni rehber sesle (sarkici.py) söyletip ~30 sn'lik demo keser.
Birkaç kancayı aynı müzikle yan yana dinleyip hangisinin "sardığını" seçmek için.

Kullanım: [TON=-3] python3 kanca_demo.py <kancalar.json> <tmp> <cikti_klasoru>
  TON: yarım ses kaydırma (kalın ses için -3 = Mi minör, -5 = Re minör). Önce o tonda altyapı
  üretilmiş olmalı: python3 uretim.py <sarki> <tmp> <ornekler> -3  ->  <tmp>/altyapi_ton-3.wav
  kancalar.json: [{"ad": "dosya_adi", "baslik": "Başlık",
                   "satirlar": {"C1": ["metin", "hece NOTA bas bit|..."], ..., "C4": [...], "PCa": [...], "PCb": [...]}}]
  Satır biçimi sarki01.py ile aynı (vuruşlar satırın içinde; söylenen[yazılan]).
Önce uretim.py çalışmış olmalı (<tmp>/orijinal_altyapi.wav).
"""
import sys, os, json, subprocess, copy
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import resample_poly
from pedalboard import Pedalboard, HighpassFilter, LowpassFilter, Compressor, PeakFilter, HighShelfFilter, LowShelfFilter, Delay, Limiter

sys.argv, ARG = [sys.argv[0]], sys.argv
import sarki01 as S
import sarkici as V

KANCA, TMP, OUT = ARG[1], ARG[2], ARG[3]
os.makedirs(OUT, exist_ok=True)
FS = 44100
TON = int(os.environ.get("TON", "0"))
EK = f"_ton{TON:+d}" if TON else ""
alt, afs = sf.read(os.path.join(TMP, f"altyapi_ton{TON:+d}.wav" if TON else "orijinal_altyapi.wav")); alt = alt.T if alt.ndim == 2 else np.stack([alt, alt])
meter = pyln.Meter(FS)
from piper_tts import PiperVoice
voice = PiperVoice.load(V.model_yolu(), include_alignments=True)
# ilk nakarat + nakarat sonrası: 12-24. ölçüler
BAS = 12 * 4 * S.SPB - 1.6
SON = 24 * 4 * S.SPB + 0.6

def demo(k):
    L0 = copy.deepcopy(S.L)
    for key, (txt, spec) in k["satirlar"].items(): S.L[key] = (txt, spec)
    S.LINES = {kk: (t, S.parse(sp)) for kk, (t, sp) in S.L.items()}
    _, _, timing = S.build()
    S.L.clear(); S.L.update(L0); S.LINES = {kk: (t, S.parse(sp)) for kk, (t, sp) in S.L.items()}
    secili = [l for l in timing if BAS <= l["syl"][0]["n"][0][1] < SON - 0.6]
    vok = np.zeros(int((SON + 2) * V.FS))
    for line in secili:
        y, t0 = V.satir_soyle(voice, line, ton=TON)
        if y is None: continue
        a = int(round(t0 * V.FS)); r = min(len(y) // 4, int(0.01 * V.FS))
        y[:r] *= np.linspace(0, 1, r); y[-r:] *= np.linspace(1, 0, r)
        vok[a:a + len(y)] += y[: len(vok) - a]
    v = resample_poly(vok, FS, V.FS).astype(np.float32)
    # gövde (200 Hz) biraz açık, 3 kHz az: rehber ses ince ve genizden duyulmasın
    v = Pedalboard([HighpassFilter(80), LowShelfFilter(200, 2.0), Compressor(-20, 3, 8, 100), PeakFilter(3000, 1.5, 1), HighShelfFilter(9000, 1.5)])(v[None, :], FS)[0]
    vst = np.stack([v, v])
    vdel = Pedalboard([HighpassFilter(400), LowpassFilter(5000), Delay(delay_seconds=S.SPB, feedback=0.28, mix=1.0)])(vst, FS)
    a, b = int(BAS * FS), int(SON * FS)
    ins = alt[:, a:b]; vx = (vst + 0.12 * vdel)[:, a:b]
    li, lv = meter.integrated_loudness(ins.T), meter.integrated_loudness(vx.T)
    mix = ins + vx * 10 ** ((li + 1.5 - lv) / 20)
    l = meter.integrated_loudness(mix.T); mix = mix * 10 ** ((-12.5 - l) / 20)
    mix = Limiter(threshold_db=-1.5, release_ms=80)(mix.astype(np.float32), FS) * 10 ** (-1.5 / 20)   # Limiter tepeyi 0 dBFS'e çekiyor; geri al
    n = mix.shape[1]; f = int(0.4 * FS); mix[:, -f:] *= np.linspace(1, 0, f)
    wav = os.path.join(TMP, "kanca_" + k["ad"] + EK + ".wav"); sf.write(wav, mix.T, FS)
    mp3 = os.path.join(OUT, k["ad"] + EK + ".mp3")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-b:a", "192k", mp3], check=True)
    # satır zamanları (demonun içinde, sn) -> sayfada söz göstermek için
    return {"ad": k["ad"], "baslik": k["baslik"], "ton": TON, "dosya": k["ad"] + EK + ".mp3",
            "satirlar": [[l["text"], round(l["syl"][0]["n"][0][1] - BAS, 2), round(l["syl"][-1]["n"][-1][2] - BAS, 2)] for l in secili]}

meta = [demo(k) for k in json.load(open(KANCA, encoding="utf-8"))]
json.dump(meta, open(os.path.join(OUT, f"kancalar{EK}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for m in meta: print(m["ad"], len(m["satirlar"]), "satır")
