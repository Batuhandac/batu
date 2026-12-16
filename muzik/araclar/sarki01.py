"""HERKESİN BİR GİDENİ VAR — taslak üretici.

Üretir: MIDI parçaları (orijinal + kulüp), hece zamanlaması (JSON) ve rehber vokal (MBROLA tr1 ile, WAV).
Kullanım: python3 sarki01.py <sarki_klasoru> [gecici_klasor]
Gerekenler: pip install mido; apt install espeak-ng mbrola mbrola-tr1
"""
import sys, os, json, math, random, subprocess
import mido

BPM, TPB = 122, 480
SPB = 60 / BPM
ROOTDIR = sys.argv[1] if len(sys.argv) > 1 else "."
TMP = sys.argv[2] if len(sys.argv) > 2 else "/tmp"
MIDI_DIR = os.path.join(ROOTDIR, "midi")
os.makedirs(MIDI_DIR, exist_ok=True)
random.seed(7)

NOTE = {"C":0,"C#":1,"D":2,"Eb":3,"E":4,"F":5,"F#":6,"G":7,"Ab":8,"A":9,"Bb":10,"B":11}
def p(n): return 12 * (int(n[-1]) + 1) + NOTE[n[:-1]]

# ---------- Söz + melodi: "hece nota başlangıç bitiş" (vuruş, satır başına 8 vuruş); "~" = önceki heceyi uzat ----------
L = {
 "C1": ("Ağlaya ağlaya dans ediyorum", "ağ D4 0 .5|la E4 .5 1|ya F4 1 2|ağ E4 2 2.5|la F4 2.5 3|ya G4 3 4|dans A4 4 5.5|e G4 5.5 6|di F4 6 6.5|yo E4 6.5 7|rum D4 7 7.75"),
 "C2": ("Gözümde yaş, elimde telefon var", "gö E4 0 .5|züm F4 .5 1|de E4 1 1.5|yaş C4 1.5 3|e D4 3 3.5|lim E4 3.5 4|de F4 4 4.5|te G4 4.5 5|le F4 5 5.5|fon G4 5.5 6.5|var E4 6.5 7.75"),
 "C4": ("Bu pistte herkesin bir gideni var", "bu A4 0 .5|pist Bb4 .5 1|te A4 1 1.5|her G4 1.5 2|ke F4 2 2.5|sin E4 2.5 3.5|bir F4 3.5 4|gi E4 4 4.5|de D4 4.5 5|ni C#4 5 5.5|var Bb3 5.5 6|~ A3 6 7.75"),
 "V1a": ("Son görülmen gece üç kırk iki", "son A3 .5 1|gö A3 1 1.5|rül D4 1.5 2|men D4 2 3|ge C4 3 3.5|ce D4 3.5 4|üç E4 4 4.5|kırk F4 4.5 5|i E4 5 5.5|ki D4 5.5 7"),
 "V1b": ("Uyuyamadım, sen uyudun belki", "u Bb3 .5 1|yu Bb3 1 1.5|ya D4 1.5 2|ma D4 2 2.5|dım C4 2.5 3.5|sen Bb3 3.5 4|u A3 4 4.5|yu Bb3 4.5 5|dun D4 5 5.5|bel C4 5.5 6|ki A3 6 7.5"),
 "V1c": ("Numaranı sildim, ezberimde hâlâ", "nu A3 .5 1|ma A3 1 1.5|ra D4 1.5 2|nı D4 2 2.5|sil F4 2.5 3|dim E4 3 4|ez D4 4 4.5|be E4 4.5 5|rim F4 5 5.5|de E4 5.5 6|hâ D4 6 6.5|lâ D4 6.5 7.5"),
 "V1d": ("Parmaklarım unutmaz ki", "par E4 .5 1|mak F4 1 1.5|la E4 1.5 2|rım D4 2 3|u C#4 3 3.5|nut Bb3 3.5 4|maz C#4 4 5|ki A3 5 7.5"),
 "V2a": ("Annem \"unut\" diyor, kolay mı?", "an A3 .5 1|nem A3 1 1.5|u D4 1.5 2|nut D4 2 3|di C4 3 3.5|yor D4 3.5 4|ko E4 4 4.5|lay F4 4.5 5.5|mı D4 5.5 7"),
 "V2b": ("Bir ömür verdim sana, az mı?", "bir Bb3 .5 1|ö Bb3 1 1.5|mür D4 1.5 2|ver D4 2 2.5|dim C4 2.5 3.5|sa Bb3 3.5 4|na A3 4 4.5|az C4 4.5 5.5|mı A3 5.5 7"),
 "V2c": ("Fotoğraflarda hâlâ gülüyoruz", "fo A3 .5 1|toğ A3 1 1.5|raf D4 1.5 2|lar D4 2 2.5|da F4 2.5 3|hâ E4 3 3.5|lâ E4 3.5 4|gü D4 4 4.5|lü E4 4.5 5|yo F4 5 5.5|ruz D4 5.5 7"),
 "V2d": ("Bu kader bana biraz fazla mı?", "bu E4 .5 1|ka F4 1 1.5|der E4 1.5 2.5|ba D4 2.5 3|na D4 3 3.5|bi C#4 3.5 4|raz Bb3 4 4.5|faz C#4 4.5 5|la Bb3 5 5.5|mı A3 5.5 7.5"),
 "P1": ("Herkes \"geçer\" diyor, geçmiyor", "her D4 .5 1|kes D4 1 1.5|ge F4 1.5 2|çer F4 2 2.5|di E4 2.5 3|yor D4 3 4|geç F4 4.5 5|mi G4 5 5.5|yor F4 5.5 7"),
 "P2": ("Işıklar sönse de bitmiyor", "ı E4 .5 1|şık E4 1 1.5|lar G4 1.5 2|sön G4 2 2.5|se F4 2.5 3|de E4 3 4|bit F4 4.5 5|mi G4 5 5.5|yor E4 5.5 7"),
 "P3": ("DJ, bir şarkı çal ama bizden olmasın", "di F4 .5 .75|cey F4 .75 1|bir F4 1 1.5|şar A4 1.5 2|kı G4 2 2.5|çal F4 2.5 3.5|a F4 4 4.5|ma E4 4.5 5|biz D4 5 5.5|den E4 5.5 6|ol F4 6 6.5|ma E4 6.5 7|sın D4 7 7.75"),
 "P4": ("Kalbim bu gece kimseyi duymasın", "kal E4 .5 1|bim E4 1 1.5|bu F4 1.5 2|ge G4 2 2.5|ce A4 2.5 3.5|kim A4 3.5 4|se Bb4 4 4.5|yi A4 4.5 5|duy G4 5 5.5|ma F4 5.5 6|sın E4 6 7"),
 "B1": ("Gitme demedim, diyemedim", "git D4 .5 1|me D4 1 1.5|de G4 1.5 2|me A4 2 2.5|dim Bb4 2.5 4|di A4 4.5 5|ye G4 5 5.5|me F4 5.5 6|dim G4 6 7.5"),
 "B2": ("Gururdan öte bir şey bilemedim", "gu F4 .5 1|rur F4 1 1.5|dan E4 1.5 2|ö F4 2 2.5|te A4 2.5 3|bir G4 3 3.5|şey F4 3.5 4.5|bi E4 4.5 5|le F4 5 5.5|me E4 5.5 6|dim D4 6 7.5"),
 "B3": ("Şimdi bu gece son kez anla", "şim D4 .5 1|di F4 1 1.5|bu A4 1.5 2|ge A4 2 2.5|ce Bb4 2.5 3.5|son A4 3.5 4|kez G4 4 4.5|an F4 4.5 5.5|la G4 5.5 7"),
 "B4": ("Ben seni ağlaya ağlaya sevdim", "ben A4 .5 1|se Bb4 1 1.5|ni A4 1.5 2|ağ G4 2 2.5|la F4 2.5 3|ya E4 3 3.5|ağ F4 3.5 4|la E4 4 4.5|ya D4 4.5 5|sev C#4 5 6|dim A3 6 7.75"),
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
VERSE, PRE, CHOR = ["Dm","Gm","Dm","A"], ["Bb","C","Dm","A"], ["Dm","C","Bb","A"]
CHL = ["C1","C2","C1","C4"]
# (bölüm, etiket, başlangıç ölçüsü, ölçü, akorlar, satırlar, davul, riff)
SONG = [
 ("intro","Giriş",0,4,["Dm","C"],["C1","C2"],"none",True),
 ("verse1","Kıta 1",4,8,VERSE,["V1a","V1b","V1c","V1d"],"light",False),
 ("pre1","Nakarat öncesi",12,8,PRE,["P1","P2","P3","P4"],"build",False),
 ("chorus1","Nakarat",20,8,CHOR,CHL,"full",False),
 ("post1","Drop",28,8,CHOR,[],"full",True),
 ("verse2","Kıta 2",36,8,VERSE,["V2a","V2b","V2c","V2d"],"light",False),
 ("pre2","Nakarat öncesi",44,8,PRE,["P1","P2","P3","P4"],"build",False),
 ("chorus2","Nakarat",52,8,CHOR,CHL,"full",False),
 ("bridge","Köprü",60,8,["Gm","Dm","Bb","A"],["B1","B2","B3","B4"],"break",False),
 ("chorus3","Son nakarat",68,8,CHOR,CHL,"full",False),
 ("tag","Kapanış",76,8,["Bb","A","Bb","A"],["C1","C4","C1","C4"],"full",True),
 ("outro","Çıkış",84,4,["Dm","Dm"],[],"none",True),
]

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
    total = 88 + (32 if club else 0)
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
        for bar in list(range(0, 16)) + list(range(88, 104)):
            drums(T["davul"], bar * 4 + (64 if bar >= 88 else 0), "full", True, bar % 16, 16)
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
