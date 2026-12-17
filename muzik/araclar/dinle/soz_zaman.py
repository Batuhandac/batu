"""Ayrılmış vokalden kelime zamanlarını çıkarır (faster-whisper large-v3-turbo). Söz metni depoya konmaz; yalnız ölçü için.
Kullanım: python3 -I soz_zaman.py <cikti_dizini> <vocals.wav> [...]  (çıktı: <id>.json = [[kelime, bas, son, olasilik], ...])"""
import sys, json, os, time
import librosa
from faster_whisper import WhisperModel
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
m = WhisperModel("deepdml/faster-whisper-large-v3-turbo-ct2", device="cpu", compute_type="int8", cpu_threads=2)
for p in sys.argv[2:]:
    i = p.rstrip("/").split("/")[-2]; dst = f"{out}/{i}.json"
    if os.path.exists(dst): continue
    t = time.time()
    try:
        y, _ = librosa.load(p, sr=16000, mono=True)
        segs, info = m.transcribe(y, language="tr", word_timestamps=True, vad_filter=False, beam_size=3, condition_on_previous_text=False)
        w = [[x.word.strip(), round(x.start, 2), round(x.end, 2), round(x.probability, 2)] for s in segs for x in (s.words or [])]
    except Exception as e:
        w = []; print("HATA", i, repr(e))
    json.dump(w, open(dst, "w"), ensure_ascii=False)
    print("ok", i, len(w), "kelime", round(time.time() - t, 1), "sn", flush=True)
