# 22 Aralık: "hâlâ bi yavanlık var, o ses flütte değil galiba". Kanca ezgisini (imza.KANCA) dışarıda, üç ayrı tınıda çalar;
# çıktı hype.py'ye KANCA_WAV=<dosya> ile verilir (stereo, şarkının 0. saniyesinden, 4 ölçülük giriş düzeninde).
#   vokal : kullanıcının kendi kaydından tutulan bir "ah" ünlüsü, PSOLA ile her notaya çekilir (formant korunur), kısa kesilir
#           (vokal chop). Kendi söylediği oktavda, üstüne hafif bir oktav yukarı katman; plaka yankı ve noktalı sekizlik gecikme.
#   pluck : sentez (iki hafif akortsuz testere + kare, süzgeç zarfı), bir oktav aşağı gövde katmanı, koro, gecikme, yankı.
#   piyano: UprightPianoKW (FreePats) + lo-fi (bant daraltma, ağır titreme, doygunluk, çok alçak plak cızırtısı).
# Örnekler ve kayıt depoya girmez. Kullanım:
#   kanca_tini.py <vokal|pluck|piyano> <A|B> <çıkış.wav> [--kayit W.wav --bas SN --bit SN --kayit_nota MIDI] [--sf2 piyano.sf2]
import argparse, os, subprocess, tempfile, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
import imza as IM, oda
ap = argparse.ArgumentParser()
ap.add_argument("tini"); ap.add_argument("kanca"); ap.add_argument("cikis")
ap.add_argument("--kayit"); ap.add_argument("--bas", type=float); ap.add_argument("--bit", type=float)
ap.add_argument("--oktav", type=int, default=-24, help="vokal: yazılı notadan kaç yarım ses (kendi söylediği oktav)")
ap.add_argument("--sf2"); ap.add_argument("--bolumler", default="giris,ara,post1,post2", help="kancanın çalacağı yerler")
ap.add_argument("--sure", type=float, default=185.0)
A = ap.parse_args()
FS, BPM = 44100, 94; SPB = 60 / BPM; N = int(A.sure * FS)
SEC = {"intro": 0, "ara": 32, "post1": 112, "post2": 200}                    # 4 ölçülük giriş düzeni (vuruş)
NOTA = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5, "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}
def midi(nt): return 12 * (int(nt[-1]) + 1) + NOTA[nt[:-1]]
rng = np.random.default_rng(74)
EV = []                                                                     # (sn, süre sn, midi, hız 0-1)
yer = A.bolumler.split(",")
if "giris" in yer:
    for x, d, nt in IM.KANCA[A.kanca]: EV.append(((SEC["intro"] + x) * SPB + (rng.normal(0, 0.004) if x else 0), d * SPB, midi(nt), 0.8 if x < 8 else 0.92))
for nm, ofs, v in (("ara", 0, 0.85), ("post1", 8, 0.78), ("post2", 8, 0.85)):
    if nm in yer:
        for x, d, nt in IM.KANCA_ARA[A.kanca]: EV.append(((SEC[nm] + ofs + x) * SPB + rng.normal(0, 0.004), d * SPB, midi(nt), v))
out = np.zeros((2, N))
def bp(y, lo, hi, o=2):
    if lo and hi: s = butter(o, [lo, hi], "band", fs=FS, output="sos")
    elif lo: s = butter(o, lo, "high", fs=FS, output="sos")
    else: s = butter(o, hi, "low", fs=FS, output="sos")
    return sosfilt(s, y, axis=-1)
def gecikme(st, sn, geri=0.3, karisim=0.22, ping=True):
    d = int(sn * FS); y = np.zeros_like(st); buf = st.copy()
    for k in range(1, 6):
        buf = bp(buf, 300, 6000) * geri if k > 1 else bp(buf, 300, 6000)
        sh = np.zeros_like(st); sh[:, d * k:] = buf[:, :-d * k] if d * k < st.shape[1] else 0
        if ping and k % 2: sh = sh[::-1]
        y += sh * (geri ** (k - 1))
    return st + karisim * y
def yanki(st, karisim=0.2, rt=1.4):
    p = os.path.join(tempfile.gettempdir(), f"kt_ir_{rt}.wav"); ir = oda.ir_uret(p, rt60=rt, on_gecikme_ms=24, parlaklik=0.8, erken=False)
    ir = np.asarray(ir); ir = ir if ir.ndim == 2 and ir.shape[0] == 2 else sf.read(p, always_2d=True)[0].T
    w = np.stack([fftconvolve(st[c], ir[c])[:st.shape[1]] for c in range(2)])
    w *= np.sqrt(np.mean(st ** 2) / (np.mean(w ** 2) + 1e-12))
    return st + karisim * w
def doygun(y, sur=2.5): pk = np.percentile(np.abs(y), 99.7) + 1e-9; return np.tanh(sur * y / pk) * pk / sur * (1 + 0.0)
def mod_gec(x, ms, sap, hz, faz=0.0):
    n = len(x); t = np.arange(n) / FS; d = (ms + sap * np.sin(2 * np.pi * hz * t + faz)) * FS / 1000
    i = np.arange(n) - d; i0 = np.clip(np.floor(i).astype(int), 0, n - 2); fr = i - np.floor(i); return x[i0] * (1 - fr) + x[i0 + 1] * fr
def zarf(n, atak, birak):
    e = np.ones(n); a, r = min(int(atak * FS), n // 2), min(int(birak * FS), n // 2)
    if a: e[:a] = np.linspace(0, 1, a)
    if r: e[-r:] *= np.linspace(1, 0, r) ** 1.5
    return e

if A.tini == "vokal":
    import parselmouth
    from parselmouth.praat import call
    x, fs0 = sf.read(A.kayit, always_2d=True); assert fs0 == FS; x = x.mean(1)[int(A.bas * FS):int(A.bit * FS)]
    snd = parselmouth.Sound(x, FS); man = call(snd, "To Manipulation", 0.01, 65, 600)
    pp = call(man, "Extract pulses"); n_ = call(pp, "Get number of points")
    t = np.array([call(pp, "Get time from index", i) for i in range(1, n_ + 1)]); per = np.diff(t); mid = (t[1:] + t[:-1]) / 2
    ok = (per > 1 / 600) & (per < 1 / 65); hz0 = 1 / per[ok]; tm = mid[ok]
    m0 = 69 + 12 * np.log2(hz0 / 440); dog = m0 - np.convolve(m0, np.ones(15) / 15, "same")   # doğal kıpırtı (titreşim) kalır
    cache = {}
    def cek(hedef):
        if hedef in cache: return cache[hedef]
        man2 = call(snd, "To Manipulation", 0.01, 65, 600); yeni = call("Create PitchTier", "p", 0, len(x) / FS)
        for t_, dm in zip(tm, dog): call(yeni, "Add point", float(t_), float(440 * 2 ** ((hedef + 0.6 * dm - 69) / 12)))
        call([yeni, man2], "Replace pitch tier")
        y = np.asarray(call(man2, "Get resynthesis (overlap-add)").values[0])[:len(x)]
        cache[hedef] = y; return y
    L = np.zeros(N); R = np.zeros(N); U = np.zeros(N)
    bas0 = int(0.04 * FS)
    for k, (s, d, m, v) in enumerate(EV):
        n = int((d + 0.09) * FS); i0 = int(s * FS)
        for hedef, buf, g in ((m + A.oktav, (L, R), 1.0), (m + A.oktav + 12, (U,), 0.0)):
            y = cek(hedef); j0 = bas0 + int((k * 0.137 % 0.5) * FS)               # her notada ünlünün başka bir yerinden
            seg = y[j0:j0 + n]
            if len(seg) < n: seg = np.pad(seg, (0, n - len(seg)))
            seg = seg * zarf(n, 0.008, 0.07) * v
            for b_ in buf: b_[i0:i0 + n] += seg
    l2 = mod_gec(L, 9, 0.6, 0.27); r2 = mod_gec(R, 14, 0.6, 0.33, 1.3)
    st = np.stack([L + 0.35 * r2, R + 0.35 * l2]) + 0.28 * np.stack([U, U])
    st = bp(st, 140, 9000); st = 0.8 * st + 0.2 * doygun(st)
    st = gecikme(st, SPB * 0.75, 0.32, 0.2); st = yanki(st, 0.3, 1.6)
elif A.tini == "pluck":
    def tel(f, n, v):
        t = np.arange(n) / FS; ph = lambda c: (f * 2 ** (c / 1200) * t) % 1.0
        y = (2 * ph(7) - 1) + (2 * ph(-7) - 1) + 0.35 * np.sign(np.sin(2 * np.pi * f * 0.5 * t))
        kes = 1100 + 6000 * np.exp(-t / 0.11)                                # süzgeç zarfı: blok blok iki kutuplu alçak geçiren
        o = np.zeros(n); blk = 64; zi = None
        for b in range(0, n, blk):
            s = butter(2, min(kes[b], FS * 0.45), "low", fs=FS, output="sos")
            from scipy.signal import sosfilt_zi
            if zi is None: zi = sosfilt_zi(s) * 0
            o[b:b + blk], zi = sosfilt(s, y[b:b + blk], zi=zi)
        a = np.exp(-t / 0.32) * 0.85 + 0.15; return o * a * zarf(n, 0.003, 0.08) * v
    L = np.zeros(N); R = np.zeros(N)
    for s, d, m, v in EV:
        n = int((d + 0.25) * FS); i0 = int(s * FS); f = 440 * 2 ** ((m - 69) / 12)
        y = tel(f, n, v) + 0.45 * tel(f / 2, n, v); L[i0:i0 + n] += y; R[i0:i0 + n] += y
    st = np.stack([L + 0.5 * mod_gec(R, 11, 1.2, 0.4), R + 0.5 * mod_gec(L, 16, 1.2, 0.5, 1.0)])
    st = bp(st, 160, 11000); st = gecikme(st, SPB * 0.75, 0.35, 0.28); st = yanki(st, 0.22, 1.4)
elif A.tini == "piyano":
    import mido
    mf = mido.MidiFile(type=1, ticks_per_beat=480); tr = mido.MidiTrack(); mf.tracks.append(tr)
    tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(BPM), time=0))
    ev = []
    for s, d, m, v in EV:
        for mm, vv in ((m, v), (m + 12, v * 0.55)):
            ev.append((s, 1, mm, int(96 * vv))); ev.append((s + min(d * 1.1, d + 0.25), 0, mm, 0))
    ev.sort(key=lambda e: (e[0], e[1])); last = 0
    for s, on, mm, vv in ev:
        tk = int(round(s / SPB * 480)); tr.append(mido.Message("note_on" if on else "note_off", note=mm, velocity=vv, time=tk - last)); last = tk
    d_ = tempfile.mkdtemp(); mp, wp = os.path.join(d_, "k.mid"), os.path.join(d_, "k.wav"); mf.save(mp)
    subprocess.run(["fluidsynth", "-ni", "-q", "-g", "0.6", "-R", "0", "-C", "0", "-r", str(FS), "-F", wp, A.sf2, mp], check=True, capture_output=True)
    y, _ = sf.read(wp, always_2d=True); y = y.T; st = np.zeros((2, N)); st[:, :min(N, y.shape[1])] = y[:, :N]
    st = np.stack([mod_gec(st[0], 6, 0.9, 0.55), mod_gec(st[1], 6, 0.9, 0.55, 0.2)])   # teyp titremesi
    st = bp(st, 170, 4800); st = 0.7 * st + 0.3 * doygun(st, 3.0)
    cz = np.zeros(N); r_ = np.random.default_rng(3); idx = r_.integers(0, N, int(A.sure * 9)); cz[idx] = r_.normal(0, 1, len(idx))
    cz = bp(cz, 1500, 9000); var = np.zeros(N)
    for s, d, m, v in EV: var[int(s * FS):int((s + d + 1.0) * FS)] = 1.0
    st = st + 0.004 * np.stack([cz, cz]) * var * np.sqrt(np.mean(st ** 2)) / (np.sqrt(np.mean(cz ** 2)) + 1e-12) * 25
    st = yanki(st, 0.18, 1.2)
else: raise SystemExit("tını: vokal | pluck | piyano")
st = st / (np.max(np.abs(st)) + 1e-9) * 0.5
sf.write(A.cikis, st.T.astype(np.float32), FS, subtype="FLOAT"); print(A.cikis, A.tini, len(EV), "nota")
