"""Kayıt için REAPER proje dosyaları (.rpp) yazar: her kayıt bloğu için ayrı proje, açınca kayda hazır.

Her projede: altyapı kanalı (kilitli), "Söz" kanalı (her satır kendi yerinde boş bir kutu, notunda söz yazar),
kayda hazır "Vokal" kanalı (giriş 1, mono, dinleme kapalı: kulaklıksız kayıtta çınlama olmasın), bölüm bölgeleri,
WAV 24 bit kayıt. Zaman seçimi bloğun iki ölçü öncesinden satır sonunun 1,2 sn sonrasına kadar ve tekrar açık:
kayda basınca altyapı o aralıkta döner, her tur ayrı "take" olarak kaydedilir (kayit_sec.py tekrarları kendisi bulur).

Kullanım:
  python3 reaper_proje.py <sarki_klasoru> <cikti_klasoru> [--altyapi Ses/altyapi_sol.wav] [--sure 168.404]
Çıktı klasörüne 1_Tam_sarki.rpp … 6_E_Son_nakarat.rpp yazılır; altyapı dosyası proje klasörüne göre yolda olmalı.
Bloklar prova sayfasındaki "Kayıt blokları" ile aynı (satır sıraları zamanlama_orijinal.json'daki sıra).
Sözü karaoke gibi akan ekran için reaper_karaoke.py (REAPER'ın web arayüzünden çalma konumunu okur).
"""
import argparse, json, os

BLOKLAR = [("1_Tam_sarki", "Tam şarkı", 0, 33), ("2_A_Kita1", "A · Kıta 1 + nakarat öncesi", 2, 7),
           ("3_B_Nakarat", 'B · Nakarat + "Ah…"', 8, 13), ("4_C_Kita2", 'C · Kıta 2 + "Son görülmen"', 14, 19),
           ("5_D_Kopru", "D · Köprü", 26, 27), ("6_E_Son_nakarat", "E · Son nakarat + kapanış", 28, 33)]


def tirnak(s):
    """RPP dizesi: içinde " varsa ' ile, ikisi de varsa ` ile sarılır (REAPER'ın kuralı)."""
    for q in ('"', "'", "`"):
        if q not in s: return q + s + q
    return '"' + s.replace('"', "'") + '"'


def satir_zamanlari(Z):
    out = []
    for L in Z["satirlar"]:
        n = [x for h in L["syl"] for x in h["n"]]
        out.append((min(x[1] for x in n), max(x[2] for x in n), L["text"], L.get("sec", "")))
    return out


def bolumler(T, spb):
    b, out = 0, []
    for s in T["SONG"]:
        out.append((s[1], b * 4 * spb, (b + s[2]) * 4 * spb)); b += s[2]
    return out


def proje(ad, bas, son, satirlar, bolum, bpm, altyapi, sure):
    r = [f'<REAPER_PROJECT 0.1 "7.0" 0', "  RIPPLE 0", f"  CURSOR {bas:.3f}", f"  ZOOM {1100 / (son - bas):.2f} {int(bas * 1100 / (son - bas))} 0", "  LOOP 1",
         f"  RECORD_PATH {tirnak('Kayitlar/' + ad)} {tirnak('')}", "  <RECORD_CFG", "    ZXZhdxgAAQ==", "  >",
         f"  TEMPO {bpm} 4 4", f"  SELECTION {bas:.3f} {son:.3f}", f"  SELECTION2 {bas:.3f} {son:.3f}"]
    for i, (isim, a, b) in enumerate(bolum, 1):                         # bölge: başlangıç ve bitiş satırı aynı numarayla
        r += [f"  MARKER {i} {a:.3f} {tirnak(isim)} 1", f"  MARKER {i} {b:.3f} {tirnak('')} 1"]
    r += ["  <TRACK", f"    NAME {tirnak('Altyapı')}", "    VOLPAN 1 0 -1 -1 1", "    REC 0 0 0 0 0 0 0 0", "    NCHAN 2",
          "    <ITEM", "      POSITION 0", f"      LENGTH {sure:.3f}", "      LOCK 1", f"      NAME {tirnak('altyapı')}",
          "      <SOURCE WAVE", f"        FILE {tirnak(altyapi)}", "      >", "    >", "  >"]
    r += ["  <TRACK", f"    NAME {tirnak('Söz')}", "    TRACKHEIGHT 110 0 0 0 0 0", "    VOLPAN 1 0 -1 -1 1", "    REC 0 0 0 0 0 0 0 0"]
    for s, e, t, _ in satirlar:                                         # boş kutu: sesi yok, notu sözü gösterir (boş kutuda REAPER adı değil notu yazar)
        r += ["    <ITEM", f"      POSITION {s:.3f}", f"      LENGTH {max(0.5, e - s):.3f}", "      LOCK 1", "      <NOTES", "        |" + t, "      >", "    >"]
    r += ["  >", "  <TRACK", f"    NAME {tirnak('Vokal')}", "    VOLPAN 1 0 -1 -1 1", "    REC 1 0 0 0 0 0 0 0", "    NCHAN 2", "  >", ">"]
    return "\n".join(r) + "\n"


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("sarki"); ap.add_argument("cikti")
    ap.add_argument("--altyapi", default="Ses/altyapi_sol.wav"); ap.add_argument("--sure", type=float, default=168.404)
    A = ap.parse_args()
    Z = json.load(open(os.path.join(A.sarki, "zamanlama_orijinal.json"), encoding="utf-8"))
    T = json.load(open(os.path.join(A.sarki, "tanim.json"), encoding="utf-8"))
    bpm = float(Z["bpm"]); spb = 60 / bpm; S = satir_zamanlari(Z); BOL = bolumler(T, spb)
    os.makedirs(A.cikti, exist_ok=True)
    for ad, isim, a, b in BLOKLAR:
        bas = max(0.0, S[a][0] - 2 * 4 * spb); son = min(S[b][1] + 1.2, A.sure - 0.3)
        with open(os.path.join(A.cikti, ad + ".rpp"), "w", encoding="utf-8") as f:
            f.write(proje(ad, bas, son, S, BOL, bpm, A.altyapi, A.sure))
        print(f"{ad}.rpp  {isim}: {bas:6.2f}–{son:6.2f} sn ({son - bas:.1f} sn), satır {a}-{b}")
