"""TikTok anlarını şarkıdan keser: her an için vokalli ve altyapı klibi (1. an için akustik de).

Kullanım: python3 tiktok_klipleri.py <sarki_klasoru> <tmp>
Önce uretim.py çalışmış olmalı (tmp'de orijinal_rehber_vokal.wav, orijinal_altyapi.wav, akustik_altyapi.wav).
Anlar saniyeyle değil satırla tanımlı; sözler ya da tempo değişince zamanlar kendiliğinden güncellenir.
Çıktı: <sarki>/onizleme/tiktok/*.mp3 ve <sarki>/onizleme/tiktok/anlar.json (prova sayfası bunu kullanır).
"""
import sys, os, json, subprocess
import numpy as np, soundfile as sf

SONG, TMP = sys.argv[1], sys.argv[2]
Z = json.load(open(os.path.join(SONG, "zamanlama_orijinal.json"), encoding="utf-8"))
OUT = os.path.join(SONG, "onizleme", "tiktok"); os.makedirs(OUT, exist_ok=True)

def line(key, n=1):
    """key'in n. geçişi: (ilk hecenin başı, son hecenin sonu)"""
    hits = [l for l in Z["satirlar"] if l["key"] == key]
    l = hits[n - 1]
    return l["syl"][0]["n"][0][1], l["syl"][-1]["n"][-1][2]

# (dosya adı, prova düğmesi, başlangıç satırı, önce kaç sn, bitiş satırı, sonra kaç sn, akustik de kesilsin mi)
ANLAR = [
    ("1_varinca_yaz_demistim", "1 · Gitme diyecektim ama…", ("P1", 1), 0.3, ("C2", 1), 0.6, True),
    ("2_meger_gruba_atmissin", "2 · Meğer gruba \"Vardım\" atmışsın", ("V2a", 1), 0.4, ("V2d", 1), 0.4, False),
    ("3_yirmi_dakikalik_yol", "3 · Yirmi dakikalık yol… + tezahürat", ("C3", 1), 0.2, ("PCb", 1), 3.1, False),
    ("4_kopru_son_nakarat", "4 · \"Yazıyor\" çıktı, kayboldu → son nakarat", ("B3", 1), 0.3, ("C1", 3), 0.6, False),
    ("5_bile_bile_vardin_mi", "5 · Bile bile \"Vardın mı?\" yazdım", ("T1", 1), 0.4, ("T2", 1), 4.0, False),
    ("6_taksini_ben_cagirdim", "6 · Taksini de ben çağırdım ya", ("V1c", 1), 0.4, ("V1d", 1), 0.4, False),
]

def kes(src, a, b, dst, fin=0.03, fout=0.5):
    y, fs = sf.read(src)
    s = y[int(a * fs):int(b * fs)].copy(); n = len(s)
    ki, ko = int(fin * fs), int(fout * fs)
    s[:ki] *= np.linspace(0, 1, ki)[:, None]; s[n - ko:] *= np.linspace(1, 0, ko)[:, None]
    wav = os.path.join(TMP, "klip.wav"); sf.write(wav, s, fs)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-b:a", "192k", dst], check=True)

for f in os.listdir(OUT):                     # eski anların klipleri kalmasın
    if f.endswith(".mp3"): os.remove(os.path.join(OUT, f))
meta = []
for ad, dugme, (k1, n1), once, (k2, n2), sonra, akustik in ANLAR:
    a = round(line(k1, n1)[0] - once, 2); b = round(line(k2, n2)[1] + sonra, 2)
    kes(os.path.join(TMP, "orijinal_rehber_vokal.wav"), a, b, os.path.join(OUT, ad + "_vokal.mp3"))
    kes(os.path.join(TMP, "orijinal_altyapi.wav"), a, b, os.path.join(OUT, ad + "_altyapi.mp3"))
    if akustik: kes(os.path.join(TMP, "akustik_altyapi.wav"), a, b, os.path.join(OUT, ad + "_akustik.mp3"))
    meta.append({"ad": ad, "n": dugme, "s": a, "d": round(b - a, 2)})
    print(f"{ad:28s} {int(a // 60)}:{a % 60:04.1f} – {int(b // 60)}:{b % 60:04.1f} ({b - a:.1f} sn)")
json.dump(meta, open(os.path.join(OUT, "anlar.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
