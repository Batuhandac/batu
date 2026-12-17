"""Enstrüman etiketi: AudioSet üzerinde eğitilmiş AST modeli (Hugging Face: Xenova/ast-finetuned-audioset-10-10-0.4593, ONNX).
Kullanım: python -I etiket.py <model_dizini> <cikti.jsonl> <wav> [wav ...]
Her dosya 10,24 sn'lik pencerelere bölünür; sınıf olasılıklarının ortalaması ve en yükseği yazılır."""
import sys, json, os, numpy as np, torch, torchaudio, onnxruntime as ort, librosa
mdl, outp, files = sys.argv[1], sys.argv[2], sys.argv[3:]
cfg = json.load(open(f"{mdl}/config.json")); lab = [cfg["id2label"][str(i)] for i in range(len(cfg["id2label"]))]
so = ort.SessionOptions(); so.intra_op_num_threads = 2
sess = ort.InferenceSession(f"{mdl}/model.onnx", so, providers=["CPUExecutionProvider"]); inp = sess.get_inputs()[0].name
MEAN, STD = -4.2677393, 4.5689974
ILGI = ["Acoustic guitar", "Electric guitar", "Guitar", "Plucked string instrument", "Mandolin", "Sitar", "Banjo", "Zither", "Harp",
        "Piano", "Electric piano", "Keyboard (musical)", "Synthesizer", "Organ", "Violin, fiddle", "String section", "Bowed string instrument",
        "Cello", "Flute", "Clarinet", "Wind instrument, woodwind instrument", "Saxophone", "Trumpet", "Brass instrument", "Accordion",
        "Drum machine", "Drum kit", "Tabla", "Percussion", "Middle Eastern music", "Hip hop music", "Pop music", "Electronic music",
        "Bass guitar", "Choir", "Strum", "Tambourine", "Hand clap" if "Hand clap" in lab else "Clapping"]
ILGI = [x for x in ILGI if x in lab]; IX = [lab.index(x) for x in ILGI]
def probs(path):
    y, _ = librosa.load(path, sr=16000, mono=True)
    out = []
    for s in range(0, max(1, len(y) - 80000), 160000):
        seg = y[s:s + 163840]
        if np.sqrt(np.mean(seg ** 2)) < 1e-4: continue
        w = torch.tensor(seg).unsqueeze(0)
        fb = torchaudio.compliance.kaldi.fbank(w, htk_compat=True, sample_frequency=16000, use_energy=False, window_type="hanning", num_mel_bins=128, dither=0.0, frame_shift=10)
        n = fb.shape[0]
        fb = torch.nn.functional.pad(fb, (0, 0, 0, 1024 - n)) if n < 1024 else fb[:1024]
        fb = ((fb - MEAN) / (STD * 2)).unsqueeze(0).numpy().astype(np.float32)
        lg = sess.run(None, {inp: fb})[0][0]
        out.append(1 / (1 + np.exp(-lg)))
    return np.array(out)
done = set()
if os.path.exists(outp):
    for l in open(outp, encoding="utf-8"):
        try: done.add(json.loads(l)["dosya"])
        except Exception: pass
with open(outp, "a", encoding="utf-8") as fo:
    for p in files:
        if p in done or not os.path.exists(p): continue
        P = probs(p)
        if not len(P): continue
        m = P.mean(0); top = np.argsort(m)[::-1][:8]
        r = {"dosya": p, "ilgi": {k: round(float(m[i]), 3) for k, i in zip(ILGI, IX)}, "ust": [[lab[i], round(float(m[i]), 3)] for i in top]}
        fo.write(json.dumps(r, ensure_ascii=False) + "\n"); fo.flush(); print("ok", p, [x[0] for x in r["ust"][:5]], flush=True)
