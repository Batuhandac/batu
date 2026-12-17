"""Enstrüman etiketlerini ailelere topla.  python3 etiket_ozet.py etiket.jsonl songs.json [eşik=0.10]
Aile "var" sayılır: ailedeki sınıflardan en yükseğinin olasılığı eşiği geçerse (30 sn'lik kesitin "öteki çalgılar" kanalında)."""
import json, sys, os, collections
AILE = {
 "gitar / telli (tezene)": ["Acoustic guitar", "Guitar", "Plucked string instrument", "Electric guitar", "Mandolin", "Zither", "Harp", "Banjo", "Sitar", "Strum"],
 "piyano / tuşlu": ["Piano", "Electric piano", "Keyboard (musical)", "Organ"],
 "synth": ["Synthesizer"],
 "yaylı": ["Violin, fiddle", "String section", "Bowed string instrument", "Cello"],
 "nefesli": ["Flute", "Clarinet", "Wind instrument, woodwind instrument", "Saxophone", "Trumpet", "Brass instrument"],
 "akordeon": ["Accordion"],
 "koro / geri vokal": ["Choir"],
}
rows = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8")]
songs = {s["id"]: s for s in json.load(open(sys.argv[2], encoding="utf-8"))}
esik = float(sys.argv[3]) if len(sys.argv) > 3 else 0.10
def idof(r): return os.path.basename(os.path.dirname(r["dosya"]))
def aile(r): return {a: max(r["ilgi"].get(k, 0) for k in ks) for a, ks in AILE.items()}
hit = [r for r in rows if not idof(r).startswith("BIZ")]
grp = {"hepsi": hit, "liste": [r for r in hit if str(songs.get(idof(r), {}).get("set")).startswith("liste")],
       "referans4": [r for r in hit if "referans" in str(songs.get(idof(r), {}).get("set"))],
       "85-105": [r for r in hit if 85 <= (songs.get(idof(r), {}).get("bpm") or 0) <= 105]}
print("eşik", esik, {k: len(v) for k, v in grp.items()})
print("aile".ljust(24) + "".join(k.rjust(12) for k in grp))
for a in AILE:
    print(a.ljust(24) + "".join(f"{sum(aile(r)[a] >= esik for r in v) / max(1, len(v)):12.0%}" for v in grp.values()))
n = collections.Counter(sum(v >= esik for v in aile(r).values()) for r in hit)
print("kesit başına aile sayısı:", dict(sorted(n.items())))
en = collections.Counter(max(aile(r), key=aile(r).get) for r in hit)
print("en baskın aile:", dict(en.most_common()))
for r in rows:
    if idof(r).startswith("BIZ"): print(idof(r), {a: round(v, 2) for a, v in aile(r).items() if v >= 0.03})
