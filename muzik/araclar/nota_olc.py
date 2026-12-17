#!/usr/bin/env python3
"""Melodiyi kâğıt üstünde ölç: nakarat hitlerdeki gibi mi akıyor?

Kullanım:  python3 nota_olc.py <tanim.json> [bölüm adı ...]

Her bölüm için (tanim.json'daki SONG sırasına göre, aynı ad bir kez):
  - hece / 2 ölçü, hece / vuruş, hece / sn   (susları sayarak: satırın yeri kadar süre)
  - söylerken hece / sn                      (yalnız ses çıkan süre; dinleme ölçümüyle aynı tanım)
  - nota ortanca uzunluğu (vuruş), 1 vuruştan uzun notaların payı (adet ve süre)
  - aralıklar: aynı nota / adım (1-2 yarım ses) / atlama (3+) payı
  - hece nereye düşüyor: vuruşun üstü / aradaki sekizlik / on altılık
  - ritim tekrarı: bir ölçünün hece yerleri bir sonraki (ve iki sonraki) ölçüyle ne kadar aynı (0-1)

Hedef aralıklar dinleme ölçümünden gelir (research_notes/Yapanlar nasıl yapıyor/). Bu betik yalnız sayar;
iyi mi kötü mü olduğuna kulak karar verir.
"""
import json, sys, statistics as st

NOTE = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5, "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}
def p(n): return 12 * (int(n[-1]) + 1) + NOTE[n[:-1]]

def parse(spec):
    syl = []
    for tok in spec.split("|"):
        t, n, a, b = tok.split()
        if t == "~": syl[-1].append((p(n), float(a), float(b))); continue
        syl.append([(p(n), float(a), float(b))])
    return syl

def olc(lines, lb, bpm):
    """lines: [hece listesi], her satır lb vuruşluk yere oturur."""
    spb = 60 / bpm
    notes, onsets, nsyl, sung = [], [], 0, 0.0
    for i, syl in enumerate(lines):
        off = i * lb
        nsyl += len(syl)
        seg = sorted((n[1] + off, n[2] + off) for s in syl for n in s)
        a, b = seg[0]
        for x, y in seg[1:]:                       # 0,3 vuruştan kısa boşluk aynı cümle sayılır
            if x - b > 0.3: sung += b - a; a = x
            b = max(b, y)
        sung += b - a
        for s in syl:
            onsets.append(s[0][1] + off)
            for n in s: notes.append((n[0], n[1] + off, n[2] + off))
    notes.sort(key=lambda n: n[1])
    total = len(lines) * lb
    d = [n[2] - n[1] for n in notes]
    iv = [abs(notes[i + 1][0] - notes[i][0]) for i in range(len(notes) - 1)]
    pos = [round((o % 1) * 4) % 4 for o in onsets]
    nb = int(total // 4); G = [[0] * 16 for _ in range(nb)]
    for o in onsets:
        k = int(round(o * 4))
        if 0 <= k < nb * 16: G[k // 16][k % 16] = 1
    def sim(a, b):
        s = sum(x * y for x, y in zip(a, b)); return s / ((sum(a) * sum(b)) ** .5 + 1e-9)
    def rep(lag):
        v = [sim(G[i], G[i + lag]) for i in range(nb - lag) if sum(G[i]) > 2 and sum(G[i + lag]) > 2]
        return round(sum(v) / len(v), 2) if v else None
    return {
        "hece": nsyl, "hece_2olcu": round(nsyl / total * 8, 1), "hece_vurus": round(nsyl / total, 2),
        "hece_sn": round(nsyl / (total * spb), 2), "soylerken_hece_sn": round(nsyl / (sung * spb), 2),
        "nota_ortanca": round(st.median(d), 2), "uzun_nota": round(sum(x >= 1 for x in d) / len(d), 2),
        "uzun_sure": round(sum(x for x in d if x >= 1) / sum(d), 2),
        "ayni": round(sum(x == 0 for x in iv) / len(iv), 2), "adim": round(sum(0 < x <= 2 for x in iv) / len(iv), 2),
        "atlama": round(sum(x >= 3 for x in iv) / len(iv), 2),
        "vurusta": round(pos.count(0) / len(pos), 2), "arada8": round(pos.count(2) / len(pos), 2),
        "onaltilik": round((pos.count(1) + pos.count(3)) / len(pos), 2),
        "tekrar_1olcu": rep(1), "tekrar_2olcu": rep(2),
        "aralik": f"{min(n[0] for n in notes)}-{max(n[0] for n in notes)}",
    }

def main():
    t = json.load(open(sys.argv[1], encoding="utf-8")); bpm = t.get("bpm", 94)
    istenen = sys.argv[2:]; goruldu = set()
    L = {k: parse(v[1]) for k, v in t["L"].items()}
    keys = None
    for name, label, n, chords, lines, dmode, lb in t["SONG"]:
        if not lines or label in goruldu: continue
        if istenen and name not in istenen and label not in istenen: continue
        goruldu.add(label)
        r = olc([L[k] for k in lines], lb, bpm)
        if keys is None:
            keys = list(r); print("bölüm".ljust(18) + " ".join(k[:9].rjust(9) for k in keys))
        print(label.ljust(18) + " ".join(str(r[k]).rjust(9) for k in keys))

if __name__ == "__main__":
    main()
