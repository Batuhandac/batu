"""Gitar merkezli altyapı ve önizleme (gerçek enstrüman örnekleriyle). İlk şarkı "Varınca Yaz" için yazıldı; SARKI=<tanim.json> ile her şarkıya çalışır.

Kullanım: python3 uretim.py <sarki_klasoru> <gecici_klasor> <ornek_klasoru> [ton]
  ornek_klasoru: ornekleri_indir.sh'in indirdiği yer (FreePats örnekleri)
  ton: yarım ses kaydırma (ör. -3). Verilirse <gecici>/altyapi_ton-3.wav yazılır (vokal_isle.py kullanır) ve durur;
       VOKAL=<o tonda rehber.wav> de verilirse önizlemeler "ton-3_" önekiyle o tonda üretilir.
  SARKI=<tanim.json>: başka bir şarkının sözü, melodisi ve bölüm düzeni (bkz. sarki01.py).
  Önce: python3 sarki01.py <sarki_klasoru> <gecici_klasor>   (zamanlama + rehber vokal)
Çıktı: <sarki>/onizleme/orijinal_rehber_vokal.mp3, orijinal_altyapi.mp3, akustik_altyapi.mp3;
       gecici klasörde kanal kanal wav ve aynı adlarla wav.

Düzen ("düz" davul; sarki-02-utanmasam ve sonrası; yarı zamanlı eski düzen DUZEN="yarim" ile durur):
  - Açılış: kanca ilk saniyede, yalnız parmakla gitar ve ses; son ölçüde akor bir kez vurulup çınlar.
  - Kıta 1: parmakla gitar, 808 ve seyrek kick 3. ölçüden, el çırpma 2 ve 4'te, hi-hat 5. ölçüden.
    İkinci beyitten önce davul bir vuruş susar (o beyit tek başına kesilip paylaşılabilsin).
  - Nakarat öncesi: kick yok; tek tarama, yaylı ve yükselen hi-hat; son sözün altında her şey susar.
  - Nakarat: iki yana açılmış çift gitar (sekizlik tok tarama), kick 1'de ve 3'ün "ve"sinde, trampet ve el
    çırpma 2 ve 4'te, 808 kick'le birlikte. Yaylı yalnız son nakaratta.
  - Nakarat sonrası: tarama + son ölçüde klarnetle Hicaz cevabı (tek yerli renk).
  - Kıta 2: tek gitar tok tarama + parmakla gitar; soru satırında davul susar, cevapta geri gelir.
  - Köprü: yalnız gitar ve ses; son sözün altında her şey susar, son nakarat patlar.
  - Kapanış: yarım zamanlı tarama; son satır a cappella, ardından tek akor.
  Ölçü: nakarat kıtadan yüksek ve parlak çıkmalı (karisim_olc.py bölüm bölüm yüksekliği ve parlaklığı yazar).
"""
import sys, os, glob, json, subprocess
import numpy as np, mido, soundfile as sf, pyloudnorm as pyln
from scipy.signal import butter, sosfilt, resample_poly
from pedalboard import (Pedalboard, Compressor, HighpassFilter, LowpassFilter, PeakFilter,
                        HighShelfFilter, LowShelfFilter, Limiter, Delay, Chorus, Convolution)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sarki01 as S
import gitar as G
import oda
import studyo

SONG_DIR, TMP, SMP = sys.argv[1:4]
TON = int(sys.argv[4]) if len(sys.argv) > 4 else 0
if TON:                                    # bütün perdeli notalar S.p'den geçer; gitar kapoyla kayar
    _p = S.p; S.p = lambda n: _p(n) + TON
FS, SPB = 44100, S.SPB
rng = np.random.default_rng(11)
NB = S.NBARS
N = int((NB * 4 * SPB + 5) * FS)
END = int((NB * 4 * SPB + 4) * FS)
def smp(beat): return int(round(beat * SPB * FS))
def sf2(pat): return glob.glob(os.path.join(SMP, "**", pat), recursive=True)[0]
P_STEEL, P_CLAR, P_BASS = sf2("FSS-SteelStringGuitar*.sf2"), sf2("Clarinet*.sf2"), sf2("FingerBassYR*.sf2")
P_PERC = sf2("WorldPercussion*.sf2")
P_GM = "/usr/share/sounds/sf2/FluidR3_GM.sf2"

SEC = {}                                   # bölüm -> (başlangıç vuruşu, ölçü, akorlar, satırlar, satır uzunluğu)
for name, label, s, n, chords, lines, dmode, lb in S.SONG:
    SEC[name] = (s * 4, n, chords, lines, lb)
def chords_of(name):                        # (vuruş, akor), ölçü başına bir akor
    b0, n, chords, _, _ = SEC[name]
    return [(b0 + 4 * i, ch) for i, ch in enumerate(chords)]
def line_beat(sec, idx): return SEC[sec][0] + SEC[sec][4] * idx

EV = {k: [] for k in ["klarnet", "yayli", "perk", "akbas"]}     # (vuruş, süre, nota, hız)
def note(tr, b, d, m, v, jit=0.012):
    b = b + rng.normal(0, jit) if jit else b
    EV[tr].append((max(b, 0), d, int(m), int(np.clip(v + rng.integers(-7, 8), 1, 127))))

# ---------- Gitarlar: P (parmakla, tek), L ve R (taramada iki yana açılmış çift kayıt) ----------
KAPO = S.KAPO + TON
GP = G.Gitar(seed=21, kapo=KAPO, spb=SPB)
GL = G.Gitar(seed=22, kapo=KAPO, spb=SPB)
GR = G.Gitar(seed=23, kapo=KAPO, spb=SPB, zaman_ms=10)
def shape(ch): return S.SEKIL[ch]

def motif(g, b, v=78):
    """Giriş/çıkış figürü (Em tutuşu, kapo 3 = Sol minör): 6. tel bas, B telinde kancanın ezgisi
    (va-rın-ca yaz = B B C B, yani duyulan D D Eb D), arada G teli."""
    g.tel(b, 0, 0, 4, v)
    for x, t, f, d in ((0.5, 4, 0, .5), (1, 4, 0, .5), (1.5, 4, 1, .5), (2, 4, 0, 1.5), (2.5, 3, 0, 1), (3, 5, 0, 1), (3.5, 3, 0, .5)):
        g.tel(b + x, t, f, d, v * (0.95 if t == 4 else 0.7))

def pick(name, kalip="parmak", v=74, g=None, bars=None):
    g = g or GP
    for i, (b, ch) in enumerate(chords_of(name)):
        if bars is not None and i not in bars: continue
        g.olcu(b, shape(ch), kalip, v=v)

def strum(name, kalip="chuck", v=84, bars=None, tek=False):
    for i, (b, ch) in enumerate(chords_of(name)):
        if bars is not None and i not in bars: continue
        GL.olcu(b, shape(ch), kalip, v=v)
        if not tek: GR.olcu(b, shape(ch), kalip, v=v * 0.95)

# ---------- Yaylı, klarnet, el çırpma, akustik bas ----------
def strings(name, vel, oct_up=0, bars=None):
    for i, (b, ch) in enumerate(chords_of(name)):
        if bars is not None and i not in bars: continue
        for m in [S.p(x) + oct_up for x in S.CH[ch]]: note("yayli", b, 3.95, m, vel, jit=0.02)

def klarnet_cevap(name):
    b = SEC[name][0] + 4 * (SEC[name][1] - 1)
    for x, d, nt in S.KLARNET: note("klarnet", b + x, d * 0.95, S.p(nt) - 12, 92 if x == 0 else 80, jit=0.008)

CLAP = 59
DUZ = getattr(S, "DUZEN", "yarim") == "duz"     # düz ritim: trampet 2 ve 4'te (sarki01.py'deki nota bak)
GERI = (1, 3) if DUZ else (2,)                  # trampet / el çırpmanın düştüğü vuruşlar (0'dan sayarak)
def claps(name, vel=96, bars=None):
    b0, n = SEC[name][0], SEC[name][1]
    for bar in range(n):
        if bars is not None and bar not in bars: continue
        for x in GERI: note("perk", b0 + 4 * bar + x, 0.4, CLAP, vel, jit=0.004)

def acoustic_bass(name, pattern=((0, 1.5), (1.5, 1), (2.5, 1.4))):
    for b, ch in chords_of(name):
        r = S.p(S.ROOT[ch]) - 12
        while r < 31: r += 12
        for x, d in pattern: note("akbas", b + x, d, r, 82 if x == 0 else 70, jit=0.008)

# ---------- Sentez: kick, 808, hi-hat, trampet, efektler ----------
def kick_sig():
    n = int(0.45 * FS); t = np.arange(n) / FS
    f = 48 + 120 * np.exp(-t / 0.03); y = np.sin(2 * np.pi * np.cumsum(f) / FS) * np.exp(-t / 0.13)   # kısa kuyruk: 3-ve'deki kick 4'teki trampeti örtmesin; uzun alt ses 808'in işi
    c = int(0.003 * FS); y[:c] += sosfilt(butter(2, 6000, "lp", fs=FS, output="sos"), rng.normal(0, 0.5, c)) * np.linspace(1, 0, c)
    return np.tanh(2.0 * y)
def hat_sig(open_=False):
    n = int((0.35 if open_ else 0.08) * FS)
    y = sosfilt(butter(4, [7000, 14000], "bp", fs=FS, output="sos"), rng.normal(0, 1, n))   # 14 kHz üstü yok: tepe taşmasın
    return y * np.exp(-np.arange(n) / ((0.12 if open_ else 0.018) * FS))
def snare_sig():
    n = int(0.25 * FS); t = np.arange(n) / FS
    nz = sosfilt(butter(2, [1500, 8000], "bp", fs=FS, output="sos"), rng.normal(0, 1, n)) * np.exp(-t / 0.07)
    return 0.7 * nz + 0.5 * np.sin(2 * np.pi * 190 * t) * np.exp(-t / 0.04)
KICK, HAT, OHAT, SNR = kick_sig(), hat_sig(), hat_sig(True), snare_sig()

ST = {k: np.zeros(N) for k in ["kick", "bas808", "hat", "snare", "fx"]}
def put(stem, sig, beat, g=1.0):
    i = smp(beat)
    if i >= N or i < 0: return
    j = min(N, i + len(sig)); ST[stem][i:j] += sig[:j - i] * g

def kicks(name, pattern, bars=None):
    b0, n = SEC[name][0], SEC[name][1]
    for bar in range(n):
        if bars is not None and bar not in bars: continue
        for x in pattern: put("kick", KICK, b0 + 4 * bar + x, 0.9)

def hats(name, mode, bars=None):
    b0, n = SEC[name][0], SEC[name][1]
    for bar in range(n):
        if bars is not None and bar not in bars: continue
        bb = b0 + 4 * bar
        if mode == "4":                           # dörtlük + ölçü sonunda bir "ve": çok seyrek
            for k in range(4): put("hat", HAT, bb + k, 0.7 if k % 2 == 0 else 0.55)
            put("hat", HAT, bb + 3.5, 0.4)
        elif mode == "8s":                        # seyrek: 1'de ve "ve"lerde (ölçüde 5 vuruş); hitlerde vuruş başına ~1,3
            for x, g in ((0, 0.75), (0.5, 0.45), (1.5, 0.6), (2.5, 0.7), (3.5, 0.55)): put("hat", HAT, bb + x + (0.012 if x % 1 else 0), g)
            if bar % 4 == 3: put("hat", OHAT, bb + 3.5, 0.35)
        elif mode == "8":
            for k in range(8): put("hat", HAT, bb + 0.5 * k + (0.02 if k % 2 else 0), 0.55 if k % 2 else 0.75)
        elif mode == "16":                        # on altılık: 94'te yarım zamanın iki katı hissi (~188)
            roll = bar % 4 == 3
            for k in range(16):
                x = 0.25 * k
                if roll and x >= 3: break
                put("hat", HAT, bb + x + (0.012 if k % 2 else 0), 0.75 if k % 4 == 0 else (0.5 if k % 2 == 0 else 0.35))
            if roll:
                for k in range(6): put("hat", HAT, bb + 3 + k / 6, 0.4 + 0.07 * k)    # triole rulo
            if bar % 2 == 1: put("hat", OHAT, bb + 3.5, 0.4)
        elif mode == "build":
            step = 0.25 if bar == n - 1 else 0.5
            for k in range(int(4 / step)): put("hat", HAT, bb + k * step, 0.4 + 0.3 * (k * step) / 4)

def snares(name, bars=None):
    b0, n = SEC[name][0], SEC[name][1]
    for bar in range(n):
        if bars is not None and bar not in bars: continue
        for x in GERI: put("snare", SNR, b0 + 4 * bar + x, 0.8)

B808 = []                                            # (vuruş, süre, nota)
def bass(name, pattern):
    for b, ch in chords_of(name):
        r = S.p(S.ROOT[ch]) - 12
        while r < 28: r += 12
        while r > 39: r -= 12
        for x, d, iv in pattern: B808.append((b + x, d, r + iv))
P_LONG = [(0, 3.6, 0)]
P_CHORUS = [(0, 0.7, 0), (0.75, 1.6, 0), (2.5, 0.6, 0), (3.25, 0.7, 0)]
K_FULL, K_V2 = [0, 0.75, 2.5, 3.25], [0, 2.5, 3.25]
if DUZ:                                          # kick 1'de ve "3-ve"de; 808 kick'le birlikte vurur
    K_FULL = K_V2 = [0, 2.5]
    P_CHORUS = [(0, 2.3, 0), (2.5, 1.4, 0)]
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
def impact(b, g=0.6):
    n = int(1.6 * FS); t = np.arange(n) / FS
    boom = np.sin(2 * np.pi * np.cumsum(38 + 40 * np.exp(-t / 0.08)) / FS) * np.exp(-t / 0.5)
    nz = sosfilt(butter(2, 1800, "lp", fs=FS, output="sos"), rng.normal(0, 1, n)) * np.exp(-t / 0.18)
    put("fx", np.tanh(1.5 * (0.9 * boom + 0.35 * nz)), b, g)

# ---------- Düzen ----------
if "intro" in SEC:
    b_in = SEC["intro"][0]; motif(GP, b_in, 80); GP.olcu(b_in + 4, shape("D7"), "parmak", v=72)
if "acilis" in SEC:
    # Kancayla açılış: ilk saniyede söz. Yalnız parmakla gitar; son ölçüde akor bir kez vurulup çınlar.
    na = SEC["acilis"][1]; pick("acilis", "parmak", 72, bars=range(0, na - 1)); pick("acilis", "tutus", 76, bars=[na - 1])
# Kıta 1: parmakla gitar; 808 ve seyrek kick 3. ölçüde, hi-hat 5. ölçüden
pick("verse1", "parmak", 74); bass("verse1", P_LONG)
kicks("verse1", [0, 2.5], bars=range(2, 8))
if DUZ:   # ikinci beyit (5. ölçüden) tek başına kesilip paylaşılabilsin: önünde bir vuruş nefes, sonra ritim dolu girer
    claps("verse1", 66, bars=range(2, 4)); claps("verse1", 84, bars=range(4, 8)); hats("verse1", "8s", bars=range(4, 8))
else:
    claps("verse1", 66, bars=range(2, 8)); hats("verse1", "8", bars=range(4, 8))
def pre(name):
    strum(name, "tutus", 86, bars=[0]); strum(name, "yarim", 88, bars=[1])
    strings(name, 56); hats(name, "build"); riser(SEC[name][0] + 8, bars=2)
def chorus(name, son=False, ikinci=False):
    strum(name, "chuck8" if DUZ else "chuck", 90 if son else 86)   # hitlerde eşlik daha sık vuruyor (dinleme ölçümü)
    if son: pick(name, "parmak", 62); strings(name, 66, 12)
    elif ikinci: pick(name, "parmak", 56)                      # 18 Aralık: her nakarat bir öncekinden büyüsün (1: tarama, 2: + parmak, 3: + yaylı)
    elif DUZ: pass                                            # az öğe: gitar + davul + bas; yaylı yalnız son nakaratta
    else: strings(name, 58)
    kicks(name, K_FULL); claps(name, 104); snares(name); hats(name, "8s" if DUZ else "16")
    bass(name, P_CHORUS); impact(SEC[name][0], 0.7 if son else 0.5)
def post(name):
    strum(name, "pop", 84); kicks(name, K_FULL); claps(name, 100); snares(name); hats(name, "8s" if DUZ else "16")
    bass(name, P_CHORUS); klarnet_cevap(name)
    if not DUZ: strings(name, 48)                             # düz düzende nakarat sonrasının tek rengi klarnet
pre("pre1"); chorus("chorus1"); post("post1")
# Kıta 2: tek gitarla chuck'lı tarama (solda) + parmakla gitar, davul ve 808 daha dolu
strum("verse2", "chuck", 70, tek=True); pick("verse2", "parmak", 60)
kicks("verse2", K_V2); claps("verse2", 80); hats("verse2", "8s" if DUZ else "8"); bass("verse2", P_LONG)
if DUZ: impact(SEC["verse2"][0] + 24, 0.3)           # soru satırında davul susar, cevap satırında geri gelir
pre("pre2"); chorus("chorus2", ikinci=True); post("post2")
# Köprü: sadece gitar ve ses; son iki ölçüde akor tutuşları (bII = Abmaj7, sonra D7)
nbr = SEC["bridge"][1]
pick("bridge", "parmak", 70, bars=range(0, nbr - 2)); pick("bridge", "tutus", 78, bars=[nbr - 2, nbr - 1])
chorus("chorus3", son=True)
# Kapanış: yarım zamanlı tarama, hafif davul; son satır a cappella (durak)
strum("tag", "yarim", 80, bars=[0, 1]); kicks("tag", [0], bars=[0, 1]); hats("tag", "8", bars=[0, 1]); bass("tag", P_LONG)
if "outro" in SEC:
    b_out = SEC["outro"][0]; motif(GP, b_out, 74); GP.olcu(b_out + 4, shape("Gm"), "tutus", v=66)
else:                                   # çıkış yoksa: çıplak son satırdan sonra tek akor çınlar
    b_son = SEC["tag"][0] + 4 * (SEC["tag"][1] - 1); GP.olcu(b_son, shape(SEC["tag"][2][-1]), "tutus", v=70)
# Akustik sürümün bası (ana sürümde 808 var)
for sec in ("verse1", "pre1", "chorus1", "post1", "verse2", "pre2", "chorus2", "post2", "chorus3", "tag"): acoustic_bass(sec)

# Durak pencereleri (vuruş): "tam" her şeyi susturur (vokal hariç), "davul" sadece ritmi
STOPS_FULL = [
    (line_beat("pre1", 1) + S.DURAK["pre"], SEC["chorus1"][0]),            # nakarat öncesinin son sözü çıplak
    (line_beat("pre2", 1) + S.DURAK["pre"], SEC["chorus2"][0]),
    (line_beat("bridge", len(SEC["bridge"][3]) - 1) + S.DURAK["bridge"], SEC["chorus3"][0]),   # köprünün son sözü çıplak
    # kapanışın son satırı a cappella: çıkış varsa oraya kadar, yoksa bir ölçü (sonra tek akor)
    (line_beat("tag", 1), SEC["outro"][0] if "outro" in SEC else line_beat("tag", 1) + 4),
]
if "son_nakarat" in S.DURAK:      # son nakaratın son satırında söz değişiyorsa duyulsun: orada müzik susar
    STOPS_FULL.append((line_beat("chorus3", len(SEC["chorus3"][3]) - 1) + S.DURAK["son_nakarat"], SEC["tag"][0]))
STOPS_DRUM = [(line_beat(sec, 0) + 6.0, line_beat(sec, 1)) for sec in ("chorus1", "chorus2", "chorus3")]
if DUZ:                        # düz ritimde nakarat kesintisiz akar; davul yalnız kıtalarda iki yerde susar
    STOPS_DRUM = [(SEC["verse1"][0] + 15, SEC["verse1"][0] + 16),      # kıta 1: ikinci beyitten önce bir vuruş nefes
                  (SEC["verse2"][0] + 16, SEC["verse2"][0] + 24)]      # kıta 2: soru satırı gitar ve sesle

# ---------- MIDI kanallarını örneklerle çal ----------
def render_events(events, sf2path, tag, program=0, gain="0.5"):
    mf = mido.MidiFile(type=1, ticks_per_beat=480); t = mido.MidiTrack(); mf.tracks.append(t)
    t.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(S.BPM), time=0))
    t.append(mido.Message("program_change", channel=0, program=program, time=0))
    evs = []
    for b, d, m, v in events:
        evs.append((b, 1, m, v)); evs.append((b + d, 0, m, 0))
    last = 0
    for b, on, m, v in sorted(evs, key=lambda e: (e[0], e[1])):
        tick = int(round(max(b, 0) * 480)); t.append(mido.Message("note_on" if on else "note_off", channel=0, note=m,
                                                                    velocity=v, time=max(0, tick - last))); last = tick
    mp, wp = os.path.join(TMP, f"u_{tag}.mid"), os.path.join(TMP, f"u_{tag}.wav")
    mf.save(mp)
    subprocess.run(["fluidsynth", "-ni", "-q", "-g", gain, "-R", "0", "-C", "0", "-r", str(FS), "-F", wp, sf2path, mp],
                   check=True, capture_output=True)
    y, _ = sf.read(wp, always_2d=True); y = y.mean(axis=1)
    return np.pad(y, (0, max(0, N - len(y))))[:N]

CHUCK = G.chuck_sesi(FS, rng)
def guitar_audio(g, tag):
    y = render_events(g.olaylar(), P_STEEL, tag, gain="0.6")
    for b, v in g.chucks:
        i = smp(b)
        if 0 <= i < N: j = min(N, i + len(CHUCK)); y[i:j] += CHUCK[:j - i] * 0.16 * v / 100
    return y

stems = {
    "gitarP": guitar_audio(GP, "gitarP"), "gitarL": guitar_audio(GL, "gitarL"), "gitarR": guitar_audio(GR, "gitarR"),
    "klarnet": render_events(EV["klarnet"], P_CLAR, "klarnet"),
    "yayli": render_events(EV["yayli"], P_GM, "yayli", program=48),
    "perk": render_events(EV["perk"], P_PERC, "perk"),
    "akbas": render_events(EV["akbas"], P_BASS, "akbas"),
    "kick": ST["kick"], "bas808": render_808(), "hat": ST["hat"], "snare": ST["snare"], "fx": ST["fx"],
}

# Bölüm dinamiği (dB): sadece gitar + vokal dinlense de her nakarata yükselmeli (referans_harman.md "susturma testi").
# Kanal kompresöründen SONRA uygulanır, yoksa kompresör farkı yer.
DYN = {
    "gitarP": {"intro": -3.5, "acilis": -3.0, "verse1": -2.5, "pre1": -1.5, "verse2": -3.0, "pre2": -2.0, "bridge": -3.0, "tag": -2.0, "outro": -2.5},
    "gitarL": {"pre1": -2.0, "chorus1": 2.0, "post1": 0.5, "verse2": -3.5, "pre2": -2.0, "chorus2": 2.0, "chorus3": 3.0, "tag": -2.0},
    "gitarR": {"pre1": -2.0, "chorus1": 2.0, "post1": 0.5, "verse2": -3.5, "pre2": -2.0, "chorus2": 2.0, "chorus3": 3.0, "tag": -2.0},
    # kıtada alt ses ve davul geride: nakarat girince şarkı gözle görülür biçimde büyüsün (ölçü: karisim_olc.py)
    "bas808": {"verse1": -4.0, "verse2": -3.0, "tag": -3.0},
    "kick": {"verse1": -2.5, "verse2": -1.5, "tag": -2.0},
}
def dyn_env(table, ramp=0.06):
    e = np.ones(N)
    for name, db in table.items():
        if name not in SEC: continue
        b0, n = SEC[name][0], SEC[name][1]
        e[smp(b0):smp(b0 + 4 * n)] = 10 ** (db / 20)
    k = int(ramp * FS); return np.convolve(e, np.ones(k) / k, "same")

def mute_env(windows, fade=0.012):
    e = np.ones(N); f = int(fade * FS)
    for a, b in windows:
        i, j = smp(a), smp(b)
        e[i:j] = 0; e[max(i - f, 0):i] *= np.linspace(1, 0, i - max(i - f, 0)); e[j:j + f] *= np.linspace(0, 1, len(e[j:j + f]))
    return e
E_FULL, E_DRUM = mute_env(STOPS_FULL), mute_env(STOPS_FULL + STOPS_DRUM)
for k in stems: stems[k] = stems[k] * (E_DRUM if k in ("kick", "bas808", "hat", "snare", "perk") else E_FULL)
# kick'e yer aç: 808 ve yaylılar kick vurunca kısılır (sidechain)
kenv = np.convolve(np.abs(stems["kick"]) > 0.05, np.ones(int(0.01 * FS)), "same") > 0
duck_curve = np.ones(N); idx = np.flatnonzero(np.diff(kenv.astype(int)) == 1)
dl = int(0.14 * FS); dshape = 1 - 0.55 * np.exp(-np.arange(dl) / (0.05 * FS))
for i in idx: duck_curve[i:i + dl] = np.minimum(duck_curve[i:i + dl], dshape[:len(duck_curve[i:i + dl])])
yayli_kuru = stems["yayli"].copy()             # akustik sürümde kick yok, yaylılar pompalamasın
stems["bas808"] *= duck_curve; stems["yayli"] *= 0.5 + 0.5 * duck_curve

# ---------- Kanal işlemleri, pan, yankı ----------
def proc(y, board): return board(y.astype(np.float32)[None, :], FS)[0]
GTR = lambda: Pedalboard([HighpassFilter(90), LowShelfFilter(220, -3.5), PeakFilter(1000, 2.5, 0.8), PeakFilter(3500, 2.0, 1), HighShelfFilter(10000, 2.0),
                          Compressor(-18, 3, 10, 120)])
CH = {   # kanal zinciri, pan (-1 sol, +1 sağ), yankı gönderimi
    "gitarP": (GTR(), -0.15, 0.20), "gitarL": (GTR(), -0.9, 0.14), "gitarR": (GTR(), 0.9, 0.14),
    "klarnet": (Pedalboard([HighpassFilter(200), PeakFilter(1500, 1.5, 1), Compressor(-18, 2.5, 10, 120)]), 0.25, 0.32),
    "yayli": (Pedalboard([HighpassFilter(150), LowpassFilter(9000), Chorus(rate_hz=0.4, depth=0.15, mix=0.3)]), 0.0, 0.4),
    "perk": (Pedalboard([HighpassFilter(200), Compressor(-16, 3, 3, 80)]), -0.1, 0.14),
    "akbas": (Pedalboard([HighpassFilter(35), LowpassFilter(4000), Compressor(-16, 3, 10, 150)]), 0.0, 0.0),
    "kick": (Pedalboard([HighpassFilter(30), Compressor(-10, 3, 5, 80)]), 0.0, 0.0),
    "bas808": (Pedalboard([HighpassFilter(28), Compressor(-12, 2, 10, 120)]), 0.0, 0.0),
    "hat": (Pedalboard([HighpassFilter(6000), HighShelfFilter(10000, 2)]), 0.3, 0.05),
    "snare": (Pedalboard([HighpassFilter(150), Compressor(-14, 3, 3, 90)]), 0.05, 0.16),
    "fx": (Pedalboard([HighpassFilter(30)]), 0.0, 0.25),
}
LEVEL = {"gitarP": -19, "gitarL": -20, "gitarR": -20, "klarnet": -21, "yayli": -26, "perk": -23, "akbas": -19,
         "kick": -17, "bas808": -16, "hat": -25, "snare": -25, "fx": -28}
if DUZ:   # dinleme ölçümü: hitlerde davul önde (mix'e göre ~-5 dB), eşlik çalgıları geride (~-12,5 dB)
    LEVEL.update({"gitarP": -20.0, "gitarL": -20.5, "gitarR": -20.5, "yayli": -28, "kick": -12.5, "bas808": -19.5, "snare": -15.0, "perk": -17.5, "hat": -26.5})
    # 17 Aralık denetimi: gitarlar geride ve dar kalıyordu (300-2000 Hz payı 0,15-0,19; hitlerde 0,26; yan/orta -14,6 dB; hitlerde -10,3)
    # 18 Aralık (2): vokal öne alınınca 90 Hz altı payı 0,30'a düştü (hitlerde 0,31-0,55), 90-300 Hz 0,32'ye çıktı (hitlerde 0,17-0,30).
    # Kullanıcının "altyapı baskın" dediği yer: orta vokale bırakıldı (ortadaki gitar 2,5 dB geri), yan gitarlar yerinde
    # (genişlik bantta kalsın), 808 ve kick 1,5 dB öne. Çift kayıt yalnız son nakarata çekilince (kanca satırı çıplak) ilk nakaratta
    # genişlik -12,5 dB'e indi (hitlerde -12,3 … -8,1): yan gitarlar 1,5 dB öne (0,5 dB yetmedi: -12,3).
    LEVEL.update({"gitarP": -22.5, "gitarL": -19.0, "gitarR": -19.0, "bas808": -18.0, "kick": -11.0})
ANA_DIS = ("akbas",)                                   # yalnız akustik sürümde
AKUSTIK = ("gitarP", "gitarL", "gitarR", "yayli", "klarnet", "akbas")
meter = pyln.Meter(FS)
IR_ODA = oda.ir_uret(os.path.join(TMP, "ir_oda.wav"), rt60=1.5)
IR_PLAKA = oda.ir_uret(os.path.join(TMP, "ir_plaka.wav"), rt60=2.0, on_gecikme_ms=28, parlaklik=0.85, erken=False)
rev = Pedalboard([HighpassFilter(250), Convolution(IR_ODA, mix=1.0)])
def wet_at(wet, dry, lu):
    """Yankı dönüşünü dry sinyalin 'lu' LU altına ayarla (Freeverb'li eski mix 7 LU'daydı ve yıkanmış duyuluyordu)."""
    lw, ld = meter.integrated_loudness(wet.T), meter.integrated_loudness(dry.T)
    return wet * 10 ** ((ld - lu - lw) / 20) if np.isfinite(lw) and np.isfinite(ld) else wet
def pan2(y, pan): return np.stack([y * np.sqrt(0.5 - pan / 2) * 1.414, y * np.sqrt(0.5 + pan / 2) * 1.414])

bus = np.zeros((2, N)); send = np.zeros((2, N)); ak_bus = np.zeros((2, N)); ak_send = np.zeros((2, N))
for k, y in stems.items():
    board, pan, rs = CH[k]
    y = proc(y, board)
    if k in DYN: y = y * dyn_env(DYN[k])
    l = meter.integrated_loudness(y)
    gain = 10 ** ((LEVEL[k] - l) / 20) if np.isfinite(l) else 1.0
    st = pan2(y * gain, pan)
    if k not in ANA_DIS: bus += st; send += st * rs
    if k in AKUSTIK:
        ak = st if k != "yayli" else pan2(proc(yayli_kuru, board) * gain, pan)
        if k == "akbas": ak = ak * 10 ** (1 / 20)        # akustikte bas biraz önde ama 90 Hz altını doldurmasın
        ak_bus += ak; ak_send += ak * rs
    if not TON: sf.write(os.path.join(TMP, f"kanal_{k}.wav"), st.T.astype(np.float32), FS)
bus += wet_at(rev(send.astype(np.float32), FS), bus, 11); ak_bus += wet_at(rev(ak_send.astype(np.float32), FS), ak_bus, 11)

def limit(x, lufs=None):
    """Tepe sınırlayıcı, 4 kat örneklemede (kick tıkı örnek arası tepeleri taşırıyordu).
    pedalboard Limiter eşiği 0 dBFS'e yükseltir; geri alıp tepeyi -2 dBFS'te tut.
    Limiter'ın ilk kademesi sessiz sinyali de 1-4 dB yükseltiyor: 'lufs' verilirse sonda
    yalnız aşağı doğru düzelt (tepeler yalnız alçalır)."""
    u = resample_poly(x.astype(np.float64), 4, 1, axis=-1).astype(np.float32)
    u = Limiter(threshold_db=-2.0, release_ms=80)(u, FS * 4) * 10 ** (-2.0 / 20)
    y = resample_poly(u, 1, 4, axis=-1).astype(np.float32)
    if lufs is not None:
        l = meter.integrated_loudness(y.T)
        if l > lufs: y = y * 10 ** ((lufs - l) / 20)
    return y

# tiktok.md §7: hitlerde 90 Hz altı enerji ~%62; telefonda duyulsun diye 6 kHz üstü biraz açık
master = Pedalboard([Compressor(-14, 2, 30, 200), LowShelfFilter(80, 1.0), HighShelfFilter(6000, 1.5)])
inst = master(bus.astype(np.float32), FS)
if TON:
    l = meter.integrated_loudness(inst.T); alt = limit(inst * 10 ** ((-12 - l) / 20), -12)
    path = os.path.join(TMP, f"altyapi_ton{TON:+d}.wav"); sf.write(path, alt[:, :END].T, FS)
    print("tamam:", path)
    if "VOKAL" not in os.environ: sys.exit(0)        # yalnız altyapı istendi (vokal_isle.py için)
ON = f"ton{TON:+d}" if TON else "orijinal"           # çıktı adlarının öneki

# ---------- Rehber vokal ----------
# Rehber ses: VOKAL=vokal_insan.wav verilirse sarkici.py'nin sesi (Piper), yoksa MBROLA
v, vfs = sf.read(os.path.join(TMP, os.environ.get("VOKAL", "vokal_orijinal.wav"))); v = resample_poly(v, FS, vfs)
v = np.pad(v, (0, max(0, N - len(v))))[:N].astype(np.float32)
if "VOKAL" in os.environ:   # sarkici.py'nin sesi: gövde (200 Hz) biraz açık, 3 kHz az; ince ve genizden duyulmasın
    # 18 Aralık: 117 hitte (kanallara ayrılmış) vokal 1-4 kHz'de geri kalanın ortanca +3,6 dB üstünde (çeyrekler +0,8 … +7,0);
    # rehberde -1,8 dB'di ve karışımda sözler seçilmiyordu (Gemini ve konuşma tanıma). 3 kHz +1,5 → +3,5 dB.
    # 18 Aralık (2): kullanıcı "altyapı baskın, ses stüdyoda kaydedilmiş gibi olsun" dedi. Hitlerin vokal kanalında seviye
    # oynaklığı ortanca 3,1 dB (çeyrekler 2,2-4,2), rehberde nakaratta 4,6 dB: iki kademe kompresör (hızlı tepe + yavaş tutkal).
    # Vokal 2,5 dB öne alınınca 3 kHz artırımı ve oyuk fazla geldi (2-6 kHz payı 0,07; hitlerde 0,02-0,06): 3 kHz +2, oyuk 3 dB.
    vchain = Pedalboard([HighpassFilter(100), LowShelfFilter(250, -5.5), Compressor(-24, 4, 2, 50), Compressor(-18, 2.5, 20, 200),
                         PeakFilter(1400, 2.0, 0.8), PeakFilter(3000, 1.0, 0.9), HighShelfFilter(9000, 1.5)])
else:
    vchain = Pedalboard([HighpassFilter(100), Compressor(-20, 3, 8, 100), PeakFilter(3000, 2.5, 1), HighShelfFilter(9000, 2)])
if "VOKAL" in os.environ: v = studyo.surucu(v, FS)   # fader'la vokal sürme (studyo.py)
v = vchain(v[None, :], FS)[0]
if "VOKAL" in os.environ: v = studyo.doygunluk(v, FS)   # paralel doygunluk, kuru sesin 14 LU altında
# Rehber ses her bölümde aynı güçle söylüyordu; gerçek şarkıcı kıtada kısar, nakaratta açar (kompresörden sonra uygulanır)
VDYN = {"acilis": -1.5, "verse1": -2.0, "pre1": -0.5, "verse2": -1.5, "pre2": -0.5, "bridge": -2.5, "chorus3": 0.5, "tag": -2.0}
v = v * dyn_env(VDYN)[:len(v)]
vst = np.stack([v, v])
vrev = Pedalboard([HighpassFilter(250), LowpassFilter(9000), Convolution(IR_PLAKA, mix=1.0)])(vst, FS)
vdel = Pedalboard([HighpassFilter(400), LowpassFilter(5000), Delay(delay_seconds=SPB, feedback=0.28, mix=1.0)])(vst, FS)
vox = vst + wet_at(vrev, vst, 13) + wet_at(vdel, vst, 20)
if "VOKAL" in os.environ:   # çift kayıt (yalnız son nakarat, kanca satırı hariç) ve satır sonu yankı atışları (studyo.py)
    Z = json.load(open(os.path.join(SONG_DIR, "zamanlama_orijinal.json"), encoding="utf-8"))
    CIFT_LU = float(os.environ.get("CIFT_LU", "9"))      # çift kaydın ana sesin kaç LU altında olduğu (60+ = yok)
    if CIFT_LU < 60: vox = vox + wet_at(studyo.cift(v, FS, studyo.cift_araliklari(Z)), vst, CIFT_LU)
    vox = vox + wet_at(studyo.atislar(vst, FS, SPB, studyo.son_heceler(Z)), vst, 12)

# Söz bandını vokale aç: ses varken altyapının ortasında (L+R) 1-4 kHz bandı OYUK_DB kadar iner (vokale bağlı dinamik eş., kanal kaydırma yok).
# Altyapı dosyası da aynı oyukla yazılır: rehberi açıp kapatınca altyapı değişmesin, kullanıcının sesi de aynı yere oturur.
OYUK_DB = float(os.environ.get("OYUK_DB", "3"))
inst = studyo.oyuk(inst, v, FS, OYUK_DB)

def finish(mix, path, lufs=-12.0):
    l = meter.integrated_loudness(mix.T); mix = mix * 10 ** ((lufs - l) / 20)
    lim = limit(mix)[:, :END]; l2 = meter.integrated_loudness(lim.T)
    extra = 10 ** (min(0.0, lufs - l2) / 20); mix = lim * extra
    wav = os.path.join(TMP, os.path.basename(path).replace(".mp3", ".wav")); sf.write(wav, mix.T, FS)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-b:a", "192k", path], check=True)
    return 10 ** ((lufs - l) / 20), extra
def mp3(x, name):
    wav = os.path.join(TMP, name + ".wav"); sf.write(wav, x.T, FS)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-b:a", "192k", os.path.join(out, name + ".mp3")], check=True)

out = os.path.join(SONG_DIR, "onizleme"); os.makedirs(out, exist_ok=True)
li, lv = meter.integrated_loudness(inst.T), meter.integrated_loudness(vox.T)
VOKAL_DB = float(os.environ.get("VOKAL_DB", "2.5"))   # 18 Aralık (2): "altyapı baskın"; hitlerin üst çeyreğine doğru
g, extra = finish(inst + vox * 10 ** ((li + VOKAL_DB - lv) / 20), os.path.join(out, ON + "_rehber_vokal.mp3"))
mp3(limit(inst * g)[:, :END] * extra, ON + "_altyapi")       # rehberli sürümle aynı kazanç: ses açıp kapatınca seviye zıplamasın
# Akustik sürüm taslağı (gitarlar + bas + yaylı + klarnet; davulsuz)
# akustik referans (referans_harman.md): gövde 90-300 Hz payı >= 0,5; alt bas (<90) davulsuz sürümde az olmalı
ak = Pedalboard([HighpassFilter(45), LowShelfFilter(90, -3.0), PeakFilter(200, 3.0, 0.8), Compressor(-16, 2, 20, 200),
                 HighShelfFilter(7000, -1.0)])(ak_bus.astype(np.float32), FS)
la = meter.integrated_loudness(ak.T); ak = limit(ak * 10 ** ((-14 - la) / 20), -14)[:, :END]
mp3(ak, "akustik_altyapi" if not TON else ON + "_akustik_altyapi")
json.dump({"duraklar": STOPS_FULL, "davul_duraklari": STOPS_DRUM}, open(os.path.join(TMP, "duraklar.json"), "w"))
print("tamam:", out)
