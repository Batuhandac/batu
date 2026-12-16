"""VARINCA YAZ — gerçek enstrüman örnekleriyle altyapı ve önizleme.

Kullanım: python3 uretim.py <sarki_klasoru> <gecici_klasor> <ornek_klasoru> [ton]
  ornek_klasoru: ornekleri_indir.sh'in indirdiği yer (CC0 FreePats örnekleri)
  ton: yarım ses kaydırma (ör. +3). Verilirse yalnızca <gecici>/altyapi_ton+3.wav yazılır (vokal_isle.py kullanır).
  Önce: python3 sarki01.py <sarki_klasoru> <gecici_klasor>   (zamanlama + rehber vokal)
Çıktı: <sarki>/onizleme/orijinal_rehber_vokal.mp3, orijinal_altyapi.mp3, akustik_altyapi.mp3;
       gecici klasörde kanal kanal wav ve aynı adlarla wav.

Düzen (akis_tempo.md ve tiktok.md'ye göre):
  - Piyano: kıtada arpej, nakaratta senkoplu akor. Naylon gitar: Hicaz riff'i (giriş, drop, çıkış) ve nakarat aralarında cevap.
  - Yaylılar: nakarat öncesi, nakarat, köprü. Darbuka (gerçek kayıt): maksum, nakarat ve drop'ta.
  - 808 bas, kick, hi-hat sentez; trap ritmi, nakaratta triole hi-hat rulosu.
  - Duraklar: "beyefendilik işte" ve "bu çıktı" altında müzik susar, nakarat darbeyle girer;
    her nakaratın ilk satırından sonra davul iki vuruş susar ("Hâlâ yazmadın" vurarak girsin);
    köprünün ikinci yarısında kulüp ritmi (dört dörtlük), "herkes gördü"de ışıklar yanar gibi her şey kesilir;
    kapanışın son satırı a cappella.
"""
import sys, os, glob, json, subprocess
import numpy as np, mido, soundfile as sf, pyloudnorm as pyln
from scipy.signal import butter, sosfilt, sosfilt_zi, resample_poly
from pedalboard import (Pedalboard, Reverb, Compressor, HighpassFilter, LowpassFilter, PeakFilter,
                        HighShelfFilter, LowShelfFilter, Limiter, Delay, Chorus, Convolution)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sarki01 as S
import oda

SONG_DIR, TMP, SMP = sys.argv[1:4]
TON = int(sys.argv[4]) if len(sys.argv) > 4 else 0
if TON:                                    # bütün perdeli notalar S.p'den geçer; davul notaları geçmez
    _p = S.p; S.p = lambda n: _p(n) + TON
FS, SPB = 44100, S.SPB
rng = np.random.default_rng(11)
NB = S.NBARS
N = int((NB * 4 * SPB + 5) * FS)
def smp(beat): return int(round(beat * SPB * FS))
def sf2(pat): return glob.glob(os.path.join(SMP, "**", pat), recursive=True)[0]
P_PIANO, P_GTR, P_PERC = sf2("UprightPianoKW*.sf2"), sf2("SpanishClassicalGuitar*.sf2"), sf2("WorldPercussion*.sf2")
P_GM = "/usr/share/sounds/sf2/FluidR3_GM.sf2"

SEC = {}                                   # bölüm adı -> (başlangıç vuruşu, ölçü sayısı, akorlar, satırlar)
for name, label, s, n, chords, lines, dmode, riff in S.SONG:
    SEC[name] = (s * 4, n, chords, lines)
def chords_of(name):                        # (vuruş, akor) her akor 2 ölçü
    b0, n, chords, _ = SEC[name]
    return [(b0 + 8 * i, ch) for i, ch in enumerate(chords)]

EV = {k: [] for k in ["piyano", "gitar", "yayli", "perk"]}     # (vuruş, süre, nota, hız)
def note(tr, b, d, m, v, jit=0.012):
    b = b + rng.normal(0, jit) if jit else b
    EV[tr].append((max(b, 0), d, int(m), int(np.clip(v + rng.integers(-7, 8), 1, 127))))

# ---------- Piyano ----------
def piano(name, style):
    for b, ch in chords_of(name):
        tones = [S.p(x) for x in S.CH[ch]]; root = S.p(S.ROOT[ch])
        for bar in (0, 4):
            bb = b + bar
            if style == "arpej":
                note("piyano", bb, 4, root, 50)
                seq = [tones[0] + 12, tones[1] + 12, tones[2] + 12, tones[3] + 12, tones[2] + 12, tones[1] + 12, tones[2] + 12]
                for k, m in enumerate(seq): note("piyano", bb + 0.5 * (k + 1), 4 - 0.5 * (k + 1), m, 44 if k % 2 else 50)
            elif style == "blok":
                for x, d, v in ((0, 2.5, 58), (2.5, 1.5, 52)):
                    note("piyano", bb + x, d, root, v)
                    for m in tones[1:]: note("piyano", bb + x + 0.01, d, m + 12, v - 6)
            elif style == "nakarat":
                note("piyano", bb, 4, root, 72); note("piyano", bb, 4, root + 12, 64)
                for x, d, v in ((0, 2, 74), (2, 1.5, 64), (3.5, 0.5, 60)):
                    for m in tones[1:]: note("piyano", bb + x + 0.008, d, m + 12, v)
            elif style == "sade":
                if bar == 0:
                    note("piyano", bb, 8, root, 42)
                    for m in tones[1:]: note("piyano", bb + 0.02, 8, m + 12, 38)

# ---------- Naylon gitar: riff ve cevaplar ----------
def riff(name, vel, only_tail=False):
    for b, ch in chords_of(name):
        for k, nt in enumerate(S.RIFF[ch]):
            if nt is None: continue
            if only_tail and k < 13: continue       # nakaratta satır sonlarındaki boşluğa küçük cevap
            note("gitar", b + 0.5 * k, 0.55, S.p(nt) - 12, vel - (4 if k % 2 else 0), jit=0.008)

def strum(b, ch, vel):                              # flamenko rasgueado gibi hızlı akor
    tones = sorted([S.p(x) for x in S.CH[ch]] + [S.p(S.ROOT[ch]) + 12])
    for i, m in enumerate(tones): note("gitar", b + i * 0.03, 3.5, m, vel - i * 2, jit=0.004)

# ---------- Yaylılar ----------
def strings(name, vel, oct_up=0):
    for b, ch in chords_of(name):
        for m in [S.p(x) + oct_up for x in S.CH[ch]]: note("yayli", b, 7.9, m, vel, jit=0.02)

# ---------- Darbuka (gerçek kayıt) ve el çırpma ----------
D, T, PA, CLAP, SHAK, TAMB = 69, 70, 71, 59, 55, 57
def darbuka(name, vel=86, bars=None):
    b0, n, _, _ = SEC[name]
    for bar in range(n):
        if bars and bar not in bars: continue
        bb = b0 + 4 * bar
        for x, h in ((0, D), (0.5, T), (1.5, T), (2, D), (3, T)):
            note("perk", bb + x, 0.4, h, vel if h == D else vel - 10, jit=0.006)
        for x in (1.0, 2.5, 3.5): note("perk", bb + x, 0.3, PA, vel - 34, jit=0.006)
        if bar % 2 == 1:
            for x in (3.25, 3.5, 3.75): note("perk", bb + x, 0.2, T, vel - 18, jit=0.004)

def claps(name, vel=96, bars=None):
    b0, n, _, _ = SEC[name]
    for bar in range(n):
        if bars and bar not in bars: continue
        note("perk", b0 + 4 * bar + 2, 0.4, CLAP, vel, jit=0.003)

# ---------- Sentez: kick, 808, hi-hat, efektler ----------
def kick_sig():
    n = int(0.45 * FS); t = np.arange(n) / FS
    f = 48 + 120 * np.exp(-t / 0.03); y = np.sin(2 * np.pi * np.cumsum(f) / FS) * np.exp(-t / 0.25)
    c = int(0.003 * FS); y[:c] += rng.normal(0, 0.5, c) * np.linspace(1, 0, c)
    return np.tanh(2.0 * y)
def hat_sig(open_=False):
    n = int((0.35 if open_ else 0.08) * FS)
    y = sosfilt(butter(4, [7000, 14000], "bp", fs=FS, output="sos"), rng.normal(0, 1, n))   # 14 kHz üstü yok: mp3 ve telefonda tepe taşmasın
    return y * np.exp(-np.arange(n) / ((0.12 if open_ else 0.018) * FS))
def snare_sig():
    n = int(0.25 * FS); t = np.arange(n) / FS
    nz = sosfilt(butter(2, [1500, 8000], "bp", fs=FS, output="sos"), rng.normal(0, 1, n)) * np.exp(-t / 0.07)
    return 0.7 * nz + 0.5 * np.sin(2 * np.pi * 190 * t) * np.exp(-t / 0.04)
KICK, HAT, OHAT, SNR = kick_sig(), hat_sig(), hat_sig(True), snare_sig()

ST = {k: np.zeros(N) for k in ["kick", "bas808", "hat", "snare", "fx"]}
def put(stem, sig, beat, g=1.0):
    i = smp(beat)
    if i >= N: return
    j = min(N, i + len(sig)); ST[stem][i:j] += sig[:j - i] * g

def kicks(name, pattern, bars=None):
    b0, n, _, _ = SEC[name]
    for bar in range(n):
        if bars and bar not in bars: continue
        for x in pattern: put("kick", KICK, b0 + 4 * bar + x, 0.9)

def hats(name, mode, bars=None):
    b0, n, _, _ = SEC[name]
    for bar in range(n):
        if bars and bar not in bars: continue
        bb = b0 + 4 * bar
        if mode == "8":
            for k in range(8): put("hat", HAT, bb + 0.5 * k + (0.02 if k % 2 else 0), 0.55 if k % 2 else 0.75)
        elif mode == "16":
            roll = bar % 2 == 1
            for k in range(16):
                x = 0.25 * k
                if roll and x >= 3: break
                put("hat", HAT, bb + x + (0.012 if k % 2 else 0), 0.75 if k % 4 == 0 else (0.5 if k % 2 == 0 else 0.35))
            if roll:
                for k in range(6): put("hat", HAT, bb + 3 + k / 6, 0.4 + 0.07 * k)    # triole rulo
            if bar % 4 == 3: put("hat", OHAT, bb + 3.5, 0.45)
        elif mode == "club":
            for k in range(4): put("hat", OHAT, bb + k + 0.5, 0.5)
            for k in range(16): put("hat", HAT, bb + 0.25 * k, 0.3 if k % 2 else 0.2)
        elif mode == "build":
            step = 0.25 if bar >= n - 2 else 0.5
            for k in range(int(4 / step)): put("hat", HAT, bb + k * step, 0.4 + 0.3 * (k * step) / 4)

def snares(name, bars=None):
    b0, n, _, _ = SEC[name]
    for bar in range(n):
        if bars and bar not in bars: continue
        put("snare", SNR, b0 + 4 * bar + 2, 0.8)

B808 = []                                            # (vuruş, süre, nota)
def bass(name, pattern):
    for b, ch in chords_of(name):
        r = S.p(S.ROOT[ch]) - 12
        while r < 28: r += 12
        while r > 39: r -= 12
        for bar in (0, 4):
            for x, d, iv in pattern: B808.append((b + bar + x, d, r + iv))
P_VERSE = [(0, 3.5, 0)]
P_CHORUS = [(0, 0.7, 0), (0.75, 1.9, 0), (2.75, 0.7, 0), (3.5, 0.45, 12)]
P_CLUB = [(0.5, 0.4, 0), (1.5, 0.4, 0), (2.5, 0.4, 0), (3.25, 0.2, 7), (3.5, 0.45, 12)]
def render_808():
    y = np.zeros(N); prev = None
    for b, d, m in sorted(B808):
        i, n = smp(b), int(d * SPB * FS)
        if i >= N: continue
        n = min(n, N - i); t = np.arange(n) / FS
        f1 = 440 * 2 ** ((m - 69) / 12)
        f0 = f1 if prev is None or abs(prev[1] - m) > 12 or b - prev[0] > 0.05 else 440 * 2 ** ((prev[1] - 69) / 12)
        f = f1 + (f0 - f1) * np.exp(-t / 0.04)
        ph = 2 * np.pi * np.cumsum(f) / FS
        env = np.minimum(1, t / 0.004) * np.exp(-t / 1.6) * np.minimum(1, (n / FS - t) / 0.03)
        y[i:i + n] += np.tanh(2.6 * (np.sin(ph) + 0.2 * np.sin(2 * ph))) / np.tanh(2.6) * env
        prev = (b + d, m)
    return sosfilt(butter(2, 1800, "lp", fs=FS, output="sos"), y)

def riser(b_end, bars=2):
    n = smp(4 * bars); t = np.arange(n) / FS; nz = rng.normal(0, 1, n); out = np.zeros(n); blk = 2048
    for k in range(0, n, blk):
        fc = 300 * (9000 / 300) ** (k / n)
        sos = butter(2, [fc * 0.7, min(fc * 1.4, 20000)], "bp", fs=FS, output="sos")
        out[k:k + blk] = sosfilt(sos, nz[k:k + blk])
    put("fx", out * (t / t[-1]) ** 2 * 0.5, b_end - 4 * bars)
def impact(b):
    n = int(1.6 * FS); t = np.arange(n) / FS
    boom = np.sin(2 * np.pi * np.cumsum(38 + 40 * np.exp(-t / 0.08)) / FS) * np.exp(-t / 0.5)
    nz = sosfilt(butter(2, 1800, "lp", fs=FS, output="sos"), rng.normal(0, 1, n)) * np.exp(-t / 0.18)
    put("fx", np.tanh(1.5 * (0.9 * boom + 0.35 * nz)), b, 0.8)
def crackle(b0, b1):
    n = smp(b1 - b0); y = np.zeros(n)
    pos = rng.integers(0, n, int(14 * n / FS)); y[pos] = rng.normal(0, 1, len(pos))
    y = sosfilt(butter(2, 1200, "hp", fs=FS, output="sos"), y) * 0.5 + rng.normal(0, 0.012, n)
    put("fx", y * 0.25, b0)

# ---------- Düzen ----------
def bars_of(name): return SEC[name][1]
# Giriş: naylon gitar riff'i, plak cızırtısı
riff("intro", 78); crackle(0, 16)
# Kıta 1: piyano arpej, seyrek kick, 808 uzun, hafif el çırpma
piano("verse1", "arpej"); kicks("verse1", [0, 2.75], bars=range(2, 8)); bass("verse1", P_VERSE)
claps("verse1", 70, bars=range(2, 8)); hats("verse1", "8", bars=range(4, 8))
# Nakarat öncesi 1 (4 ölçü): blok akor, yaylı, yükselen hi-hat, riser -> "beyefendilik işte" altında sus
piano("pre1", "blok"); strings("pre1", 58); hats("pre1", "build"); kicks("pre1", [0, 2.75]); claps("pre1", 80)
bass("pre1", P_VERSE); riser(SEC["pre1"][0] + 8 + 3.25, bars=2)
def chorus(name, strong=True):
    piano(name, "nakarat"); strings(name, 70 if strong else 62, 12 if strong else 0); riff(name, 70, only_tail=True)
    for b, ch in chords_of(name): strum(b, ch, 66)
    kicks(name, [0, 0.75, 2.75, 3.5]); claps(name, 104); snares(name); hats(name, "16"); darbuka(name)
    bass(name, P_CHORUS); impact(SEC[name][0])
def drop(name):
    riff(name, 92); kicks(name, [0, 0.75, 2.75, 3.5]); claps(name, 104); snares(name); hats(name, "16")
    darbuka(name, 92); bass(name, P_CHORUS); strings(name, 50)
chorus("chorus1"); drop("post1")
# Kıta 2: piyano arpej, davul ve 808 daha dolu, hafif yaylı ve darbuka dolguları
piano("verse2", "arpej"); kicks("verse2", [0, 2.75, 3.5]); bass("verse2", P_VERSE); claps("verse2", 84)
hats("verse2", "8"); darbuka("verse2", 60, bars=[3, 7]); strings("verse2", 40)
# Nakarat öncesi 2 (8 ölçü)
piano("pre2", "blok"); strings("pre2", 62); hats("pre2", "build"); kicks("pre2", [0, 2.75]); claps("pre2", 86)
bass("pre2", P_VERSE); riser(SEC["pre2"][0] + 24 + 2.5, bars=2)
chorus("chorus2"); drop("post2")
# Köprü: ilk yarı piyano + yaylı + cızırtı; ikinci yarı kulüp ritmi ("dans ettim"), "gördü"de her şey kesilir
b0 = SEC["bridge"][0]
piano("bridge", "sade"); strings("bridge", 54); crackle(b0, b0 + 16)
kicks("bridge", [0, 1, 2, 3], bars=range(4, 8)); hats("bridge", "club", bars=range(4, 8))
darbuka("bridge", 80, bars=range(4, 8)); claps("bridge", 90, bars=range(4, 8))
for b, ch in chords_of("bridge")[2:]:
    r = S.p(S.ROOT[ch]) - 12
    while r < 28: r += 12
    for bar in (0, 4):
        for x, d, iv in P_CLUB: B808.append((b + bar + x, d, r + iv))
for k in range(16): note("perk", b0 + 16 + k, 0.2, SHAK, 60, jit=0.003)
riser(b0 + 24 + 5, bars=1)
chorus("chorus3"); chorus("tag")
riff("outro", 74); crackle(SEC["outro"][0], SEC["outro"][0] + 16)

# Durak pencereleri (vuruş): "tam" her şeyi susturur (vokal hariç), "davul" sadece ritmi ve gitarı
def line_beat(sec, idx): return SEC[sec][0] + 8 * idx
STOPS_FULL = [
    (line_beat("pre1", 1) + 3.25, SEC["chorus1"][0]),          # "beyefendilik işte"
    (line_beat("pre2", 3) + 2.5, SEC["chorus2"][0]),           # "bu çıktı:"
    (line_beat("bridge", 3) + 5.0, SEC["chorus3"][0]),         # "herkes gördü" -> ışıklar yandı
    (line_beat("tag", 3), SEC["outro"][0]),                    # son satır a cappella
]
STOPS_DRUM = [(line_beat(sec, 0) + 6.0, line_beat(sec, 1)) for sec in ("chorus1", "chorus2", "chorus3", "tag")]

# ---------- MIDI kanallarını örneklerle çal ----------
def render_midi(tr, sf2path, program=0, gain="0.5"):
    mf = mido.MidiFile(type=1, ticks_per_beat=480); t = mido.MidiTrack(); mf.tracks.append(t)
    t.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(S.BPM), time=0))
    t.append(mido.Message("program_change", channel=0, program=program, time=0))
    evs = []
    for b, d, m, v in EV[tr]:
        evs.append((b, 1, m, v)); evs.append((b + d, 0, m, 0))
    last = 0
    for b, on, m, v in sorted(evs, key=lambda e: (e[0], e[1])):
        tick = int(round(b * 480)); t.append(mido.Message("note_on" if on else "note_off", channel=0, note=m,
                                                            velocity=v, time=max(0, tick - last))); last = tick
    mp, wp = os.path.join(TMP, f"u_{tr}.mid"), os.path.join(TMP, f"u_{tr}.wav")
    mf.save(mp)
    subprocess.run(["fluidsynth", "-ni", "-q", "-g", gain, "-R", "0", "-C", "0", "-r", str(FS), "-F", wp, sf2path, mp],
                   check=True, capture_output=True)
    y, _ = sf.read(wp, always_2d=True); y = y.mean(axis=1)
    return np.pad(y, (0, max(0, N - len(y))))[:N]

stems = {
    "piyano": render_midi("piyano", P_PIANO),
    "gitar": render_midi("gitar", P_GTR),
    "yayli": render_midi("yayli", P_GM, program=48),
    "perk": render_midi("perk", P_PERC),
    "kick": ST["kick"], "bas808": render_808(), "hat": ST["hat"], "snare": ST["snare"], "fx": ST["fx"],
}

def mute_env(windows, fade=0.012):
    e = np.ones(N); f = int(fade * FS)
    for a, b in windows:
        i, j = smp(a), smp(b)
        e[i:j] = 0; e[max(i - f, 0):i] *= np.linspace(1, 0, i - max(i - f, 0)); e[j:j + f] *= np.linspace(0, 1, len(e[j:j + f]))
    return e
E_FULL, E_DRUM = mute_env(STOPS_FULL), mute_env(STOPS_FULL + STOPS_DRUM)
for k in stems: stems[k] = stems[k] * (E_DRUM if k in ("kick", "bas808", "hat", "snare", "perk", "gitar") else E_FULL)
# kick'e yer aç: 808 ve yaylılar kick vurunca kısılır (sidechain)
kenv = np.convolve(np.abs(stems["kick"]) > 0.05, np.ones(int(0.01 * FS)), "same") > 0
duck_curve = np.ones(N); idx = np.flatnonzero(np.diff(kenv.astype(int)) == 1)
dl = int(0.14 * FS); shape = 1 - 0.55 * np.exp(-np.arange(dl) / (0.05 * FS))
for i in idx: duck_curve[i:i + dl] = np.minimum(duck_curve[i:i + dl], shape[:len(duck_curve[i:i + dl])])
yayli_kuru = stems["yayli"].copy()             # akustik sürümde kick yok, yaylılar pompalamasın
stems["bas808"] *= duck_curve; stems["yayli"] *= 0.5 + 0.5 * duck_curve

# ---------- Kanal işlemleri, pan, reverb ----------
def proc(y, board): return board(y.astype(np.float32)[None, :], FS)[0]
CH = {
    "piyano": (Pedalboard([HighpassFilter(70), LowShelfFilter(200, -2), PeakFilter(2500, 1.5, 1), Compressor(-20, 2.5, 10, 120)]), 0.15, 0.28),
    "gitar": (Pedalboard([HighpassFilter(110), PeakFilter(3000, 2.5, 1), Compressor(-18, 3, 5, 100)]), -0.3, 0.22),
    "yayli": (Pedalboard([HighpassFilter(150), LowpassFilter(9000), Chorus(rate_hz=0.4, depth=0.15, mix=0.3)]), 0.0, 0.4),
    "perk": (Pedalboard([HighpassFilter(80), Compressor(-16, 3, 3, 80)]), -0.15, 0.14),
    "kick": (Pedalboard([HighpassFilter(30), Compressor(-10, 3, 5, 80)]), 0.0, 0.0),
    "bas808": (Pedalboard([HighpassFilter(28), Compressor(-12, 2, 10, 120)]), 0.0, 0.0),
    "hat": (Pedalboard([HighpassFilter(6000), HighShelfFilter(10000, 2)]), 0.2, 0.06),
    "snare": (Pedalboard([HighpassFilter(150), Compressor(-14, 3, 3, 90)]), 0.05, 0.18),
    "fx": (Pedalboard([HighpassFilter(30)]), 0.0, 0.25),
}
LEVEL = {"piyano": -19, "gitar": -20, "yayli": -24, "perk": -22, "kick": -17, "bas808": -16, "hat": -24, "snare": -24, "fx": -27}
AKUSTIK = ("piyano", "gitar", "yayli")      # akustik sürüm taslağı: davulsuz, 808'siz
meter = pyln.Meter(FS)
# Yankı: üretilmiş darbe tepkisiyle konvolüsyon (oda.py). Seviye ölçülerek ayarlanır: eski Freeverb dry'ın
# yalnızca 7,5 LU altındaydı (vokalde 7,2) ve demoyu "yıkanmış" duyuruyordu; modern pop -11 / -13 civarı.
IR_ODA = oda.ir_uret(os.path.join(TMP, "ir_oda.wav"), rt60=1.5)
IR_PLAKA = oda.ir_uret(os.path.join(TMP, "ir_plaka.wav"), rt60=2.0, on_gecikme_ms=28, parlaklik=0.85, erken=False)
rev = Pedalboard([HighpassFilter(250), Convolution(IR_ODA, mix=1.0)])
def wet_at(wet, dry, lu):
    """Yankı dönüşünü dry sinyalin 'lu' LU altına ayarla."""
    lw, ld = meter.integrated_loudness(wet.T), meter.integrated_loudness(dry.T)
    return wet * 10 ** ((ld - lu - lw) / 20) if np.isfinite(lw) and np.isfinite(ld) else wet
bus = np.zeros((2, N)); send = np.zeros((2, N)); ak_bus = np.zeros((2, N)); ak_send = np.zeros((2, N))
for k, y in stems.items():
    board, pan, rs = CH[k]
    if k == "yayli": y_ak = proc(yayli_kuru, board)
    y = proc(y, board)
    l = meter.integrated_loudness(y)
    if np.isfinite(l): y = y * 10 ** ((LEVEL[k] - l) / 20)
    st = np.stack([y * np.sqrt(0.5 - pan / 2) * 1.414, y * np.sqrt(0.5 + pan / 2) * 1.414])
    bus += st; send += st * rs
    if k in AKUSTIK:
        ak = st if k != "yayli" else np.stack([y_ak * np.sqrt(0.5 - pan / 2) * 1.414, y_ak * np.sqrt(0.5 + pan / 2) * 1.414]) * 10 ** ((LEVEL[k] - l) / 20)
        ak_bus += ak; ak_send += ak * rs
    if not TON: sf.write(os.path.join(TMP, f"kanal_{k}.wav"), st.T.astype(np.float32), FS)
bus += wet_at(rev(send.astype(np.float32), FS), bus, 11); ak_bus += wet_at(rev(ak_send.astype(np.float32), FS), ak_bus, 11)
def limit(x):
    """Tepe sınırlayıcı, 4 kat örneklemede (kick tıkı örnek arası tepeleri +4 dB taşırıyordu).
    pedalboard Limiter eşiği 0 dBFS'e yükseltir; geri alıp tepeyi -2 dBFS'te tut (mp3 tepeyi biraz yükseltiyor)."""
    u = resample_poly(x.astype(np.float64), 4, 1, axis=-1).astype(np.float32)
    u = Limiter(threshold_db=-2.0, release_ms=80)(u, FS * 4) * 10 ** (-2.0 / 20)
    return resample_poly(u, 1, 4, axis=-1).astype(np.float32)

# tiktok.md §7: hitlerde 90 Hz altı enerji ~%62, 90-300 Hz ~%26; telefonda duyulsun diye 6 kHz üstü biraz açık
master = Pedalboard([Compressor(-14, 2, 30, 200), LowShelfFilter(80, 1.0), HighShelfFilter(6000, 3.5)])
inst = master(bus.astype(np.float32), FS)
END = int((NB * 4 * SPB + 4) * FS)
if TON:
    l = meter.integrated_loudness(inst.T); inst = inst * 10 ** ((-12 - l) / 20)
    inst = limit(inst)
    path = os.path.join(TMP, f"altyapi_ton{TON:+d}.wav"); sf.write(path, inst[:, :END].T, FS)
    print("tamam:", path); sys.exit(0)

# ---------- Rehber vokal ----------
v, vfs = sf.read(os.path.join(TMP, "vokal_orijinal.wav")); v = resample_poly(v, FS, vfs)
v = np.pad(v, (0, max(0, N - len(v))))[:N].astype(np.float32)
vchain = Pedalboard([HighpassFilter(100), Compressor(-20, 3, 8, 100), PeakFilter(3000, 2.5, 1), HighShelfFilter(9000, 2)])
v = vchain(v[None, :], FS)[0]
vst = np.stack([v, v])
vrev = Pedalboard([HighpassFilter(250), LowpassFilter(9000), Convolution(IR_PLAKA, mix=1.0)])(vst, FS)
vdel = Pedalboard([HighpassFilter(400), LowpassFilter(5000), Delay(delay_seconds=SPB, feedback=0.28, mix=1.0)])(vst, FS)
vox = vst + wet_at(vrev, vst, 13) + wet_at(vdel, vst, 20)

def finish(mix, path, lufs=-11.0):
    l = meter.integrated_loudness(mix.T); mix = mix * 10 ** ((lufs - l) / 20)
    mix = limit(mix)
    end = int((NB * 4 * SPB + 4) * FS); mix = mix[:, :end]
    wav = os.path.join(TMP, os.path.basename(path).replace(".mp3", ".wav")); sf.write(wav, mix.T, FS)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-b:a", "192k", path], check=True)
    return 10 ** ((lufs - l) / 20)

out = os.path.join(SONG_DIR, "onizleme")
li, lv = meter.integrated_loudness(inst.T), meter.integrated_loudness(vox.T)
with_v = inst + vox * 10 ** ((li + 1.0 - lv) / 20)
g = finish(with_v, os.path.join(out, "orijinal_rehber_vokal.mp3"))
# altyapı, rehberli sürümle aynı kazançla (sesi açıp kapatınca seviye zıplamasın)
inst2 = limit(inst * g)[:, :int((NB * 4 * SPB + 4) * FS)]
sf.write(os.path.join(TMP, "orijinal_altyapi.wav"), inst2.T, FS)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(TMP, "orijinal_altyapi.wav"), "-b:a", "192k",
                os.path.join(out, "orijinal_altyapi.mp3")], check=True)
# Akustik sürüm taslağı (tiktok.md §6, §9.8: resmi sped-up yerine akustik sürüm)
ak = Pedalboard([Compressor(-16, 2, 20, 200), LowShelfFilter(120, 2.0), HighShelfFilter(6000, 2.0)])(ak_bus.astype(np.float32), FS)
la = meter.integrated_loudness(ak.T); ak = limit(ak * 10 ** ((-13 - la) / 20))[:, :END]
sf.write(os.path.join(TMP, "akustik_altyapi.wav"), ak.T, FS)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(TMP, "akustik_altyapi.wav"), "-b:a", "192k",
                os.path.join(out, "akustik_altyapi.mp3")], check=True)
json.dump({"duraklar": STOPS_FULL, "davul_duraklari": STOPS_DRUM}, open(os.path.join(TMP, "duraklar.json"), "w"))
print("tamam:", out)
