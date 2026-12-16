"""VARINCA YAZ — taslak üretici.

Üretir: MIDI parçaları (orijinal + kulüp), hece zamanlaması (JSON) ve rehber vokal (MBROLA tr1 ile, WAV).
Kullanım: python3 sarki01.py <sarki_klasoru> [gecici_klasor]
Gerekenler: pip install mido; apt install espeak-ng mbrola mbrola-tr1
"""
import sys, os, json, math, random, subprocess
import mido

BPM, TPB = 122, 480
SPB = 60 / BPM
random.seed(7)

NOTE = {"C":0,"C#":1,"D":2,"Eb":3,"E":4,"F":5,"F#":6,"G":7,"Ab":8,"A":9,"Bb":10,"B":11}
def p(n): return 12 * (int(n[-1]) + 1) + NOTE[n[:-1]]

# ---------- Söz + melodi: "hece nota başlangıç bitiş" (vuruş, satır başına 8 vuruş = 2 ölçü); "~" = önceki heceyi uzat ----------
# v3 "VARINCA YAZ". Kurallar: research_notes/Tek şarkı analizi/ (soz_zanaati.md, akis_tempo.md)
L = {
 # Nakarat (Dm - C - Bb - A, son akor Hicaz)
 "C1": ("Varınca yaz demiştim", "va A4 0 .5|rın A4 .5 1|ca Bb4 1 1.5|yaz A4 1.5 3|de G4 3.5 4|miş F4 4 5|tim E4 5 6.5"),
 "C2": ("Hâlâ yazmadın, hiç mi varmadın?", "hâ G4 0 .5|lâ G4 .5 1|yaz A4 1 1.5|ma G4 1.5 2|dın E4 2 3|hiç E4 3.5 4|mi F4 4 4.5|var G4 4.5 5|ma F4 5 5.5|dın E4 5.5 7"),
 "C3": ("Haritada döndün köşeyi", "ha F4 0 .5|ri F4 .5 1|ta F4 1 1.5|da D4 1.5 2|dön Bb4 2 3|dün A4 3 3.5|kö G4 4 4.5|şe F4 4.5 5|yi D4 5 6.5"),
 "C4": ("Yoksa vardın da bana mı yazmadın?", "yok E4 0 .5|sa F4 .5 1|var E4 1 1.5|dın D4 1.5 2|da C#4 2 2.5|ba D4 2.5 3|na E4 3 3.5|mı F4 3.5 4|yaz E4 4 5|ma D4 5 5.5|dın C#4 5.5 6|~ A3 6 7.5"),
 "T4": ("Varınca yaz demiştim, hâlâ yazmadın", "va A3 0 .5|rın D4 .5 1|ca E4 1 1.5|yaz F4 1.5 2.5|de E4 2.5 3|miş D4 3 3.5|tim C#4 3.5 4.5|hâ D4 4.5 5|lâ D4 5 5.5|yaz E4 5.5 6|ma C#4 6 6.5|dın D4 6.5 7.75"),
 # Drop'taki vokal parçası (koro / chop)
 "PCa": ("Varınca yaz", "va A4 0 .25|rın A4 .25 .5|ca Bb4 .5 1|yaz A4 1 2.5"),
 "PCb": ("Varınca yaz", "va F4 0 .25|rın F4 .25 .5|ca G4 .5 1|yaz E4 1 2.5"),
 # Kıta 1 (Dm - Gm - Dm - A)
 "V1a": ("Montunu giydin, daha şarkı bitmemiş", "mon A3 .5 1|tu A3 1 1.25|nu A3 1.25 1.5|giy D4 1.5 2|din D4 2 2.5|da C4 3 3.25|ha C4 3.25 3.5|şar D4 3.5 4|kı E4 4 4.5|bit F4 4.5 5|me E4 5 5.5|miş D4 5.5 6.5"),
 "V1b": ("Her yere geç kalan kız, bu sefer erken", "her Bb3 .5 1|ye Bb3 1 1.25|re Bb3 1.25 1.5|geç D4 1.5 2|ka D4 2 2.5|lan C4 2.5 3|kız Bb3 3 3.5|bu A3 4 4.5|se Bb3 4.5 5|fer D4 5 5.5|er C4 5.5 6|ken Bb3 6 7"),
 "V1c": ("Taksini ben çağırdım", "tak D4 .5 1|si F4 1 1.5|ni E4 1.5 2|ben D4 2 3|ça A3 3.5 4|ğır C4 4 4.5|dım D4 4.5 6"),
 "V1d": ("Kapıyı da ben açtım, of", "ka E4 .5 1|pı E4 1 1.5|yı F4 1.5 2|da E4 2 2.5|ben D4 2.5 3|aç C#4 3 3.5|tım D4 3.5 4.5|of A3 5 7"),
 # Kıta 2
 "V2a": ("Plakasını ezberledim, ne gerek varsa", "pla A3 .5 .75|ka A3 .75 1|sı A3 1 1.25|nı C4 1.25 1.5|ez D4 1.5 2|ber D4 2 2.5|le C4 2.5 3|dim D4 3 3.5|ne E4 4 4.5|ge F4 4.5 5|rek E4 5 5.5|var D4 5.5 6|sa D4 6 7"),
 "V2b": ("Parasını bile ben ödedim", "pa Bb3 .5 .75|ra Bb3 .75 1|sı Bb3 1 1.25|nı D4 1.25 1.5|bi D4 1.5 2|le C4 2 2.5|ben Bb3 2.5 3.5|ö D4 4 4.5|de C4 4.5 5|dim Bb3 5 6.5"),
 "V2c": ("Her şarkının sözünü yanlış bilirdin", "her A3 .5 1|şar D4 1 1.5|kı D4 1.5 2|nın C4 2 2.5|sö D4 2.5 3|zü E4 3 3.5|nü F4 3.5 4|yan E4 4 4.5|lış D4 4.5 5|bi C4 5 5.5|lir D4 5.5 6|din D4 6 7"),
 "V2d": ("Bi' beni doğru bildin, o da yanlışmış", "bi E4 .5 1|be F4 1 1.5|ni E4 1.5 2|doğ F4 2 2.5|ru E4 2.5 3|bil D4 3 3.5|din C#4 3.5 4|o E4 4.5 5|da D4 5 5.5|yan C#4 5.5 6|lış Bb3 6 6.5|mış A3 6.5 7.75"),
 # Nakarat öncesi (Bb - A)
 "P1": ("Kanka dedi: \"Oğlum, sen niye çağırdın?\"", "kan D4 .5 1|ka D4 1 1.5|de F4 1.5 2|di F4 2 2.5|oğ G4 3 3.5|lum F4 3.5 4|sen F4 4 4.5|ni G4 4.5 5|ye A4 5 5.5|ça G4 5.5 6|ğır F4 6 6.5|dın G4 6.5 7.5"),
 "P2": ("Bilmiyom ya, beyefendilik işte", "bil A4 .5 1|mi G4 1 1.5|yom F4 1.5 2.5|ya E4 2.5 3|be E4 3.5 4|ye F4 4 4.25|fen E4 4.25 4.5|di D4 4.5 5|lik C#4 5 5.5|iş D4 5.5 6|te E4 6 7.5"),
 "P3": ("Hep böyle yaparım, son anda susarım", "hep D4 .5 1|böy D4 1 1.5|le F4 1.5 2|ya F4 2 2.5|pa G4 2.5 3|rım F4 3 4|son D4 4 4.5|an F4 4.5 5|da G4 5 5.5|su A4 5.5 6|sa G4 6 6.5|rım F4 6.5 7.5"),
 "P4": ("Ağzımdan bi' tek bu çıktı:", "ağ E4 .5 1.25|zım E4 1.25 1.5|dan F4 1.5 2|bi E4 2 2.5|tek D4 2.5 3|bu C#4 3 3.5|çık D4 3.5 4|tı E4 4 6"),
 # Köprü (Gm - Dm - Bb - A)
 "B1": ("Gitme demedim, diyemedim", "git D4 .5 1|me D4 1 1.5|de G4 1.5 2|me A4 2 2.5|dim Bb4 2.5 4|di A4 4.5 5|ye G4 5 5.5|me F4 5.5 6|dim G4 6 7.5"),
 "B2": ("Beyefendi oldum da ne oldu?", "be F4 .5 1|ye F4 1 1.5|fen E4 1.5 2|di F4 2 2.5|ol A4 2.5 3|dum A4 3 3.5|da G4 3.5 4|ne F4 4 4.5|ol E4 4.5 5|du D4 5 7"),
 "B3": ("Mekân kapanana kadar dans ettim", "me D4 .5 1|kân F4 1 1.5|ka F4 1.5 2|pa F4 2 2.5|na G4 2.5 3|na F4 3 3.5|ka F4 3.5 4|dar D4 4 4.5|dans Bb4 4.5 5.5|et A4 5.5 6|tim G4 6 7.5"),
 "B4": ("Işıklar yanınca herkes gördü", "ı E4 .5 1|şık F4 1 1.5|lar E4 1.5 2|ya D4 2 2.5|nın C#4 2.5 3|ca D4 3 3.5|her E4 4 4.5|kes F4 4.5 5|gör E4 5 6|dü C#4 6 6.5|~ A3 6.5 7.75"),
}
def parse(spec):
    syl = []
    for tok in spec.split("|"):
        t, n, a, b = tok.split()
        if t == "~": syl[-1]["n"].append((p(n), float(a), float(b)))
        else: syl.append({"t": t, "n": [(p(n), float(a), float(b))]})
    return syl
LINES = {k: (txt, parse(spec)) for k, (txt, spec) in L.items()}

CH = {"Dm":["D3","F3","A3","D4"], "C":["C3","E3","G3","C4"], "Bb":["Bb2","D3","F3","Bb3"],
      "A":["A2","C#3","E3","A3"], "Gm":["G2","Bb2","D3","G3"]}
ROOT = {"Dm":"D2","C":"C2","Bb":"Bb1","A":"A1","Gm":"G1"}
RIFF = {
 "Dm":["A4","Bb4","A4","G4","F4","E4","F4","D4",None,"D4","E4","F4","G4","F4","E4","D4"],
 "C": ["G4","A4","G4","F4","E4","D4","E4","C4",None,"C4","D4","E4","F4","E4","D4","C4"],
 "Bb":["F4","G4","F4","E4","D4","C4","D4","Bb3",None,"Bb3","C4","D4","F4","E4","D4","C4"],
 "A": ["A4","Bb4","A4","G4","F4","E4","F4","E4",None,"D4","C#4","Bb3","C#4","Bb3","A3","A3"],
 "Gm":["G4","A4","G4","F4","D4","C4","D4","Bb3",None,"Bb3","C4","D4","F4","E4","D4","C4"],
}
VERSE, CHOR = ["Dm","Gm","Dm","A"], ["Dm","C","Bb","A"]
CHL = ["C1","C2","C3","C4"]
# (bölüm, etiket, başlangıç ölçüsü, ölçü, akorlar, satırlar, davul, riff)
# Yapı akis_tempo.md'ye göre: ilk vokal ~0:08, ilk nakarat ~0:31, en uzun enstrümantal boşluk 4 ölçü, toplam ~2:45
SONG = [
 ("intro","Giriş",0,4,["Dm","A"],[],"none",True),
 ("verse1","Kıta 1",4,8,VERSE,["V1a","V1b","V1c","V1d"],"light",False),
 ("pre1","Nakarat öncesi",12,4,["Bb","A"],["P1","P2"],"build",False),
 ("chorus1","Nakarat",16,8,CHOR,CHL,"full",False),
 ("post1","Drop",24,4,["Dm","C"],["PCa","PCb"],"full",True),
 ("verse2","Kıta 2",28,8,VERSE,["V2a","V2b","V2c","V2d"],"light",False),
 ("pre2","Nakarat öncesi",36,8,["Bb","A","Bb","A"],["P1","P2","P3","P4"],"build",False),
 ("chorus2","Nakarat",44,8,CHOR,CHL,"full",False),
 ("post2","Drop",52,4,["Dm","C"],["PCa","PCb"],"full",True),
 ("bridge","Köprü",56,8,["Gm","Dm","Bb","A"],["B1","B2","B3","B4"],"break",False),
 ("chorus3","Son nakarat",64,8,CHOR,CHL,"full",False),
 ("tag","Kapanış",72,8,CHOR,["C1","C2","C3","T4"],"full",True),
 ("outro","Çıkış",80,4,["Dm","Dm"],[],"none",True),
]
NBARS = SONG[-1][2] + SONG[-1][3]

def ev(track, s, e, note, vel): track.append((s, 1, note, vel)); track.append((e, 0, note, 0))
def hum(v): return max(1, min(127, v + random.randint(-6, 6)))

def drums(t, b, mode, club, idx, n):
    K, S, CL, HH, OH, SH, RIM, CHI, CHO_, CLO, CRASH = 36, 38, 39, 42, 46, 70, 37, 62, 63, 64, 49
    hit = lambda note, x, v: ev(t, b + x, b + x + .2, note, hum(v))
    last = idx == n - 1
    if mode == "none": return
    if club:
        if mode == "break":
            for x in range(16): hit(SH, x * .25, 50 if x % 2 else 64)
            if last:
                for x in range(16): hit(S, x * .25, 40 + x * 5)
            return
        for x in range(4): hit(K, x, 112)
        for x in (1, 3): hit(RIM if mode == "light" else CL, x, 88)
        for x in (.5, 1.5, 2.5, 3.5): hit(HH, x, 78)
        for x in range(16): hit(SH, x * .25, 46 if x % 2 else 60)
        if mode != "light":
            for x, nt in ((.75, CHO_), (1.5, CHI), (2.25, CLO), (2.75, CHO_), (3.5, CHI)): hit(nt, x, 80)
        if idx % 2 == 1: hit(OH, 3.5, 70)
        if mode == "build" and idx >= n - 2:
            for x in range(16): hit(S, x * .25, 45 + x * 4)
        if idx == 0 and mode == "full": hit(CRASH, 0, 90)
        return
    if mode == "break":
        if idx >= n // 2: hit(K, 0, 90)
        if last:
            for x in range(16): hit(S, x * .25, 40 + x * 5)
        return
    for x in ([0, 2.75] if mode == "light" else [0, .75, 2.75, 3.5]): hit(K, x, 110)
    hit(S, 2, 100)
    if mode != "light": hit(CL, 2, 90)
    step = .25 if (mode == "build" and idx >= n - 2) else .5
    x = 0.0
    while x < 4: hit(HH, x, 70 if x % 1 == 0 else 55); x += step
    if mode != "light":
        for x, nt in ((0, CLO), (.5, CHI), (1.5, CHI), (2, CLO), (3, CHI), (3.25, CHI)): hit(nt, x, 85)
    if idx % 4 == 3 and mode == "full":
        for x in (3.5, 3.625, 3.75, 3.875): hit(HH, x, 60)
    if mode == "build" and last:
        for x in range(8): hit(S, 2 + x * .25, 50 + x * 8)
    if idx == 0 and mode == "full": hit(CRASH, 0, 90)

def build(club):
    off = 16 if club else 0
    total = NBARS + (32 if club else 0)
    T = {k: [] for k in ["melodi","akor","bas","davul","riff"]}
    timing = []
    def beat(bar, b=0.0): return (bar + off) * 4 + b
    for name, label, s, n, chords, lines, dmode, riff in SONG:
        for i, ch in enumerate(chords):
            b0 = s + 2 * i
            vel = 52 if name in ("intro","outro","bridge") else 64
            for nt in CH[ch]: ev(T["akor"], beat(b0), beat(b0, 8) - 0.05, p(nt), hum(vel))
            if dmode != "none" and not (name == "bridge" and i < 2):
                r = p(ROOT[ch])
                for bb in (0, 1):
                    if club and dmode != "break":
                        for st, du, iv in ((.5,.45,0),(1.5,.45,0),(2.5,.45,0),(3.25,.2,7),(3.5,.45,12)):
                            ev(T["bas"], beat(b0 + bb, st), beat(b0 + bb, st + du), r + iv, hum(96))
                    elif not club:
                        ev(T["bas"], beat(b0 + bb), beat(b0 + bb, 3.6), r, hum(100))
            if riff:
                rv = 70 if name in ("intro","tag") else 92
                for k, nt in enumerate(RIFF[ch]):
                    if nt: ev(T["riff"], beat(b0, k * .5), beat(b0, k * .5 + .45), p(nt), hum(rv))
        for i, key in enumerate(lines):
            txt, syl = LINES[key]
            lb = s + 2 * i
            out = []
            for sy in syl:
                notes = [(m, beat(lb, a) * SPB, (beat(lb, z) - 0.03) * SPB) for m, a, z in sy["n"]]
                for m, a, z in notes: ev(T["melodi"], a / SPB, z / SPB, m, hum(100))
                out.append({"t": sy["t"], "n": [[m, round(a, 3), round(z, 3)] for m, a, z in notes]})
            timing.append({"sec": label, "key": key, "text": txt, "syl": out})
        for bar in range(s, s + n): drums(T["davul"], beat(bar), dmode, club, bar - s, n)
    if club:
        for bar in list(range(0, 16)) + list(range(NBARS + 16, NBARS + 32)):
            drums(T["davul"], bar * 4, "full", True, bar % 16, 16)
        for bar in range(8, 16, 2):
            for k, nt in enumerate(RIFF["Dm"] if (bar // 2) % 2 == 0 else RIFF["A"]):
                if nt: ev(T["riff"], bar * 4 + k * .5, bar * 4 + k * .5 + .45, p(nt), hum(60))
    return T, total, timing

PROG = {"melodi": (0, 68), "akor": (1, 48), "bas": (2, 38), "riff": (3, 106), "davul": (9, 0)}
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
    tr.append(mido.MetaMessage("key_signature", key="Dm", time=0))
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
    for club in (False, True):
        tag = "kulup" if club else "orijinal"
        T, total, timing = build(club)
        progs = dict(PROG)
        if club: progs["akor"] = (1, 89)
        full = mido.MidiFile(type=1, ticks_per_beat=TPB); full.tracks.append(header())
        inst = mido.MidiFile(type=1, ticks_per_beat=TPB); inst.tracks.append(header())
        for k, evs in T.items():
            chan, prog = progs[k]
            full.tracks.append(to_track(k, evs, chan, prog))
            if k != "melodi": inst.tracks.append(to_track(k, evs, chan, prog))
            one = mido.MidiFile(type=1, ticks_per_beat=TPB); one.tracks.append(header()); one.tracks.append(to_track(k, evs, chan, prog))
            one.save(os.path.join(MIDI_DIR, f"{tag}_{k}.mid"))
        full.save(os.path.join(MIDI_DIR, f"{tag}_tum.mid"))
        inst.save(os.path.join(MIDI_DIR, f"{tag}_altyapi.mid"))
        with open(os.path.join(ROOTDIR, f"zamanlama_{tag}.json"), "w", encoding="utf-8") as f:
            json.dump({"bpm": BPM, "surum": tag, "sure": round(total * 4 * SPB, 2), "satirlar": timing}, f, ensure_ascii=False)
        msg = ""
        if not club:   # kulüp versiyonu aynı vokali 16 ölçü (≈31,48 sn) gecikmeyle kullanır
            pho = os.path.join(TMP, "vokal_orijinal.pho")
            with open(pho, "w") as f: f.write(pho_for(timing))
            r = subprocess.run(["mbrola", "-e", "/usr/share/mbrola/tr1/tr1", pho, os.path.join(TMP, "vokal_orijinal.wav")], capture_output=True, text=True)
            msg = "| vokal: " + ("tamam" if r.returncode == 0 else r.stderr[:300])
        print(tag, "ölçü:", total, "süre: %.0f sn" % (total * 4 * SPB), msg)
