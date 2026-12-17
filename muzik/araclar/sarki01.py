"""VARINCA YAZ — taslak üretici.

Üretir: MIDI parçaları, hece zamanlaması (JSON) ve rehber vokal (MBROLA tr1 ile, WAV).
Kullanım: [SARKI=<tanim.json>] python3 sarki01.py <sarki_klasoru> [gecici_klasor]
  SARKI verilirse söz, melodi ve bölüm düzeni o dosyadan okunur (ör. sarki-02-utanmasam/tanim.json).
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
# v5.2 "VARINCA YAZ". Sol minör, 94 BPM. Notalar yazılan oktavda; rehber vokal bir oktav aşağıda söyler.
# Hece "söylenen[yazılan]": "bi[bir]", "di[diye]|cek|tim" (diyecektim -> dicektim), "dak[daki]|ka" (dakika -> dakka).
# Vurgu konuşmadaki gibi: olumsuzda -ma'dan önceki hece (uZATmadım, YAZmamışsın, vaRAmadım), soru eki alçak.
L = {
 # Nakarat (Gm F Eb D7, ölçü başına bir akor; tepe nota Eb5 = söylenen Eb4)
 "C1": ("Varınca yaz demiştim", "va D5 0 .5|rın D5 .5 1|ca Eb5 1 1.5|yaz D5 1.5 3|de C5 3.5 4|miş Bb4 4 4.5|tim A4 4.5 6"),
 "C2": ("Hâlâ ses yok, daha varmadın?", "hâ C5 0 .5|lâ C5 .5 1|ses D5 1 1.5|yok Bb4 1.5 3|da A4 3.5 4|ha Bb4 4 4.5|var C5 4.5 5|ma A4 5 5.5|dın F#4 5.5 7"),
 "C3": ("Yirmi dakikalık yol, ben sabahladım", "yir G4 0 .5|mi Bb4 .5 1|dak[daki] D5 1 1.5|ka D5 1.5 1.75|lık D5 1.75 2|yol Eb5 2 3.25|ben C5 3.5 4|sa C5 4 4.5|bah Bb4 4.5 5|la Bb4 5 5.5|dım A4 5.5 7"),
 "C4": ("Yoksa vardın da bana mı yazmadın?", "yok Bb4 0 .5|sa C5 .5 1|var D5 1 1.5|dın C5 1.5 2|da Bb4 2 2.5|ba C5 2.5 3|na Bb4 3 3.5|mı A4 3.5 4|yaz C5 4 4.5|ma Bb4 4.5 5|dın A4 5 7"),
 # Nakarat sonrası: başlık üç kez, 2-3 perdede (Zeynep'in "Ara, ara, ara"sı, Çakal'ın nakarat tekrarları gibi)
 "PCa": ("Varınca yaz, varınca yaz", "va D5 0 .25|rın D5 .25 .5|ca Eb5 .5 1|yaz D5 1 2.5|va C5 4 4.25|rın C5 4.25 4.5|ca D5 4.5 5|yaz C5 5 6.5"),
 "PCb": ("Varınca yaz", "va D5 0 .25|rın D5 .25 .5|ca Eb5 .5 1|yaz D5 1 3"),
 # İkinci nakarat sonrası: kız vardı, çocuk biliyor; tezahüratın sonu sitem olur
 "PCc": ("Bir \"Vardım\" yaz, o kadar", "bi[bir] D5 0 .25|var D5 .25 .5|dım Eb5 .5 1|yaz D5 1 2|o C5 2.25 2.75|ka Bb4 2.75 3|dar G4 3 3.75"),
 # Kıta 1 (Gm Dm7 Cm Cm): alçak, yakın, anlatır gibi. Her satır bir olay; yorum yok.
 "V1a": ("Daha yeni geldik, \"Ben kalkayım\" dedin", "da G4 .5 .75|ha G4 .75 1|ye A4 1 1.25|ni Bb4 1.25 1.5|gel A4 1.5 2|dik G4 2 3|ben A4 3.5 4|kal C5 4 4.5|ka Bb4 4.5 5|yım A4 5 5.5|de G4 5.5 6|din F4 6 7.5"),
 "V1b": ("Sabah işin varmış, peki dedim", "sa G4 .5 1|bah G4 1 1.5|i A4 1.5 2|şin Bb4 2 2.5|var C5 2.5 3|mış Bb4 3 3.5|pe A4 4 4.5|ki G4 4.5 5|de G4 5 5.5|dim Eb4 5.5 7"),
 "V1c": ("Herkes \"Otursana biraz\" dedi", "her Bb4 .5 1|kes A4 1 1.5|o Bb4 2 2.25|tur D5 2.25 2.75|sa C5 2.75 3|na Bb4 3 3.5|bi A4 3.5 4|raz C5 4 4.75|de A4 5 5.5|di G4 5.5 7"),
 "V1d": ("Taksini de ben çağırdım ya", "tak G4 .5 1|si G4 1 1.5|ni Bb4 1.5 2|de A4 2 3|ben C5 4 4.5|ça Bb4 4.5 5|ğır A4 5 5.5|dım G4 5.5 6.5|ya Eb4 6.5 7.5"),
 # Nakarat öncesi (Eb D7, satır başına bir ölçü). "Gitme" şarkıda yalnız burada geçer.
 "P1": ("Gitme diyecektim ama", "git Bb4 0 .5|me Bb4 .5 1|di[diye] C5 1 1.5|cek D5 1.5 2|tim C5 2 2.75|a Bb4 3 3.25|ma C5 3.25 3.75"),
 "P2": ("Ağzımdan başka şey çıktı", "ağ A4 0 .5|zım A4 .5 1|dan Bb4 1 1.25|baş A4 1.25 1.75|ka A4 1.75 2|şey F#4 2 2.5|çık A4 2.5 3|tı D4 3 3.75"),
 # Kıta 2: kendini avutur (-mıştır, -mıştır, -mıştır), sonra "meğer … -mışsın": tahmin bilgiye döner
 "V2a": ("Uyumuştur dedim, şarjı bitmiştir", "u G4 .25 .75|yu A4 .75 1|muş Bb4 1 1.5|tur A4 1.5 2|de G4 2 2.5|dim G4 2.5 3|şar A4 3.5 4|jı A4 4 4.5|bit C5 4.5 5|miş Bb4 5 5.5|tir A4 5.5 7"),
 "V2b": ("Taksici yolu uzatmıştır", "tak G4 .5 1|si G4 1 1.5|ci A4 1.5 2|yo Bb4 2.5 3|lu A4 3 3.5|u A4 4 4.5|zat Bb4 4.5 5|mış C5 5 5.5|tır G4 5.5 7"),
 "V2c": ("Meğer gruba \"Vardım\" atmışsın", "me Bb4 .5 1|ğer A4 1 2|gru G4 2 2.5|ba A4 2.5 3|var D5 3.5 4|dım C5 4 4.5|at A4 4.5 5|mış A4 5 5.5|sın F4 5.5 7"),
 "V2d": ("Bir tek bana yazmamışsın, olsun", "bi[bir] G4 .5 1|tek G4 1 1.5|ba A4 1.5 2|na Bb4 2 2.5|yaz C5 2.5 3|ma Bb4 3 3.25|mış A4 3.25 3.5|sın G4 3.5 4.5|ol G4 5.5 6|sun Eb4 6 7.5"),
 # Köprü (Cm Gm Ebmaj7 D | Cm Gm Abmaj7 D7): sadece gitar ve ses. Gece ilerler, "yazıyor" çıkıp kaybolur.
 "B1": ("Kaç kere \"Dön\" yazıp sildim", "kaç Eb5 .5 1|ke D5 1 1.5|re C5 1.5 2|dön Eb5 2 3.5|ya D5 4 4.5|zıp D5 4.5 5|sil C5 5 5.5|dim Bb4 5.5 7.5"),
 "B2": ("Saat üç oldu, dört oldu", "sa Bb4 .5 .75|at Bb4 .75 1|üç C5 1 1.5|ol Bb4 1.5 2|du G4 2 3|dört D5 4 4.5|ol C5 4.5 5|du A4 5 7"),
 "B3": ("Bir an \"yazıyor\" çıktı, kayboldu", "bi[bir] Bb4 .5 1|an C5 1 2|ya D5 2 2.5|zı D5 2.5 2.75|yo[yor] D5 2.75 3.5|çık C5 4 4.5|tı Bb4 4.5 5|kay A4 5.5 6|bol Bb4 6 6.5|du G4 6.5 7.5"),
 "B4": ("Sen de mi yazıp sildin yoksa?", "sen Eb5 .5 1|de C5 1 1.5|mi C5 1.5 2|ya Bb4 2 2.5|zıp C5 2.5 3|sil Ab4 3 3.5|din G4 3.5 4|yok A4 4.5 5|sa F#4 5 7"),
 # Kapanış: "Dön" yazamadı; sonunda cevabını bildiği soruyu yazar. Son satır a cappella
 "T1": ("Varınca yaz demiştim", "va D5 0 .5|rın D5 .5 1|ca Eb5 1 1.5|yaz D5 1.5 3|de C5 3.5 4|miş Bb4 4 4.5|tim A4 4.5 6"),
 "T2": ("Bile bile \"Vardın mı?\" yazdım", "bi Bb4 .5 1|le A4 1 1.5|bi Bb4 1.5 2|le G4 2 2.5|var Bb4 3 3.5|dın C5 3.5 4|mı A4 4 4.5|yaz A4 5 5.5|dım G4 5.5 7.5"),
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
 ("post2","Nakarat sonrası",42,4,POST,["PCa","PCc"],"full",8),
 ("bridge","Köprü",46,8,BRIDGE,["B1","B2","B3","B4"],"none",8),
 ("chorus3","Son nakarat",54,8,CHOR,CHL,"full",8),
 ("tag","Kapanış",62,4,["Gm","F","Eb","D7"],["T1","T2"],"light",8),
 ("outro","Çıkış",66,2,["Gm","Gm"],[],"none",8),
]
# Durak yerleri (vuruş, satırın içinde): nakarat öncesinin ve köprünün son satırında müzik buradan
# nakarata kadar susar, söz çıplak kalır.
DURAK = {"pre": 2.5, "bridge": 4.5}
# Davul düzeni: "yarim" = yarı zamanlı (trampet 3. vuruşta, on altılık hi-hat); "duz" = düz (trampet 2 ve 4'te,
# kick 1'de ve 3'ün "ve"sinde, seyrek hi-hat). Dinleme ölçümünde 85-105 BPM hitlerin neredeyse hepsi "duz" çıktı
# (research_notes/Yapanlar nasıl yapıyor/). tanim.json'da "DUZEN" ile seçilir.
DUZEN = "yarim"
# Başka bir şarkı aynı araçlarla üretilsin diye: SARKI=<tanim.json> verilirse söz, melodi ve bölüm
# düzeni oradan okunur. {"L": {anahtar: [metin, melodi]}, "SONG": [[bölüm, etiket, ölçü sayısı,
# akorlar, satırlar, davul, satır uzunluğu], ...], "DURAK": {...}}. Başlangıç ölçüleri sırayla hesaplanır.
# Bölüm adları düzeni belirler (uretim.py): "acilis" = kancayla açılış (yalnız gitar ve ses),
# "intro"/"outro" yoksa giriş/çıkış figürü çalınmaz, "tag"in son satırı çıplak sestir.
TANIM = os.environ.get("SARKI")
if TANIM:
    _t = json.load(open(TANIM, encoding="utf-8"))
    L = {k: tuple(v) for k, v in _t["L"].items()}
    LINES = {k: (txt, parse(spec)) for k, (txt, spec) in L.items()}
    SONG, _b = [], 0
    for _name, _label, _n, _chords, _lines, _dmode, _lb in _t["SONG"]:
        SONG.append((_name, _label, _b, _n, _chords, _lines, _dmode, _lb)); _b += _n
    DURAK.update(_t.get("DURAK", {}))
    DUZEN = _t.get("DUZEN", DUZEN)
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
    if DUZEN == "duz":                        # trampet ve el çırpma 2 ve 4'te, kick 1 ve "3-ve", hi-hat sekizlik
        for x in (0, 2.5): hit(K, x, 108)
        for x in (1, 3): hit(S, x, 96 if mode == "full" else 70); hit(CL, x, 84 if mode == "full" else 56)
        for x in ((0, .5, 1.5, 2.5, 3.5) if mode == "full" else (0, 1, 2, 3)): hit(HH, x, 70 if x % 1 == 0 else 50)
        if idx == 0 and mode == "full": hit(CRASH, 0, 88)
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
            vel = 50 if name in ("intro","outro","bridge","acilis") else 62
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
