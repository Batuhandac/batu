# hece_hizala.py <cikti.jsonl> <is.json>
# is.json: [{"ad":..., "wav":..., "bpm":..., "kelimeler":[[kelime, bas, son, olasilik], ...]}]   (kelimeler: whisper ya da bilinen söz)
# Her kelimeyi MMS_FA ile harf düzeyinde hizalar, heceye böler; her hecenin başlangıcını, süresini, seviyesini yazar.
# Duraklamadan önceki son hecenin sonu = seviyenin hecenin tepesinden 15 dB düştüğü an.
# Gerekenler: torch, torchaudio (MMS_FA modeli ilk çalıştırmada iner; TORCH_HOME ile yeri seçilir), soundfile, scipy.
# Sonrası: satir_sonu_sure.py (süreler), satir_sonu_bicim.py (perde biçimi). Bulgular: research_notes/Yapanlar nasıl yapıyor/dinleme_olcumu.md §5.2
import sys, json, os, re
import numpy as np, soundfile as sf, torch, torchaudio
from torchaudio.pipelines import MMS_FA as B
from scipy.signal import resample_poly

torch.set_num_threads(2)
MODEL = B.get_model(with_star=True); MODEL.eval(); DICT = B.get_dict(star="*")
TR = str.maketrans({"ç": "c", "ş": "s", "ğ": "g", "ı": "i", "ö": "o", "ü": "u", "â": "a", "î": "i", "û": "u", "é": "e"})
UNLU = set("aeıioöuüâîû")

def temiz(w):
    w = w.lower().replace("İ", "i").replace("I", "ı").replace("i̇", "i")
    return "".join(c for c in w if c.isalpha())

def hecele(w):
    """Türkçe heceleme: her hecede bir ünlü; ünlüden önceki tek ünsüz sonraki heceye gider."""
    v = [i for i, c in enumerate(w) if c in UNLU]
    if len(v) <= 1: return [(0, len(w))]
    b = [0]
    for a, c in zip(v[:-1], v[1:]):
        b.append(c if c - a == 1 else c - 1)          # V|V   ya da   ...C|CV, V|CV
    return [(b[i], b[i + 1] if i + 1 < len(b) else len(w)) for i in range(len(b))]

def zarf(x, fs, pencere=0.03, adim=0.01):
    n = int(pencere * fs); h = int(adim * fs)
    k = max(1, (len(x) - n) // h + 1)
    return np.array([np.sqrt(np.mean(x[i * h:i * h + n] ** 2) + 1e-12) for i in range(k)]), adim

def oku(p):
    x, fs = sf.read(p); x = x.mean(1) if x.ndim > 1 else x
    if fs != 16000: x = resample_poly(x, 16000, fs)
    return x.astype(np.float32)

def obekle(K, bosluk=0.7, enuzun=12.0):
    """Kelimeleri hizalama öbeklerine ayırır (uzun sessizlikte ya da öbek çok uzayınca böl)."""
    out, cur = [], []
    for w in K:
        if cur and (w[1] - cur[-1][2] > bosluk or w[2] - cur[0][1] > enuzun): out.append(cur); cur = []
        cur.append(w)
    if cur: out.append(cur)
    return out

def hizala(x, obek):
    t0 = max(0.0, obek[0][1] - 0.35); t1 = min(len(x) / 16000, obek[-1][2] + 0.9)
    seg = torch.from_numpy(x[int(t0 * 16000):int(t1 * 16000)])[None, :]
    if seg.shape[1] < 4000: return None
    with torch.inference_mode(): em, _ = MODEL(seg)
    em = torch.log_softmax(em, dim=-1)
    harfler, sahip = [DICT["*"]], [(-1, -1)]
    for wi, w in enumerate(obek):
        t = temiz(w[0])
        for ci, c in enumerate(t):
            r = c.translate(TR)
            if r in DICT: harfler.append(DICT[r]); sahip.append((wi, ci))
    harfler.append(DICT["*"]); sahip.append((-1, -1))
    if len(harfler) < 4 or em.shape[1] < len(harfler): return None
    try: yol, skor = torchaudio.functional.forced_align(em, torch.tensor([harfler], dtype=torch.int32), blank=0)
    except Exception as e: return None
    span = torchaudio.functional.merge_tokens(yol[0], skor[0].exp(), blank=0)
    if len(span) != len(harfler): return None
    oran = seg.shape[1] / 16000 / em.shape[1]
    bas = {k: sp.start for k, sp in enumerate(span)}; sk = {k: [sp.score] for k, sp in enumerate(span)}
    return {sahip[k]: (t0 + bas[k] * oran, float(np.mean(sk[k]))) for k in range(len(harfler)) if sahip[k][0] >= 0}

def isle(is_, out):
    x = oku(is_["wav"]); E, adim = zarf(x, 16000); bpm = is_.get("bpm")
    K = [w for w in is_["kelimeler"] if temiz(w[0])]
    for obek in obekle(K):
        H = hizala(x, obek)
        if H is None: continue
        kel = []
        for wi, w in enumerate(obek):
            t = temiz(w[0]); hs = hecele(t)
            if not all((wi, a) in H for a, b in hs): kel.append(None); continue
            skor = float(np.mean([H[(wi, c)][1] for c in range(len(t)) if (wi, c) in H]))
            unlu_bas = []
            for a, b in hs:
                vi = next((c for c in range(a, b) if t[c] in UNLU), a)
                unlu_bas.append(H[(wi, vi)][0] if (wi, vi) in H else H[(wi, a)][0])
            kel.append({"k": t, "p": w[3] if len(w) > 3 else None, "skor": round(skor, 3), "heceler": [t[a:b] for a, b in hs],
                        "bas": [round(H[(wi, a)][0], 3) for a, b in hs], "unlu": [round(v, 3) for v in unlu_bas], "ek": w[4] if len(w) > 4 else None})
        # süreler: hece başından sonraki hece başına; kelime sonu için sonraki kelimenin başı ya da sesin bittiği an
        duz = [(i, j) for i, k in enumerate(kel) if k for j in range(len(k["heceler"]))]
        for n, (i, j) in enumerate(duz):
            k = kel[i]; b = k["unlu"][j]
            sonraki = None
            if n + 1 < len(duz):
                i2, j2 = duz[n + 1]
                if i2 == i or (i2 == i + 1): sonraki = kel[i2]["bas"][j2]
            # sesin bittiği an: ünlüden sonra tepe, tepeden 15 dB düşüş
            f0 = int(b / adim); f1 = int(((sonraki if sonraki else b + 4.0)) / adim); f1 = min(f1, len(E) - 1)
            if f1 <= f0 + 1: bit = b + 0.02; tepe = E[min(f0, len(E) - 1)]
            else:
                parca = E[f0:f1]; pk = int(np.argmax(parca[:max(2, int(0.25 / adim))])); tepe = parca[pk]
                dus = np.flatnonzero(parca[pk:] < tepe * 10 ** (-15 / 20))
                bit = (f0 + pk + (dus[0] if len(dus) else len(parca) - pk)) * adim
            k.setdefault("son", []).append(round(float(bit), 3)); k.setdefault("tepe_db", []).append(round(float(20 * np.log10(tepe + 1e-9)), 1))
            k.setdefault("sonraki", []).append(round(sonraki, 3) if sonraki else None)
        for k in kel:
            if k: out.write(json.dumps({"ad": is_["ad"], "bpm": bpm, **k}, ensure_ascii=False) + "\n")

if __name__ == "__main__":
    isler = json.load(open(sys.argv[2], encoding="utf-8"))
    with open(sys.argv[1], "w", encoding="utf-8") as out:
        for n, is_ in enumerate(isler):
            try: isle(is_, out)
            except Exception as e: print("HATA", is_["ad"], repr(e)[:200], flush=True)
            out.flush(); print("ok", n + 1, len(isler), is_["ad"], flush=True)
