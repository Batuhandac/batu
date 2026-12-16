"""Senin ses kaydını şarkıya oturtur: hizalar, akort eder, efekt verir, altyapıyla karıştırır.

Kullanım:
  python3 vokal_isle.py <kayit.(m4a|mp3|wav|...)> <sarki_klasoru> [--tmp KLASOR] [--sertlik 0.7]
                        [--zaman] [--ton N] [--ad ornek]

Ne yapar:
  1. Kaydı şarkının zaman çizelgesine hizalar (kayda ne zaman bastığın önemli değil).
  2. Hangi tonda söylediğini bulur. Farklı bir tonda söylediysen altyapıyı senin tonuna kaydırır.
  3. Her notayı zamanlama dosyasındaki notaya akort eder. --sertlik 0 doğal, 1 tam autotune efekti.
  4. --zaman verilirse satır satır zamanlamayı da düzeltir (geç ya da erken girdiğin satırları kaydırır).
  5. Kompresör, EQ, reverb, delay ve nakaratlarda çift ses ekler, altyapıyla karıştırır.
  6. Satır satır rapor yazar: hangi satırda geç kaldın, hangi notalarda detone oldun.
Çıktı: <sarki>/onizleme/<ad>.mp3 ve <sarki>/onizleme/<ad>_rapor.md
Gerekenler: pip install pyworld pedalboard noisereduce pyloudnorm mido soundfile scipy; apt install ffmpeg fluidsynth
"""
import argparse, json, math, os, subprocess
import numpy as np
import pyworld as pw, pyloudnorm as pyln, noisereduce as nr, mido, soundfile as sf
from scipy.signal import correlate, resample_poly, find_peaks
from scipy.ndimage import uniform_filter1d
from pedalboard import (Pedalboard, HighpassFilter, Compressor, PeakFilter, HighShelfFilter,
                        Reverb, Delay, Limiter)

ap = argparse.ArgumentParser()
ap.add_argument("kayit"); ap.add_argument("sarki")
ap.add_argument("--tmp", default="/tmp")
ap.add_argument("--sertlik", type=float, default=0.7)
ap.add_argument("--zaman", action="store_true")
ap.add_argument("--ton", type=int, default=None)
ap.add_argument("--ad", default="senin_sesin_ornek")
A = ap.parse_args()

FS, FP, HOP = 44100, 5.0, 0.01           # örnekleme, WORLD çerçevesi (ms), hizalama çerçevesi (sn)
SF2 = "/usr/share/sounds/sf2/FluidR3_GM.sf2"
Z = json.load(open(os.path.join(A.sarki, "zamanlama_orijinal.json"), encoding="utf-8"))
BEAT = 60 / Z["bpm"]

def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(FS), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)

# ---------- 1. Kayıt: temizle, perde çıkar ----------
x = load(A.kayit)
x = x / (np.max(np.abs(x)) + 1e-9) * 0.9
x = nr.reduce_noise(y=x, sr=FS, stationary=True, prop_decrease=0.6)
x16 = resample_poly(x, 160, 441)
f0, tpos = pw.harvest(x16, 16000, f0_floor=65, f0_ceil=900, frame_period=FP)
sp = pw.cheaptrick(x, f0, tpos, FS)
apr = pw.d4c(x, f0, tpos, FS)
st = np.where(f0 > 0, 12 * np.log2(np.maximum(f0, 1) / 440) + 69, np.nan)   # yarım ses cinsinden
k = int(round(HOP * 1000 / FP))
su = st[::k]; vu = (~np.isnan(su)).astype(float)                            # 10 ms çerçeve

# ---------- 2. Beklenen melodi (şarkı zamanında) ----------
notes, lines = [], []
for li, ln in enumerate(Z["satirlar"]):
    ns = [(m, a, b) for sy in ln["syl"] for m, a, b in sy["n"]]
    notes += [(m, a, b, li) for m, a, b in ns]
    lines.append((ln["sec"], ln["text"], ns[0][1], ns[-1][2]))
NE = int((Z["sure"] + 10) / HOP)
se = np.full(NE, np.nan)
for m, a, b, _ in notes: se[int(a / HOP):int(b / HOP)] = m
ne = (~np.isnan(se)).astype(float)

def score(o, T, i0=0, i1=None, weight_miss=0.5):
    """Kullanıcı çerçevesi u -> şarkı çerçevesi u + o. Perde sınıfı uyumu (oktavdan bağımsız) - boşta ses cezası."""
    u = np.arange(len(su)); s = u + o
    ok = (s >= max(i0, 0)) & (s < min(i1 if i1 else NE, NE))
    u, s = u[ok], s[ok]
    both = (vu[u] > 0) & (ne[s] > 0)
    pc = 0.5 + 0.5 * np.cos(2 * np.pi * (su[u][both] - se[s][both] - T) / 12)
    miss = np.sum((vu[u] > 0) & (ne[s] == 0))
    return pc.sum() - weight_miss * miss

# Kaba hizalama: ses var/yok örüntüsü, sonra perde ile ince ayar
c = correlate(ne, vu, mode="full"); lags = np.arange(len(c)) - (len(vu) - 1)
peaks, _ = find_peaks(c, distance=int(0.5 / HOP)); peaks = peaks[np.argsort(c[peaks])[::-1][:8]]
best = (-1e18, 0, 0)
for p in peaks:
    for o in range(lags[p] - 30, lags[p] + 31, 2):
        for T in ([A.ton % 12] if A.ton is not None else range(12)):
            sc = score(o, T)
            if sc > best[0]: best = (sc, o, T)
_, O, T = best
for o in range(O - 3, O + 4):
    sc = score(o, T)
    if sc > best[0]: best = (sc, o, T)
_, O, T = best
TON = A.ton if A.ton is not None else ((T + 6) % 12) - 6                      # -6..+5 yarım ses
u = np.arange(len(su)); s = u + O; ok = (s >= 0) & (s < NE) & (vu > 0) & (ne[np.clip(s, 0, NE - 1)] > 0)
OKT = int(round(np.nanmedian(su[u[ok]] - se[s[ok]] - TON) / 12))
print(f"hizalama: kaydın {O * HOP:+.2f} sn kaydırıldı | ton: {TON:+d} yarım ses | oktav: {OKT:+d}")

# ---------- 3. Satır satır zamanlama ----------
shift = []                                                                   # sn, kullanıcı -> şarkı ek kayma
for sec, txt, ls, le in lines:
    i0, i1 = int((ls - 0.2) / HOP), int((le + 0.2) / HOP)
    base = score(O, T, i0, i1, 0.8)
    bd, bs = 0, base
    for d in range(-40, 41, 2):
        sc = score(O + d, T, i0, i1, 0.8)
        if sc > bs + 3: bd, bs = d, sc
    shift.append(bd * HOP)

# ---------- 4. Akort ----------
corr = np.full(len(f0), np.nan)
acc_before = []
for m, a, b, li in notes:
    ua, ub = a - O * HOP - shift[li], b - O * HOP - shift[li]                # notayı gerçekte söylediğin an
    i0, i1 = int((ua + 0.02) / (FP / 1000)), int((ub - 0.01) / (FP / 1000))
    if i1 <= i0 or i0 < 0 or i1 > len(f0): continue
    seg = st[i0:i1]; v = ~np.isnan(seg)
    if v.sum() < 3: acc_before.append((li, None)); continue
    tgt = m + TON + 12 * OKT
    mid = seg[int(len(seg) * .2):max(int(len(seg) * .8), int(len(seg) * .2) + 1)]
    med = np.nanmedian(mid) if np.any(~np.isnan(mid)) else np.nanmedian(seg)
    acc_before.append((li, 100 * (med - tgt)))
    corr[i0:i1][v] = A.sertlik * (tgt - seg[v]) + (1 - A.sertlik) * (tgt - med)
voiced = f0 > 0
# notaların dışındaki sesli çerçeveler: komşu notalardan ara değer, hiç nota yoksa dokunma
idx = np.arange(len(f0)); runs = np.split(idx[voiced], np.where(np.diff(idx[voiced]) > 1)[0] + 1)
for r in runs:
    if len(r) == 0: continue
    cr = corr[r]; good = ~np.isnan(cr)
    corr[r] = np.interp(r, r[good], cr[good]) if good.any() else 0.0
corr = np.nan_to_num(np.clip(corr, -7, 7))
corr = uniform_filter1d(corr, size=3 if A.sertlik >= 0.8 else 8)
f0n = np.where(voiced, f0 * 2 ** (corr / 12), 0.0)

def synth(f, cents=0.0):
    y = pw.synthesize(np.where(f > 0, f * 2 ** (cents / 1200), 0.0), sp, apr, FS, FP)
    return y[:len(x)] if len(y) >= len(x) else np.pad(y, (0, len(x) - len(y)))
lead_u = synth(f0n)

# ---------- 5. Şarkı zamanına yerleştir ----------
N = int((Z["sure"] + 6) * FS)
def place(sig_u):
    out = np.zeros(N); fade = int(0.015 * FS)
    if not A.zaman:
        o = int(round(O * HOP * FS))
        s0, u0 = max(o, 0), max(-o, 0); n = min(N - s0, len(sig_u) - u0)
        if n > 0: out[s0:s0 + n] = sig_u[u0:u0 + n]
        return out
    # satır bölgeleri: sınırlar satır arası boşlukların ortası
    bounds = [0.0] + [(lines[i][3] + lines[i + 1][2]) / 2 for i in range(len(lines) - 1)] + [N / FS]
    for i in range(len(lines)):
        r0, r1 = bounds[i] - 0.015, bounds[i + 1] + 0.015
        d = shift[i]
        a0, a1 = int(max(r0, 0) * FS), int(min(r1, N / FS) * FS)
        b0 = a0 - int(round((O * HOP + d) * FS))
        seg = np.zeros(a1 - a0)
        lo, hi = max(b0, 0), min(b0 + (a1 - a0), len(sig_u))
        if hi > lo: seg[lo - b0:hi - b0] = sig_u[lo:hi]
        w = np.ones(len(seg)); w[:fade] = np.linspace(0, 1, fade); w[-fade:] = np.linspace(1, 0, fade)
        out[a0:a1] += seg * w
    return out
lead = place(lead_u)

# Nakaratlarda çift ses (±8 cent, 12/20 ms gecikme), iki yana
chorus_mask = np.zeros(N)
for sec, txt, ls, le in lines:
    if "akarat" in sec or sec == "Kapanış":
        chorus_mask[int((ls - 0.1) * FS):int((le + 0.3) * FS)] = 1
chorus_mask = uniform_filter1d(chorus_mask, int(0.05 * FS))
dl = place(synth(f0n, +8)); dr = place(synth(f0n, -8))
dl = np.roll(dl, int(0.012 * FS)) * chorus_mask; dr = np.roll(dr, int(0.020 * FS)) * chorus_mask

chain = Pedalboard([HighpassFilter(90), Compressor(threshold_db=-22, ratio=3.5, attack_ms=5, release_ms=90),
                    PeakFilter(250, -2.0, 1.0), PeakFilter(3200, 3.0, 0.9), HighShelfFilter(9000, 2.5),
                    Compressor(threshold_db=-12, ratio=2, attack_ms=2, release_ms=60)])
lead = chain(lead.astype(np.float32), FS)
dl = chain(dl.astype(np.float32), FS); dr = chain(dr.astype(np.float32), FS)
dry = np.stack([lead + 0.35 * dl, lead + 0.35 * dr])
send = np.stack([lead, lead]).astype(np.float32)
rev = Pedalboard([HighpassFilter(200), Reverb(room_size=0.6, damping=0.5, wet_level=1.0, dry_level=0.0, width=1.0)])(send, FS)
dly = Pedalboard([HighpassFilter(300), Delay(delay_seconds=BEAT, feedback=0.3, mix=1.0)])(send, FS)
vox = dry + 0.22 * rev + 0.10 * dly

# ---------- 6. Altyapı (gerekirse senin tonuna kaydırılmış) ----------
mid_in = os.path.join(A.sarki, "midi", "orijinal_altyapi.mid")
mf = mido.MidiFile(mid_in)
if TON:
    for tr in mf.tracks:
        for msg in tr:
            if msg.type in ("note_on", "note_off") and msg.channel != 9: msg.note = max(0, min(127, msg.note + TON))
mid_t = os.path.join(A.tmp, "altyapi_ton.mid"); mf.save(mid_t)
bw = os.path.join(A.tmp, "altyapi_ton.wav")
subprocess.run(["fluidsynth", "-ni", "-q", "-g", "0.7", "-R", "1", "-C", "1", "-r", str(FS), "-F", bw, SF2, mid_t],
               check=True, capture_output=True)
back, bfs = sf.read(bw, always_2d=True); back = back.T
back = np.pad(back, ((0, 0), (0, max(0, N - back.shape[1]))))[:, :N]

meter = pyln.Meter(FS)
lb = meter.integrated_loudness(back.T); lv = meter.integrated_loudness(vox.T)
vox = vox * 10 ** ((lb + 1.5 - lv) / 20)
mix = back + vox
lm = meter.integrated_loudness(mix.T)
mix = (mix * 10 ** ((-14 - lm) / 20)).astype(np.float32)
mix = Limiter(threshold_db=-1.5, release_ms=100)(mix, FS) * 10 ** (-1.5 / 20)   # Limiter eşiği 0 dBFS'e yükseltir; geri al
end = int(min(N, (Z["sure"] + 4) * FS)); mix = mix[:, :end]
outdir = os.path.join(A.sarki, "onizleme"); os.makedirs(outdir, exist_ok=True)
wav = os.path.join(A.tmp, A.ad + ".wav"); sf.write(wav, mix.T, FS)
mp3 = os.path.join(outdir, A.ad + ".mp3")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-b:a", "192k", mp3], check=True)
sf.write(os.path.join(A.tmp, A.ad + "_vokal.wav"), vox.T, FS)

# ---------- 7. Rapor ----------
R = [f"# Kayıt raporu: {os.path.basename(A.kayit)}", "",
     f"- **Hizalama:** kayıt şarkıya göre {O * HOP:+.2f} sn kaydırıldı.",
     f"- **Ton:** {'şarkının tonunda söylemişsin' if TON == 0 else f'{TON:+d} yarım ses farklı söylemişsin; altyapıyı senin tonuna kaydırdım'}.",
     f"- **Oktav:** " + ("yazılan melodinin oktavında." if OKT == 0 else f"yazılan melodinin {abs(OKT)} oktav {'altında' if OKT < 0 else 'üstünde'}."),
     f"- **Akort sertliği:** {A.sertlik} (0 doğal, 1 tam autotune). Satır zamanlaması {'düzeltildi' if A.zaman else 'olduğu gibi bırakıldı'}.", "",
     "| Satır | Bölüm | Zamanlama | Notalar ±50 cent içinde (akorttan önce) | En kötü nota |", "|---|---|---|---|---|"]
tot_ok = tot = 0
for i, (sec, txt, ls, le) in enumerate(lines):
    vals = [v for li, v in acc_before if li == i and v is not None]
    if not vals: R.append(f"| {txt} | {sec} | — | söylenmemiş | — |"); continue
    okn = sum(abs(v) <= 50 for v in vals); tot_ok += okn; tot += len(vals)
    d = -shift[i] * 1000
    tm = "tam" if abs(d) < 60 else (f"{d:.0f} ms geç" if d > 0 else f"{-d:.0f} ms erken")
    worst = max(vals, key=abs)
    R.append(f"| {txt} | {sec} | {tm} | {okn}/{len(vals)} | {worst:+.0f} cent |")
R += ["", f"**Toplam:** {tot_ok}/{tot} nota akorttan önce ±50 cent içindeydi." if tot else "**Hiç nota eşleşmedi.**"]
open(os.path.join(outdir, A.ad + "_rapor.md"), "w", encoding="utf-8").write("\n".join(R) + "\n")
print("\n".join(R[-1:])); print("çıktı:", mp3)
