"""VARINCA YAZ — taslak üretici.

Üretir: MIDI parçaları, hece zamanlaması (JSON) ve rehber vokal (MBROLA tr1 ile, WAV).
Kullanım: python3 sarki01.py <sarki_klasoru> [gecici_klasor]
Gerekenler: pip install mido; apt install espeak-ng mbrola mbrola-tr1
"""
import sys, os, json, math, random, subprocess
import mido

BPM, TPB = 94, 480
SPB = 60 / BPM
random.seed(7)

NOTE = {"C":0,"C#":1,"D":2,"Eb":3,"E":4,"F":5,"F#":6,"G":7,"Ab":8,"A":9,"Bb":10,"B":11}
def p(n): return 12 * (int(n[-1]) + 1) + NOTE[n[:-1]]

# ---------- Söz + melodi: "hece nota başlangıç bitiş" (vuruş, satırın içinde); "~" = önceki heceyi uzat ----------
# v4 "VARINCA YAZ". Sol minör, 94 BPM. Notalar yazılan oktavda; rehber vokal bir oktav aşağıda söyler.
# Dayanak: research_notes/Tek şarkı analizi/referans_harman.md (Emir Can İğrek x Zeynep Bastık x Çakal x BLOK3)
L = {
 # Nakarat (Gm F Eb D7, ölçü başına bir akor; tepe nota Eb5 = söylenen Eb4)
 "C1": ("Varınca yaz demiştim", "va D5 0 .5|rın D5 .5 1|ca Eb5 1 1.5|yaz D5 1.5 3|de C5 3.5 4|miş Bb4 4 4.5|tim A4 4.5 6"),
 "C2": ("Hâlâ yazmadın, hiç mi varmadın?", "hâ C5 0 .5|lâ C5 .5 1|yaz D5 1 1.5|ma C5 1.5 2|dın Bb4 2 3|hiç Bb4 3.5 4|mi A4 4 4.5|var Bb4 4.5 5|ma A4 5 5.5|dın F#4 5.5 7"),
 "C3": ("Arabanı izledim, köşeyi döndün", "a G4 0 .5|ra Bb4 .5 1|ba D5 1 1.5|nı D5 1.5 2|iz Eb5 2 2.5|le D5 2.5 3|dim C5 3 3.75|kö C5 4 4.5|şe Bb4 4.5 5|yi A4 5 5.5|dön C5 5.5 6|dün A4 6 7"),
 "C4": ("Yoksa vardın da bana mı yazmadın?", "yok Bb4 0 .5|sa C5 .5 1|var D5 1 1.5|dın C5 1.5 2|da Bb4 2 2.5|ba C5 2.5 3|na Bb4 3 3.5|mı A4 3.5 4|yaz C5 4 4.5|ma Bb4 4.5 5|dın A4 5 7"),
 # Nakarat sonrası: başlık üç kez, 2-3 perdede (Zeynep'in "Ara, ara, ara"sı, Çakal'ın nakarat tekrarları gibi)
 "PCa": ("Varınca yaz, varınca yaz", "va D5 0 .25|rın D5 .25 .5|ca Eb5 .5 1|yaz D5 1 2.5|va C5 4 4.25|rın C5 4.25 4.5|ca D5 4.5 5|yaz C5 5 6.5"),
 "PCb": ("Varınca yaz", "va D5 0 .25|rın D5 .25 .5|ca Eb5 .5 1|yaz D5 1 3"),
 # Kıta 1 (Gm Dm7 Cm Cm): alçak, yakın, konuşur gibi
 "V1a": ("Montunu giydin, bardağın yarım kaldı", "mon G4 .5 1|tu G4 1 1.25|nu G4 1.25 1.5|giy Bb4 1.5 2|din A4 2 3|bar F4 3.5 4|da G4 4 4.5|ğın A4 4.5 5|ya A4 5 5.5|rım Bb4 5.5 6|kal A4 6 6.5|dı G4 6.5 7.5"),
 "V1b": ("Her yere geç kalırdın, bu gece erken kalktın", "her G4 .5 1|ye G4 1 1.25|re G4 1.25 1.5|geç C5 1.5 2|ka Bb4 2 2.5|lır A4 2.5 3|dın G4 3 3.5|bu G4 4 4.5|ge A4 4.5 5|ce Bb4 5 5.5|er A4 5.5 6|ken G4 6 6.5|kalk F4 6.5 7|tın Eb4 7 7.75"),
 "V1c": ("Felek de acele etti, araban hemen geldi", "fe Bb4 .5 1|lek A4 1 1.5|de G4 1.5 2|a G4 2 2.25|ce G4 2.25 2.5|le A4 2.5 3|et Bb4 3 3.5|ti A4 3.5 4|a G4 4 4.25|ra G4 4.25 4.5|ban A4 4.5 5|he Bb4 5 5.5|men A4 5.5 6|gel G4 6 6.5|di F4 6.5 7.5"),
 "V1d": ("Camı indirdin, bir şey diyecektin", "ca G4 .5 1|mı G4 1 1.5|in C5 1.5 2|dir Bb4 2 2.5|din G4 2.5 3.5|bir G4 4 4.5|şey A4 4.5 5|di Bb4 5 5.5|ye C5 5.5 6|cek Bb4 6 6.5|tin A4 6.5 7.5"),
 # Nakarat öncesi (Eb D7, satır başına bir ölçü). Kerem: gerçek bir arkadaşının adıyla değişecek.
 "P1": ("Kerem dürttü: \"Söyle şunu\"", "ke Bb4 0 .5|rem Bb4 .5 1|dürt C5 1 1.5|tü Bb4 1.5 2|söy D5 2 2.5|le C5 2.5 3|şu Bb4 3 3.25|nu C5 3.25 3.75"),
 "P2": ("Ağzımdan bir tek bu çıktı:", "ağ A4 0 .5|zım A4 .5 1|dan Bb4 1 1.5|bir A4 1.5 1.75|tek A4 1.75 2|bu F#4 2 2.5|çık A4 2.5 3|tı D4 3 3.75"),
 # Kıta 2
 "V2a": ("Her şarkının sözünü yanlış bilirdin", "her G4 .5 1|şar G4 1 1.5|kı Bb4 1.5 1.75|nın A4 1.75 2|sö G4 2 2.5|zü G4 2.5 3|nü F4 3 3.5|yan G4 4 4.5|lış A4 4.5 5|bi Bb4 5 5.5|lir A4 5.5 6|din G4 6 7.5"),
 "V2b": ("Müslüm'ü bile gülerek söylerdin", "müs G4 .5 1|lü C5 1 1.5|mü Bb4 1.5 2|bi A4 2 2.5|le G4 2.5 3.5|gü G4 4 4.5|le A4 4.5 5|rek Bb4 5 5.5|söy A4 5.5 6|ler G4 6 6.5|din Eb4 6.5 7.5"),
 "V2c": ("Yarısını uydururdun, ben hepsini ezberledim", "ya Bb4 .5 1|rı A4 1 1.25|sı G4 1.25 1.5|nı G4 1.5 2|uy G4 2 2.5|du A4 2.5 2.75|rur Bb4 2.75 3.25|dun A4 3.25 4|ben A4 4 4.5|hep G4 4.5 4.75|si G4 4.75 5|ni A4 5 5.5|ez Bb4 5.5 6|ber A4 6 6.25|le G4 6.25 6.5|dim F4 6.5 7.5"),
 "V2d": ("Bir beni doğru bildin, o da yanlışmış", "bir G4 .5 1|be C5 1 1.5|ni Bb4 1.5 2|doğ A4 2 2.5|ru G4 2.5 3|bil A4 3 3.5|din G4 3.5 4|o C5 4.5 5|da Bb4 5 5.5|yan A4 5.5 6|lış G4 6 6.5|mış Eb4 6.5 7.5"),
 # Köprü (Cm Gm Ebmaj7 D | Cm Gm Abmaj7 D7): sadece gitar ve ses
 "B1": ("Gitme demedim, diyemedim", "git Eb5 .5 1|me D5 1 1.5|de C5 1.5 2|me Bb4 2 2.5|dim C5 2.5 4|di Bb4 4.5 5|ye A4 5 5.5|me G4 5.5 6|dim G4 6 7.5"),
 "B2": ("Moda'da bar kapanana kadar dans ettim", "mo Bb4 .5 1|da Bb4 1 1.25|da Bb4 1.25 1.5|bar D5 1.5 2|ka C5 2 2.25|pa Bb4 2.25 2.5|na Bb4 2.5 2.75|na A4 2.75 3|ka Bb4 3 3.5|dar C5 3.5 4|dans D5 4 5|et C5 5 5.5|tim A4 5.5 7"),
 "B3": ("Kerem gördü, hiçbir şey demedi", "ke G4 .5 1|rem G4 1 1.5|gör C5 1.5 2|dü Bb4 2 3|hiç G4 3.5 4|bir G4 4 4.25|şey A4 4.25 4.75|de Bb4 4.75 5.25|me A4 5.25 5.75|di G4 5.75 7"),
 "B4": ("Bir beni doğru bildin, o da yanlışmış", "bir C5 .5 1|be Eb5 1 1.5|ni D5 1.5 2|doğ C5 2 2.5|ru C5 2.5 3|bil Bb4 3 3.5|din Ab4 3.5 4|o A4 4.5 5|da Bb4 5 5.5|yan A4 5.5 6|lış F#4 6 6.5|mış D4 6.5 7.75"),
 # Kapanış: tek harf değişir (demiştim -> demiştin), son satır a cappella
 "T1": ("Varınca yaz demiştin", "va D5 0 .5|rın D5 .5 1|ca Eb5 1 1.5|yaz D5 1.5 3|de C5 3.5 4|miş Bb4 4 4.5|tin A4 4.5 6"),
 "T2": ("Ben hâlâ varamadım", "ben Bb4 .5 1|hâ C5 1 1.5|lâ Bb4 1.5 2|va A4 2.5 3|ra Bb4 3 3.5|ma A4 3.5 4|dım G4 4 7"),
}
def parse(spec):
    """Hece "söylenen[yazılan]" olabilir: "bi[bir]", "di[diye]". Rehber vokal ve hece sayısı söyleneni,
    prova sayfası yazılanı kullanır. Konuşmada "bir" -> "bi", "diyecektin" -> "dicektin" diye çıkar;
    melodi ağızdan çıkan heceye yazılır, söz metni doğru yazımla kalır."""
    syl = []
    for tok in spec.split("|"):
        t, n, a, b = tok.split()
        if t == "~": syl[-1]["n"].append((p(n), float(a), float(b))); continue
        y = None
        if "[" in t: t, y = t[:-1].split("[")
        d = {"t": t, "n": [(p(n), float(a), float(b))]}
        if y is not None: d["y"] = y
        syl.append(d)
    return syl
LINES = {k: (txt, parse(spec)) for k, (txt, spec) in L.items()}

# Duyulan akorlar (MIDI ve 808 için) ve gitarda kapo 3 ile tutuşları (Em ailesi: en kolay açık akorlar)
CH = {"Gm":["G3","Bb3","D4","G4"], "Dm7":["D3","F3","A3","C4"], "Cm":["C3","Eb3","G3","C4"], "Eb":["Eb3","G3","Bb3","Eb4"],
      "D7":["D3","F#3","A3","C4"], "D":["D3","F#3","A3","D4"], "F":["F3","A3","C4","F4"],
      "Ebmaj7":["Eb3","G3","Bb3","D4"], "Abmaj7":["Ab2","C3","Eb3","G3"]}
ROOT = {"Gm":"G2","Dm7":"D2","Cm":"C2","Eb":"Eb2","D7":"D2","D":"D2","F":"F2","Ebmaj7":"Eb2","Abmaj7":"Ab2"}
KAPO = 3
SEKIL = {"Gm":"Em","Dm7":"Bm7","Cm":"Am","Eb":"C","D7":"B7","D":"B7","F":"D","Ebmaj7":"Cmaj7","Abmaj7":"Fmaj7"}
VERSE = ["Gm","Dm7","Cm","Cm"] * 2          # BLOK3: minör beşli (Dm7), majör beşli yok
CHOR = ["Gm","F","Eb","D7"] * 2             # Emir Can / Zeynep: Endülüs inişi, majör beşli (D7)
PRE = ["Eb","D7"]
POST = ["Ebmaj7","Dm7","Ebmaj7","D7"]       # BLOK3'ün VImaj7 rengi
BRIDGE = ["Cm","Gm","Ebmaj7","D","Cm","Gm","Abmaj7","D7"]   # sonda bII (Abmaj7): Emir Can rengi
CHL = ["C1","C2","C3","C4"]
# (bölüm, etiket, başlangıç ölçüsü, ölçü sayısı, akorlar (ölçü başına bir), satırlar, davul, satır uzunluğu (vuruş))
# 94 BPM'de bir ölçü 2,55 sn. İlk vokal 0:05, ilk nakarat 0:31, toplam 68 ölçü = 2:54.
SONG = [
 ("intro","Giriş",0,2,["Gm","D7"],[],"none",8),
 ("verse1","Kıta 1",2,8,VERSE,["V1a","V1b","V1c","V1d"],"light",8),
 ("pre1","Nakarat öncesi",10,2,PRE,["P1","P2"],"build",4),
 ("chorus1","Nakarat",12,8,CHOR,CHL,"full",8),
 ("post1","Nakarat sonrası",20,4,POST,["PCa","PCb"],"full",8),
 ("verse2","Kıta 2",24,8,VERSE,["V2a","V2b","V2c","V2d"],"light",8),
 ("pre2","Nakarat öncesi",32,2,PRE,["P1","P2"],"build",4),
 ("chorus2","Nakarat",34,8,CHOR,CHL,"full",8),
 ("post2","Nakarat sonrası",42,4,POST,["PCa","PCb"],"full",8),
 ("bridge","Köprü",46,8,BRIDGE,["B1","B2","B3","B4"],"none",8),
 ("chorus3","Son nakarat",54,8,CHOR,CHL,"full",8),
 ("tag","Kapanış",62,4,["Gm","F","Eb","D7"],["T1","T2"],"light",8),
 ("outro","Çıkış",66,2,["Gm","Gm"],[],"none",8),
]
NBARS = SONG[-1][2] + SONG[-1][3]
# Klarnet: nakarat sonrasının son ölçüsünde (D7) Hicaz cevabı. (vuruş, süre, nota)
KLARNET = [(0, .5, "A5"), (.5, .25, "Bb5"), (.75, .25, "A5"), (1, .5, "G5"), (1.5, .5, "F#5"),
           (2, .5, "Eb5"), (2.5, .5, "F#5"), (3, 1, "D5")]

def ev(track, s, e, note, vel): track.append((s, 1, note, vel)); track.append((e, 0, note, 0))
def hum(v): return max(1, min(127, v + random.randint(-6, 6)))

def drums(t, b, mode, idx, n):
    """GM davul (DAW için kılavuz). 94 BPM düz; hi-hat'ler on altılık (yarım zamanın iki katı hissi)."""
    K, S, CL, HH, OH, CRASH = 36, 38, 39, 42, 46, 49
    hit = lambda note, x, v: ev(t, b + x, b + x + .2, note, hum(v))
    if mode == "none": return
    if mode == "build":                       # nakarat öncesi: kick yok, sadece yükselen trampet
        for x in range(16): hit(S, x * .25, 40 + 4 * x + 30 * (idx == n - 1))
        return
    for x in ([0, 2.5] if mode == "light" else [0, .75, 2.5, 3.25]): hit(K, x, 108)
    hit(S, 2, 96 if mode == "full" else 80); hit(CL, 2, 84 if mode == "full" else 60)
    step = .25 if mode == "full" else .5
    x = 0.0
    while x < 4: hit(HH, x, 72 if x % 1 == 0 else 52); x += step
    if mode == "full" and idx % 2 == 1:
        for x in (3.5, 3.625, 3.75, 3.875): hit(HH, x, 58)
    if idx == 0 and mode == "full": hit(CRASH, 0, 88)

def build():
    total = NBARS
    T = {k: [] for k in ["melodi","akor","bas","davul","riff"]}
    timing = []
    def beat(bar, b=0.0): return bar * 4 + b
    for name, label, s, n, chords, lines, dmode, lb in SONG:
        for i, ch in enumerate(chords):
            vel = 50 if name in ("intro","outro","bridge") else 62
            for nt in CH[ch]: ev(T["akor"], beat(s + i), beat(s + i, 4) - 0.05, p(nt), hum(vel))
            if dmode != "none":
                ev(T["bas"], beat(s + i), beat(s + i, 3.6), p(ROOT[ch]) - 12, hum(100))
        if name.startswith("post"):
            for x, d, nt in KLARNET: ev(T["riff"], beat(s + 3, x), beat(s + 3, x + d) - 0.03, p(nt), hum(88))
        for i, key in enumerate(lines):
            txt, syl = LINES[key]
            out = []
            for sy in syl:
                notes = [(m, beat(s, lb * i + a) * SPB, (beat(s, lb * i + z) - 0.03) * SPB) for m, a, z in sy["n"]]
                for m, a, z in notes: ev(T["melodi"], a / SPB, z / SPB, m, hum(100))
                o = {"t": sy["t"], "n": [[m, round(a, 3), round(z, 3)] for m, a, z in notes]}
                if "y" in sy: o["y"] = sy["y"]
                out.append(o)
            timing.append({"sec": label, "key": key, "text": txt, "syl": out})
        for bar in range(s, s + n): drums(T["davul"], beat(bar), dmode, bar - s, n)
    return T, total, timing

PROG = {"melodi": (0, 68), "akor": (1, 25), "bas": (2, 33), "riff": (3, 71), "davul": (9, 0)}
def to_track(name, evs, chan, prog):
    tr = mido.MidiTrack(); tr.append(mido.MetaMessage("track_name", name=name, time=0))
    if chan != 9: tr.append(mido.Message("program_change", channel=chan, program=prog, time=0))
    last = 0
    for t, on, note, vel in sorted(evs, key=lambda e: (e[0], e[1])):
        tick = int(round(t * TPB)); d = tick - last; last = tick
        tr.append(mido.Message("note_on" if on else "note_off", channel=chan, note=note, velocity=vel if on else 0, time=max(0, d)))
    return tr
def header():
    tr = mido.MidiTrack()
    tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(BPM), time=0))
    tr.append(mido.MetaMessage("time_signature", numerator=4, denominator=4, time=0))
    tr.append(mido.MetaMessage("key_signature", key="Gm", time=0))
    return tr

# ---------- Rehber vokal: hece -> fonem (espeak-ng), nota süresi ve perdesi -> MBROLA .pho ----------
VOWELS = {"a","e","&","i","I","o","u","y","@","@'","2","9"}
_cache = {}
def phonemes(syl):
    if syl not in _cache:
        out = subprocess.run(["espeak-ng", "-v", "mb-tr1", "-q", "--pho", syl], capture_output=True, text=True).stdout
        ph = []
        for ln in out.splitlines():
            parts = ln.split()
            if not parts or parts[0] in ("_", "G"): continue
            # tr1 sesinde "l" kalın (F2 ~1050 Hz), "L" ince (F2 ~1590 Hz); espeak tam tersini
            # bekliyor. Çevirmezsek "ağlaya"daki kalın L yumuşak çıkıyor.
            p0 = parts[0].rstrip("/")
            ph.append(({"&": "e", "l": "L", "L": "l"}.get(p0, p0), int(parts[1])))
        _cache[syl] = ph
    return _cache[syl]

def hz(m, octave=-1): return 440 * 2 ** ((m + 12 * octave - 69) / 12)

def pho_for(timing, octave=-1):
    items = []          # (fonem, başlangıç sn, bitiş sn, perde noktaları [(sn, hz)])
    cursor = 0.0
    for line in timing:
        for sy in line["syl"]:
            ph = phonemes(sy["t"])
            vi = next((i for i, (x, _) in enumerate(ph) if x in VOWELS), None)
            if vi is None: continue
            onset, vowel, coda = ph[:vi], ph[vi][0], ph[vi + 1:]
            ns, ne = sy["n"][0][1], sy["n"][-1][2] - 0.02
            od = [min(max(d, 40), 85) / 1000 for _, d in onset]
            cd = [min(max(d, 40), 80) / 1000 for _, d in coda]
            ostart = max(cursor, ns - sum(od))
            if od and ns - ostart < sum(od):
                k = max(ns - ostart, 0.03 * len(od)) / sum(od); od = [d * k for d in od]
            vstart = ostart + sum(od)
            vend = ne - sum(cd)
            if vend - vstart < 0.06:
                k = max((ne - vstart - 0.06), 0.03 * len(cd)) / max(sum(cd), 1e-6); cd = [d * k for d in cd]; vend = ne - sum(cd)
            if ostart > cursor + 0.001: items.append(("_", cursor, ostart, []))
            f0 = hz(sy["n"][0][0], octave)
            t = ostart
            for (x, _), d in zip(onset, od): items.append((x, t, t + d, [(t, f0), (t + d, f0)])); t += d
            pts = []
            for m, a, z in sy["n"]:
                a2, z2 = max(a, vstart), min(z, vend)
                f = hz(m, octave)
                pts += [(a2 + 0.005, f), (max(a2 + 0.01, z2 - 0.03), f)]
                if z2 - a2 > 0.45:     # uzun notada hafif vibrato
                    s0, k = a2 + 0.4 * (z2 - a2), 0
                    while s0 + k * 0.03 < z2 - 0.03:
                        tt = s0 + k * 0.03
                        pts.append((tt, f * 2 ** (0.3 * math.sin(2 * math.pi * 5.5 * (tt - s0)) / 12))); k += 1
            pts.sort()
            items.append((vowel, vstart, vend, pts))
            t = vend
            fe = hz(sy["n"][-1][0], octave)
            for (x, _), d in zip(coda, cd): items.append((x, t, t + d, [(t, fe), (t + d, fe)])); t += d
            cursor = t
    lines, acc = ["_ 50"], 0.05
    for x, a, b, pts in items:
        ms_a, ms_b = round(a * 1000), round(b * 1000)
        dur = max(ms_b - ms_a, 1)
        spec = []
        for tt, f in pts:
            pos = min(max((tt - a) / max(b - a, 1e-6) * 100, 0), 100)
            spec.append(f"{pos:.0f} {f:.1f}")
        lines.append(f"{x} {dur} " + " ".join(spec))
    lines.append("_ 300")
    return "\n".join(lines) + "\n"

if __name__ == "__main__":
    ROOTDIR = sys.argv[1] if len(sys.argv) > 1 else "."
    TMP = sys.argv[2] if len(sys.argv) > 2 else "/tmp"
    MIDI_DIR = os.path.join(ROOTDIR, "midi")
    os.makedirs(MIDI_DIR, exist_ok=True)
    tag = "orijinal"
    T, total, timing = build()
    full = mido.MidiFile(type=1, ticks_per_beat=TPB); full.tracks.append(header())
    inst = mido.MidiFile(type=1, ticks_per_beat=TPB); inst.tracks.append(header())
    for k, evs in T.items():
        chan, prog = PROG[k]
        full.tracks.append(to_track(k, evs, chan, prog))
        if k != "melodi": inst.tracks.append(to_track(k, evs, chan, prog))
        one = mido.MidiFile(type=1, ticks_per_beat=TPB); one.tracks.append(header()); one.tracks.append(to_track(k, evs, chan, prog))
        one.save(os.path.join(MIDI_DIR, f"{tag}_{k}.mid"))
    full.save(os.path.join(MIDI_DIR, f"{tag}_tum.mid"))
    inst.save(os.path.join(MIDI_DIR, f"{tag}_altyapi.mid"))
    with open(os.path.join(ROOTDIR, f"zamanlama_{tag}.json"), "w", encoding="utf-8") as f:
        json.dump({"bpm": BPM, "ton": "Sol minör (gitarda kapo 3, Em tutuşları)", "surum": tag,
                   "sure": round(total * 4 * SPB, 2), "satirlar": timing}, f, ensure_ascii=False)
    pho = os.path.join(TMP, "vokal_orijinal.pho")
    with open(pho, "w") as f: f.write(pho_for(timing))
    r = subprocess.run(["mbrola", "-e", "/usr/share/mbrola/tr1/tr1", pho, os.path.join(TMP, "vokal_orijinal.wav")], capture_output=True, text=True)
    print(tag, "ölçü:", total, "süre: %.0f sn" % (total * 4 * SPB), "| vokal: " + ("tamam" if r.returncode == 0 else r.stderr[:300]))
