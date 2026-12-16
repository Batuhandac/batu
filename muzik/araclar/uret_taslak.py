"""Sarki 01 taslagi: MIDI parcalari (orijinal + kulup) ve onizleme icin birlesik dosyalar uretir.
Kullanim: python3 uret_taslak.py <cikis_klasoru>
"""
import sys, os, random
import mido

BPM, TPB = 122, 480
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
random.seed(7)

NOTE = {"C":0,"C#":1,"D":2,"Eb":3,"E":4,"F":5,"F#":6,"G":7,"Ab":8,"A":9,"Bb":10,"B":11}
def p(n):
    name, octv = n[:-1], int(n[-1])
    return 12 * (octv + 1) + NOTE[name]

# --- Akorlar (pad) ve bas kokleri ---
CH = {"Dm":["D3","F3","A3","D4"], "C":["C3","E3","G3","C4"], "Bb":["Bb2","D3","F3","Bb3"],
      "A":["A2","C#3","E3","A3"], "Gm":["G2","Bb2","D3","G3"]}
ROOT = {"Dm":"D2","C":"C2","Bb":"Bb1","A":"A1","Gm":"G1"}

# --- Vokal rehber melodisi: (nota, baslangic vurusu, bitis vurusu), her satir 2 olcu = 8 vurus ---
V = [
 [("A3",.5,1),("A3",1,1.5),("D4",1.5,2),("D4",2,3),("C4",3,3.5),("D4",3.5,4),("E4",4,4.5),("F4",4.5,5),("E4",5,5.5),("D4",5.5,7)],
 [("Bb3",.5,1),("Bb3",1,1.5),("D4",1.5,2),("D4",2,2.5),("C4",2.5,3.5),("Bb3",3.5,4),("A3",4,4.5),("Bb3",4.5,5),("D4",5,5.5),("C4",5.5,6),("A3",6,7.5)],
 [("A3",.5,1),("A3",1,1.5),("D4",1.5,2),("D4",2,2.5),("F4",2.5,3),("E4",3,4),("D4",4,4.5),("E4",4.5,5),("F4",5,5.5),("E4",5.5,6),("D4",6,6.5),("D4",6.5,7.5)],
 [("E4",.5,1),("F4",1,2),("E4",2,3),("D4",3,3.5),("C#4",3.5,4),("Bb3",4,4.5),("C#4",4.5,5),("A3",5,7.5)],
]
P = [
 [("D4",.5,1),("D4",1,1.5),("F4",1.5,2),("F4",2,2.5),("E4",2.5,3),("D4",3,4),("F4",4.5,5),("G4",5,5.5),("F4",5.5,7)],
 [("E4",.5,1),("E4",1,1.5),("G4",1.5,2),("G4",2,2.5),("F4",2.5,3),("E4",3,4),("F4",4.5,5),("G4",5,5.5),("E4",5.5,7)],
 [("F4",.5,.75),("F4",.75,1),("F4",1,1.5),("A4",1.5,2),("G4",2,2.5),("F4",2.5,3.5),("F4",4,4.5),("E4",4.5,5),("D4",5,5.5),("E4",5.5,6),("F4",6,6.5),("E4",6.5,7),("D4",7,7.75)],
 [("E4",.5,1),("E4",1,1.5),("F4",1.5,2),("G4",2,2.5),("A4",2.5,3.5),("A4",3.5,4),("Bb4",4,4.5),("A4",4.5,5),("G4",5,5.5),("F4",5.5,6),("E4",6,7)],
]
C1 = [("D4",0,.5),("E4",.5,1),("F4",1,2),("E4",2,2.5),("F4",2.5,3),("G4",3,4),("A4",4,5.5),("G4",5.5,6),("F4",6,6.5),("E4",6.5,7),("D4",7,7.75)]
C2 = [("E4",0,.5),("F4",.5,1),("E4",1,1.5),("C4",1.5,3),("D4",3,3.5),("E4",3.5,4),("F4",4,4.5),("G4",4.5,5),("F4",5,5.5),("G4",5.5,6.5),("E4",6.5,7.75)]
C4 = [("A4",0,.5),("Bb4",.5,1),("A4",1,1.5),("G4",1.5,2),("F4",2,2.5),("E4",2.5,3.5),("F4",3.5,4),("E4",4,4.5),("D4",4.5,5),("C#4",5,5.5),("Bb3",5.5,6),("A3",6,7.75)]
CHO = [C1, C2, C1, C4]
B = [
 [("D4",.5,1),("D4",1,1.5),("G4",1.5,2),("A4",2,2.5),("Bb4",2.5,4),("A4",4.5,5),("G4",5,5.5),("F4",5.5,6),("G4",6,7.5)],
 [("F4",.5,1),("F4",1,1.5),("E4",1.5,2),("F4",2,2.5),("A4",2.5,3),("G4",3,3.5),("F4",3.5,4.5),("E4",4.5,5),("F4",5,5.5),("E4",5.5,6),("D4",6,7.5)],
 [("D4",.5,1),("F4",1,1.5),("A4",1.5,2),("A4",2,2.5),("Bb4",2.5,3.5),("A4",3.5,4),("G4",4,4.5),("F4",4.5,5.5),("G4",5.5,7)],
 [("A4",.5,1),("Bb4",1,1.5),("A4",1.5,2),("G4",2,2.5),("F4",2.5,3),("E4",3,3.5),("F4",3.5,4),("E4",4,4.5),("D4",4.5,5),("C#4",5,6),("A3",6,7.75)],
]

# --- Baglama/saz riff'i: akor basina 2 olcu, 16 sekizlik; None = sus ---
RIFF = {
 "Dm":["A4","Bb4","A4","G4","F4","E4","F4","D4",None,"D4","E4","F4","G4","F4","E4","D4"],
 "C": ["G4","A4","G4","F4","E4","D4","E4","C4",None,"C4","D4","E4","F4","E4","D4","C4"],
 "Bb":["F4","G4","F4","E4","D4","C4","D4","Bb3",None,"Bb3","C4","D4","F4","E4","D4","C4"],
 "A": ["A4","Bb4","A4","G4","F4","E4","F4","E4",None,"D4","C#4","Bb3","C#4","Bb3","A3","A3"],
 "Gm":["G4","A4","G4","F4","D4","C4","D4","Bb3",None,"Bb3","C4","D4","F4","E4","D4","C4"],
}

VERSE, PRE, CHOR = ["Dm","Gm","Dm","A"], ["Bb","C","Dm","A"], ["Dm","C","Bb","A"]
# (ad, baslangic olcusu, olcu sayisi, akorlar, melodi satirlari, davul modu, riff)
SONG = [
 ("intro", 0, 4, ["Dm","C"], [C1, C2], "none", True),
 ("verse1", 4, 8, VERSE, V, "light", False),
 ("pre1", 12, 8, PRE, P, "build", False),
 ("chorus1", 20, 8, CHOR, CHO, "full", False),
 ("post1", 28, 8, CHOR, [], "full", True),
 ("verse2", 36, 8, VERSE, V, "light", False),
 ("pre2", 44, 8, PRE, P, "build", False),
 ("chorus2", 52, 8, CHOR, CHO, "full", False),
 ("bridge", 60, 8, ["Gm","Dm","Bb","A"], B, "break", False),
 ("chorus3", 68, 8, CHOR, CHO, "full", False),
 ("tag", 76, 8, ["Bb","A","Bb","A"], [C1, C4, C1, C4], "full", True),
 ("outro", 84, 4, ["Dm","Dm"], [], "none", True),
]

def ev(track, start, end, note, vel):
    track.append((start, 1, note, vel)); track.append((end, 0, note, 0))

def hum(v): return max(1, min(127, v + random.randint(-6, 6)))

def build(club):
    off = 16 if club else 0            # kulup versiyonuna 16 olculuk DJ girisi
    total = 88 + (32 if club else 0)
    T = {k: [] for k in ["melodi","akor","bas","davul","riff"]}
    def beat(bar, b=0.0): return (bar + off) * 4 + b
    for name, s, n, chords, lines, dmode, riff in SONG:
        for i, ch in enumerate(chords):
            b0 = s + 2 * i
            vel = 52 if name in ("intro","outro","bridge") else 64
            for nt in CH[ch]:
                ev(T["akor"], beat(b0), beat(b0, 8) - 0.05, p(nt), hum(vel))
            if dmode not in ("none",) and not (name == "bridge" and i < 2):
                r = p(ROOT[ch])
                if club and dmode != "break":
                    for bb in (0, 1):
                        for st, du, iv in ((.5,.45,0),(1.5,.45,0),(2.5,.45,0),(3.25,.2,7),(3.5,.45,12)):
                            ev(T["bas"], beat(b0 + bb, st), beat(b0 + bb, st + du), r + iv, hum(96))
                elif not club:
                    for bb in (0, 1):
                        ev(T["bas"], beat(b0 + bb), beat(b0 + bb, 3.6), r, hum(100))
            if riff:
                seq = RIFF[ch]
                rv = 70 if name in ("intro","tag") else 92
                for k, nt in enumerate(seq):
                    if nt: ev(T["riff"], beat(b0, k * .5), beat(b0, k * .5 + .45), p(nt), hum(rv))
        for i, line in enumerate(lines):
            for nt, a, z in line:
                ev(T["melodi"], beat(s + 2 * i, a), beat(s + 2 * i, z) - 0.03, p(nt), hum(100))
        for bar in range(s, s + n):
            drums(T["davul"], beat(bar), dmode, club, bar - s, n)
    if club:
        for bar in list(range(0, 16)) + list(range(88, 104)):
            drums(T["davul"], bar * 4 + (16 * 4 if bar >= 88 else 0), "full", True, bar % 16, 16)
        for bar in range(8, 16, 2):
            for k, nt in enumerate(RIFF["Dm"] if (bar // 2) % 2 == 0 else RIFF["A"]):
                if nt: ev(T["riff"], bar * 4 + k * .5, bar * 4 + k * .5 + .45, p(nt), hum(60))
    return T, total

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
    kicks = [0, 2.75] if mode == "light" else [0, .75, 2.75, 3.5]
    for x in kicks: hit(K, x, 110)
    hit(S, 2, 100); hit(CL, 2, 90 if mode != "light" else 0)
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

PROG = {"melodi": (0, 68), "akor": (1, 48), "bas": (2, 38), "riff": (3, 106), "davul": (9, 0)}
PROG_CLUB = {"akor": (1, 89)}

def to_track(name, evs, chan, prog):
    tr = mido.MidiTrack(); tr.append(mido.MetaMessage("track_name", name=name, time=0))
    if chan != 9: tr.append(mido.Message("program_change", channel=chan, program=prog, time=0))
    evs = sorted(evs, key=lambda e: (e[0], e[1]))
    last = 0
    for t, on, note, vel in evs:
        tick = int(round(t * TPB)); d = tick - last; last = tick
        tr.append(mido.Message("note_on" if on else "note_off", channel=chan, note=note, velocity=vel if on else 0, time=max(0, d)))
    return tr

def header():
    tr = mido.MidiTrack()
    tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(BPM), time=0))
    tr.append(mido.MetaMessage("time_signature", numerator=4, denominator=4, time=0))
    tr.append(mido.MetaMessage("key_signature", key="Dm", time=0))
    return tr

for club in (False, True):
    tag = "kulup" if club else "orijinal"
    T, total = build(club)
    progs = dict(PROG); progs.update(PROG_CLUB if club else {})
    full = mido.MidiFile(type=1, ticks_per_beat=TPB); full.tracks.append(header())
    inst = mido.MidiFile(type=1, ticks_per_beat=TPB); inst.tracks.append(header())
    for k, evs in T.items():
        if not evs: continue
        chan, prog = progs[k]
        full.tracks.append(to_track(k, evs, chan, prog))
        if k != "melodi": inst.tracks.append(to_track(k, evs, chan, prog))
        one = mido.MidiFile(type=1, ticks_per_beat=TPB); one.tracks.append(header()); one.tracks.append(to_track(k, evs, chan, prog))
        one.save(os.path.join(OUT, f"{tag}_{k}.mid"))
    full.save(os.path.join(OUT, f"{tag}_tum.mid"))
    inst.save(os.path.join(OUT, f"{tag}_altyapi.mid"))
    print(tag, "olcu:", total, "sure: %.0f sn" % (total * 4 * 60 / BPM))
