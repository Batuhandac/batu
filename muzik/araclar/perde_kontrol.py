"""Rehber vokalin (ya da senin kaydının) perdesini zamanlama dosyasıyla karşılaştırır.

Kullanım: python3 perde_kontrol.py <zamanlama_orijinal.json> <vokal.wav> [oktav_kaydirma=-1] [gecikme_sn=0] [ton=0]
Her notanın ortasındaki perdeyi ölçer; yazılı notadan ±50 cent içinde olanları sayar.
Kendi kaydın için: oktav_kaydirma=0 (yazıldığı gibi) ya da -1 (bir oktav aşağı); kaydın şarkıdan
önce/sonra başlıyorsa gecikmeyi saniye cinsinden ver. Gerekenler: pip install praat-parselmouth
"""
import sys, json, math
import parselmouth

zf, wav = sys.argv[1], sys.argv[2]
octave = int(sys.argv[3]) if len(sys.argv) > 3 else -1
delay = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
ton = int(sys.argv[5]) if len(sys.argv) > 5 else 0
d = json.load(open(zf, encoding="utf-8"))
pitch = parselmouth.Sound(wav).to_pitch(time_step=0.01, pitch_floor=60, pitch_ceiling=700)

def hz(m): return 440 * 2 ** ((m + ton + 12 * octave - 69) / 12)
ok = total = silent = 0
worst = []
for line in d["satirlar"]:
    for sy in line["syl"]:
        for m, a, b in sy["n"]:
            a, b = a + delay, b + delay
            lo, hi = a + 0.3 * (b - a), b - 0.3 * (b - a)
            vals = [pitch.get_value_at_time(lo + k * (hi - lo) / 6) for k in range(7)]
            vals = sorted(v for v in vals if v and not math.isnan(v))
            total += 1
            if not vals:
                silent += 1; worst.append((999, line["key"], sy["t"], a)); continue
            cents = 1200 * math.log2(vals[len(vals) // 2] / hz(m))
            if abs(cents) <= 50: ok += 1
            else: worst.append((abs(cents), line["key"], sy["t"], a))
print(f"{ok}/{total} nota ±50 cent içinde, {silent} notada ses yok")
for c, k, t, a in sorted(worst, reverse=True)[:15]:
    print(f"  {k:4} {t:6} {a:7.2f} sn  sapma {'sessiz' if c == 999 else f'{c:.0f} cent'}")
