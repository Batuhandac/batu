#!/usr/bin/env python3
"""Karışımı ölçer ve hit önizlemelerinden çıkan ölçüyle yan yana yazar.

Kullanım: [HIT_BICIMI=1] python3 karisim_olc.py <kayit.mp3|wav> <tanim.json> [pencere_baslangic_sn]
  HIT_BICIMI=1: kayıt önce 96 kb/sn MP3'e kodlanır, öyle ölçülür. Hit önizlemeleri bu biçimde; kodlama tepeleri büyüttüğü
  için tepe / ortalama aynı karışımda WAV'da 13,1, 192k MP3'te 13,7, 96k MP3'te 14,3 dB çıktı (19 Aralık 3). Hitlerle
  kıyas için bunu kullan; öbür dokuz ölçü biçimden etkilenmiyor (fark en çok 0,01 pay / 12 Hz).
  1) Bölüm bölüm: yükseklik (LUFS), parlaklık (ağırlık merkezi), bant payları, genişlik (yan/orta).
     Nakarat kıtadan yüksek ve parlak çıkmalı; çıkmıyorsa şarkı nakaratta büyümüyor demektir.
  2) 30 saniyelik pencere (varsayılan: ilk nakarat öncesinden başlar) hitlerin 30 saniyelik önizlemeleriyle
     aynı ölçülerle kıyaslanır.

HIT: Türkiye listelerinden 84 şarkının 30 saniyelik önizlemesinde aynı kodla ölçülen ortanca ve çeyrekler
(17 Aralık 2026; önizlemeler depoda yok, yalnız özet sayılar burada). Önizlemeler vokallidir; vokalsiz altyapıyı
bu sayılarla kıyaslama (alt ses payı vokalsiz kayıtta doğal olarak yüksek çıkar).
"""
import sys, json, subprocess, tempfile, os
import numpy as np, soundfile as sf, pyloudnorm as pyln

HIT = {  # ölçü: (ortanca, alt çeyrek, üst çeyrek)
    "kisa_aralik": (1.5, 0.8, 2.4), "tepe_ort": (12.15, 11.1, 13.5), "alt90": (0.41, 0.31, 0.55), "govde": (0.23, 0.17, 0.30),
    "orta": (0.26, 0.19, 0.36), "ust": (0.04, 0.02, 0.06), "hava": (0.02, 0.01, 0.03), "agirlik_hz": (564, 448, 764),
    "yan_orta_db": (-10.3, -12.3, -8.1), "mono_kayip_db": (-0.39, -0.62, -0.25),
}
AD = {"kisa_aralik": "3 sn'lik yükseklik aralığı (LU)", "tepe_ort": "tepe / ortalama (dB)", "alt90": "90 Hz altı pay", "govde": "90–300 Hz pay",
      "orta": "300–2000 Hz pay", "ust": "2–6 kHz pay", "hava": "6–16 kHz pay", "agirlik_hz": "ağırlık merkezi (Hz)",
      "yan_orta_db": "yan / orta (dB)", "mono_kayip_db": "mono toplamda kayıp (dB)"}

def oku(p):
    if os.environ.get("HIT_BICIMI") == "1":                                  # hit önizlemeleriyle aynı biçim: 96k MP3
        m = tempfile.NamedTemporaryFile(suffix=".mp3", delete=False).name
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-c:a", "libmp3lame", "-b:a", "96k", m], check=True)
        t = m[:-4] + ".wav"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", m, t], check=True)
        y, fs = sf.read(t, always_2d=True); os.unlink(t); os.unlink(m); return y, fs
    if p.lower().endswith(".wav"): return sf.read(p, always_2d=True)
    t = tempfile.NamedTemporaryFile(suffix=".wav", delete=False).name
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, t], check=True)
    y, fs = sf.read(t, always_2d=True); os.unlink(t); return y, fs

def olc(y, fs):
    if y.shape[1] == 1: y = np.repeat(y, 2, 1)
    mono = y.mean(1); m = pyln.Meter(fs)
    n = 1 << 15; P = np.zeros(n // 2 + 1)
    for i in range(0, max(1, len(mono) - n), n // 2):
        seg = mono[i:i + n]
        if len(seg) < n: seg = np.pad(seg, (0, n - len(seg)))
        P += np.abs(np.fft.rfft(seg * np.hanning(n))) ** 2
    fr = np.fft.rfftfreq(n, 1 / fs); tot = P.sum() + 1e-20
    pay = lambda a, b: float(P[(fr >= a) & (fr < b)].sum() / tot)
    r = lambda x: np.sqrt((x ** 2).mean() + 1e-20)
    mid, side = (y[:, 0] + y[:, 1]) / 2, (y[:, 0] - y[:, 1]) / 2
    w = int(3 * fs); st = [m.integrated_loudness(y[i:i + w]) for i in range(0, len(y) - w, fs)]
    st = [x for x in st if np.isfinite(x)]
    return {"lufs": m.integrated_loudness(y) if len(y) > 0.5 * fs else float("nan"),
            "kisa_aralik": float(np.percentile(st, 95) - np.percentile(st, 10)) if len(st) > 3 else float("nan"),
            "tepe_ort": 20 * np.log10(np.abs(y).max() / r(mono)),
            "alt90": pay(20, 90), "govde": pay(90, 300), "orta": pay(300, 2000), "ust": pay(2000, 6000), "hava": pay(6000, 16000),
            "agirlik_hz": float((P * fr).sum() / tot), "yan_orta_db": 20 * np.log10(r(side) / r(mid)),
            "mono_kayip_db": 20 * np.log10(r(mono) / np.sqrt((r(y[:, 0]) ** 2 + r(y[:, 1]) ** 2) / 2))}

if __name__ == "__main__":
    y, fs = oku(sys.argv[1]); T = json.load(open(sys.argv[2], encoding="utf-8"))
    spb = 60 / float(T.get("BPM", 94)); b = 0; B = {}      # tempo tanım dosyasında yoksa 94
    print(f"== {os.path.basename(sys.argv[1])}: bölüm bölüm ==")
    for s in T["SONG"]:
        a0, a1 = b * 4 * spb, (b + s[2]) * 4 * spb; b += s[2]
        d = olc(y[int(a0 * fs):int(a1 * fs)], fs); B.setdefault(s[0].rstrip("123"), []).append(d)
        print(f"  {s[1]:16s} {a0:6.1f}–{a1:6.1f} sn  {d['lufs']:6.1f} LUFS  ağırlık {d['agirlik_hz']:5.0f} Hz  90 Hz altı {d['alt90']:.2f}  300–2000 Hz {d['orta']:.2f}  yan/orta {d['yan_orta_db']:6.1f} dB")
    if "verse" in B and "chorus" in B:
        k = np.mean([d["lufs"] for d in B["verse"]]); n = np.mean([d["lufs"] for d in B["chorus"]])
        kp = np.mean([d["agirlik_hz"] for d in B["verse"]]); np_ = np.mean([d["agirlik_hz"] for d in B["chorus"]])
        print(f"  nakarat kıtadan {n - k:+.1f} LU yüksek, ağırlık merkezi {np_ / kp:.2f} kat  (ikisi de artı / 1'den büyük olmalı)")
    bas = float(sys.argv[3]) if len(sys.argv) > 3 else None
    if bas is None:      # ilk nakarattan 5,4 sn önce (hit önizlemeleri gibi: biraz giriş + nakarat)
        b = 0
        for s in T["SONG"]:
            if s[0].startswith("chorus"): bas = max(0, b * 4 * spb - 5.4); break
            b += s[2]
    d = olc(y[int(bas * fs):int((bas + 30) * fs)], fs)
    print(f"== {bas:.1f}–{bas + 30:.1f} sn penceresi, hit önizlemeleriyle ==")
    print("| ölçü | hitler: ortanca (çeyrekler) | bu kayıt | durum |\n|---|---|---|---|")
    for k, (med, q1, q3) in HIT.items():
        v = d[k]; durum = "bantta" if q1 <= v <= q3 else ("altında" if v < q1 else "üstünde")
        f = (lambda x: f"{x:.0f}") if k == "agirlik_hz" else (lambda x: f"{x:.2f}")
        print(f"| {AD[k]} | {f(med)} ({f(q1)}–{f(q3)}) | {f(v)} | {durum} |")
