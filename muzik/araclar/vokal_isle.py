"""Senin ses kaydını şarkıya oturtur: hizalar, akort eder, efekt verir, altyapıyla karıştırır.

Kullanım:
  python3 vokal_isle.py <kayit.(m4a|mp3|wav|...)> <sarki_klasoru> --ornekler KLASOR [--tmp KLASOR]
                        [--esik 25] [--kalan 8] [--sertlik 0] [--zaman] [--ton N] [--ad ornek] [--cikti KLASOR] [--klip]
                        [--kayma SN] [--ust 350] [--vokal_db 0]

Ne yapar:
  1. Kaydı şarkının zaman çizelgesine hizalar (kayda ne zaman bastığın önemli değil).
  2. Hangi tonda söylediğini bulur. Farklı bir tonda söylediysen altyapıyı senin tonuna kaydırır.
  3. Akort, varsayılan olarak doğal (tiktok.md §7: hit vokallerin %51'i ızgarada, demomuz %77-82):
     yalnızca --esik centten fazla kaymış notalar düzeltilir ve onlar da tam ortaya değil --kalan cent
     yakınına çekilir. Nota içindeki kayış, düşüş, titreme korunur; dokunulmayan notalar senin gerçek
     kaydındır (yeniden sentezlenmez). --sertlik 1 bilerek "autotune efekti" ister.
  4. --zaman verilirse satır satır zamanlamayı da düzeltir (geç ya da erken girdiğin satırları kaydırır).
  5. Rehber sesle aynı stüdyo işlemleri (studyo.py): vokal sürme, kompresör, EQ, paralel doygunluk, reverb, delay,
     satır sonu yankı atışları; ses varken altyapının ortasında söz bandı (1-4 kHz) 3 dB iner. Çift ses yalnızca son
     nakaratta ve kanca satırlarının ("Utanmasam ...") altında değil. Gürültü azaltma hafif: nefes ve hırıltı kalır.
     Altyapı uretim.py'nin gerçek enstrümanlı altyapısıdır; farklı tonda söylediysen o tonda yeniden üretilir.
  6. Satır satır rapor yazar: hangi satırda geç kaldın, hangi notalarda detone oldun.
Çıktı: <cikti>/<ad>.mp3 ve <cikti>/<ad>_rapor.md. --cikti verilmezse --tmp klasörüne yazılır: ses kaydı ve ondan
       üretilen her şey depo dışında kalmalı (depo herkese açık). --klip yalnız söylediğin yeri verir (ör. tek nakarat).
Gerekenler: pip install pyworld pedalboard noisereduce pyloudnorm mido soundfile scipy; apt install ffmpeg fluidsynth
            (altyapı için uretim.py ve ornekleri_indir.sh)
Sonra kontrol: rapor ızgarada kalan ses oranını yazar; hedef %45-65 (hit aralığı).
"""
import argparse, json, math, os, subprocess
import numpy as np
import pyworld as pw, pyloudnorm as pyln, noisereduce as nr, soundfile as sf
from scipy.signal import correlate, resample_poly, find_peaks
from scipy.ndimage import uniform_filter1d
import studyo   # rehber sesle aynı stüdyo işlemleri (vokal sürme, doygunluk, çift kayıt, yankı atışları, oyuk)
from pedalboard import (Pedalboard, HighpassFilter, Compressor, PeakFilter, HighShelfFilter,
                        LowShelfFilter, Reverb, Delay, Limiter)

ap = argparse.ArgumentParser()
ap.add_argument("kayit"); ap.add_argument("sarki")
ap.add_argument("--tmp", default="/tmp")
ap.add_argument("--ornekler", required=True, help="ornekleri_indir.sh'in indirdiği klasör")
ap.add_argument("--esik", type=float, default=25, help="bu kadar centten az kaymış notalara dokunma")
ap.add_argument("--kalan", type=float, default=8, help="düzeltilen notayı ortadan bu kadar cent uzakta bırak")
ap.add_argument("--sertlik", type=float, default=0.0, help="0 doğal; 1 tam autotune efekti (her notaya uygulanır)")
ap.add_argument("--sertlik_nakarat", type=float, default=None, help="yalnız nakaratlarda bu sertlik (ör. 0,9: Çakal'daki gibi belirgin autotune; kıtalar --sertlik ile doğal kalır)")
ap.add_argument("--altyapi", default=None, help="hazır altyapı wav'ı (ör. hype.py'nin <gecici>/hype_altyapi_ton+2.wav'ı); verilmezse uretim.py'ninki")
ap.add_argument("--zaman", action="store_true")
ap.add_argument("--ton", type=int, default=None)
ap.add_argument("--ad", default="senin_sesin_ornek")
ap.add_argument("--cikti", default=None, help="çıktı klasörü; verilmezse --tmp (depo dışı)")
ap.add_argument("--klip", action="store_true", help="yalnız söylenen bölgeyi ver (iki ölçü önce, bir ölçü sonra)")
ap.add_argument("--kayma", type=float, default=None,
                help="kaydın 0. saniyesi şarkının kaçıncı saniyesi (elle hizalama; olduğu gibi kullanılır). "
                     "Melodiyi serbest söylediysen otomatik hizalama yanlış nakarata oturabilir")
ap.add_argument("--ust", type=float, default=350, help="bu kadar centten fazla kayan notaya dokunma (başka nota söylenmiş say)")
ap.add_argument("--surucu", type=float, default=0.0, help="vokal sürme gücü (0 kapalı, 1 tam). Telefon kaydı zaten seviyeli (otomatik kazanç); ilk kayıtta sürme oynaklığı hit bandının (2,2-4,2 dB) üstüne çıkardı. Stüdyo kaydında 0,5 dene")
ap.add_argument("--soz_db", type=float, default=0.0, help="söz bandını (1,4 ve 3,2 kHz) bu kadar dB aç, 250 Hz altını o kadar kıs (kalın, alçak kayıtta 2-3; kontrol: söz bandında vokal hitlerde altyapının ortanca 3,6 dB üstünde)")
ap.add_argument("--oyuk", type=float, default=3.0, help="ses varken altyapının ortasında 1-4 kHz'i bu kadar dB indir")
ap.add_argument("--vokal_db", type=float, default=0.0, help="vokali bu kadar dB aç (eksi: kıs). Temel: altyapının 2,5 LU üstü, rehberle aynı. Kontrol: vokal − geri kalan hitlerde -4,8 … -0,9 dB (araclar/dinle/vokal_olc.py)")
A = ap.parse_args()

FS, FP, HOP = 44100, 5.0, 0.01           # örnekleme, WORLD çerçevesi (ms), hizalama çerçevesi (sn)
HERE = os.path.dirname(os.path.abspath(__file__))
Z = json.load(open(os.path.join(A.sarki, "zamanlama_orijinal.json"), encoding="utf-8"))
BEAT = 60 / Z["bpm"]

def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(FS), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)

# ---------- 1. Kayıt: temizle, perde çıkar ----------
x = load(A.kayit)
x = x / (np.max(np.abs(x)) + 1e-9) * 0.9
x = nr.reduce_noise(y=x, sr=FS, stationary=True, prop_decrease=0.4)   # yalnız oda uğultusu; nefes kalsın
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
adaylar = ([[int(round(A.kayma / HOP))]] if A.kayma is not None                # elle verilen kayma olduğu gibi kullanılır
           else [range(lags[p] - 30, lags[p] + 31, 2) for p in peaks])
for aralik in adaylar:
    for o in aralik:
        for T in ([A.ton % 12] if A.ton is not None else range(12)):
            sc = score(o, T)
            if sc > best[0]: best = (sc, o, T)
_, O, T = best
for o in (range(O - 3, O + 4) if A.kayma is None else []):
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
GAM = {(7 + TON + d) % 12 for d in (0, 2, 3, 5, 7, 8, 10, 11)}            # şarkının gamı (Sol minör + yeden), senin tonunda
acc_before, touched, skipped = [], 0, 0
for m, a, b, li in notes:
    ua, ub = a - O * HOP - shift[li], b - O * HOP - shift[li]                # notayı gerçekte söylediğin an
    i0, i1 = int((ua + 0.02) / (FP / 1000)), int((ub - 0.01) / (FP / 1000))
    if i1 <= i0 or i0 < 0 or i1 > len(f0): continue
    seg = st[i0:i1]; v = ~np.isnan(seg)
    if v.sum() < 3: acc_before.append((li, None)); continue
    tgt = m + TON + 12 * OKT
    mid = seg[int(len(seg) * .2):max(int(len(seg) * .8), int(len(seg) * .2) + 1)]
    med = np.nanmedian(mid) if np.any(~np.isnan(mid)) else np.nanmedian(seg)
    dev = 100 * (med - tgt); acc_before.append((li, dev))
    sert = A.sertlik_nakarat if A.sertlik_nakarat is not None and lines[li][0] in ("Nakarat", "Son nakarat") else A.sertlik
    if abs(dev) > A.ust:                     # büyük olasılıkla perde izleme hatası ya da bilerek başka nota
        if sert >= 0.5 and abs(dev) < 700:   # autotune gibi: yazılı notaya değil, gamdaki en yakın notaya çek
            q = int(round(med)); hedef = min((c for c in (q - 1, q, q + 1) if c % 12 in GAM), key=lambda c: abs(c - med))
            corr[i0:i1][v] = sert * (hedef - seg[v]); touched += 1; continue
        corr[i0:i1][v] = 0.0; skipped += 1; continue
    if sert == 0 and abs(dev) <= A.esik:
        corr[i0:i1][v] = 0.0; continue
    note_shift = -(dev - np.sign(dev) * min(abs(dev), A.kalan)) / 100   # ortaya değil, --kalan cent yakınına
    corr[i0:i1][v] = sert * (tgt - seg[v]) + (1 - sert) * note_shift
    touched += 1
voiced = f0 > 0
# notaların dışındaki sesli çerçeveler: komşu notalardan ara değer, hiç nota yoksa dokunma
idx = np.arange(len(f0)); runs = np.split(idx[voiced], np.where(np.diff(idx[voiced]) > 1)[0] + 1)
for r in runs:
    if len(r) == 0: continue
    cr = corr[r]; good = ~np.isnan(cr)
    corr[r] = np.interp(r, r[good], cr[good]) if good.any() else 0.0
corr = np.nan_to_num(np.clip(corr, -7, 7))
corr = uniform_filter1d(corr, size=3 if max(A.sertlik, A.sertlik_nakarat or 0) >= 0.8 else 8)
f0n = np.where(voiced, f0 * 2 ** (corr / 12), 0.0)

def synth(f, cents=0.0):
    y = pw.synthesize(np.where(f > 0, f * 2 ** (cents / 1200), 0.0), sp, apr, FS, FP)
    return y[:len(x)] if len(y) >= len(x) else np.pad(y, (0, len(x) - len(y)))
# Yalnızca düzeltilen yerler yeniden sentezlenir; geri kalanı senin ham kaydın (nefes, hırıltı, oda)
w = (np.abs(corr) > 0.01).astype(float)
w = np.clip(uniform_filter1d(np.convolve(w, np.ones(5), "same").clip(0, 1), size=5), 0, 1)   # 25 ms yumuşak geçiş
wt = np.interp(np.arange(len(x)) / FS, tpos, w)
lead_u = x * (1 - wt) + synth(f0n) * wt

def grid_stats(f):
    c = 1200 * np.log2(f[f > 0] / 440.0); c = (c + 50) % 100 - 50
    return 100 * np.mean(np.abs(c) <= 15)
grid_before, grid_after = grid_stats(f0), grid_stats(f0n)
print(f"akort: {touched} nota düzeltildi, {skipped} nota atlandı | ızgarada (±15 c): {grid_before:.0f}% -> {grid_after:.0f}%")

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
lead = studyo.surucu(place(lead_u).astype(np.float32), FS, guc=A.surucu)   # fader'la vokal sürme: satırlar arasında seviye zıplamasın

# Çift ses (±8 cent, 12/20 ms gecikme) yalnızca son nakaratta, kanca satırlarının ("Utanmasam ...") altında değil
# (research_notes/Tek şarkı analizi/tiktok.md §9 madde 4; studyo.cift_araliklari)
chorus_mask = studyo.pencere(studyo.cift_araliklari(Z), N, FS, 0.05)
dl = place(synth(f0n, +8)); dr = place(synth(f0n, -8))
dl = np.roll(dl, int(0.012 * FS)) * chorus_mask; dr = np.roll(dr, int(0.020 * FS)) * chorus_mask

chain = Pedalboard([HighpassFilter(90), Compressor(threshold_db=-22, ratio=3.5, attack_ms=5, release_ms=90),
                    LowShelfFilter(250, -A.soz_db), PeakFilter(250, -2.0, 1.0), PeakFilter(1400, A.soz_db, 0.8),
                    PeakFilter(3200, 3.0 + A.soz_db / 2, 0.9), HighShelfFilter(9000, 2.5),
                    Compressor(threshold_db=-12, ratio=2, attack_ms=2, release_ms=60)])
lead = studyo.doygunluk(chain(lead.astype(np.float32), FS), FS)   # paralel doygunluk: gövdeli ve önde
dl = chain(dl.astype(np.float32), FS); dr = chain(dr.astype(np.float32), FS)
dry = np.stack([lead + 0.3 * dl, lead + 0.3 * dr])
send = np.stack([lead, lead]).astype(np.float32)
rev = Pedalboard([HighpassFilter(200), Reverb(room_size=0.6, damping=0.5, wet_level=1.0, dry_level=0.0, width=1.0)])(send, FS)
dly = Pedalboard([HighpassFilter(300), Delay(delay_seconds=BEAT, feedback=0.3, mix=1.0)])(send, FS)
vox = dry + 0.22 * rev + 0.10 * dly
vst = np.stack([lead, lead])
vox = vox + studyo.wet_at(studyo.atislar(vst, FS, BEAT, studyo.son_heceler(Z)), vst, 12, FS)   # satır sonu yankı atışları

# ---------- 6. Altyapı: uretim.py'nin gerçek enstrümanlı altyapısı, senin tonunda ----------
bw = A.altyapi or os.path.join(A.tmp, "orijinal_altyapi.wav" if TON == 0 else f"altyapi_ton{TON:+d}.wav")
if not os.path.exists(bw):
    env = dict(os.environ); tj = os.path.join(A.sarki, "tanim.json")
    if os.path.exists(tj): env["SARKI"] = tj
    subprocess.run(["python3", os.path.join(HERE, "uretim.py"), A.sarki, A.tmp, A.ornekler, str(TON)], check=True, env=env)
back, bfs = sf.read(bw, always_2d=True); back = back.T
if bfs != FS: back = resample_poly(back, FS, bfs, axis=1)
back = np.pad(back, ((0, 0), (0, max(0, N - back.shape[1]))))[:, :N]
back = studyo.oyuk(back, lead, FS, A.oyuk)   # ses varken altyapının ortasında 1-4 kHz iner: söz bandı sana kalır

meter = pyln.Meter(FS)
lb = meter.integrated_loudness(back.T); lv = meter.integrated_loudness(vox.T)
vox = vox * 10 ** ((lb + 2.5 + A.vokal_db - lv) / 20)   # +2,5 LU: uretim.py'deki rehber vokal dengesiyle aynı (VOKAL_DB)
mix = back + vox
lm = meter.integrated_loudness(mix.T)
mix = (mix * 10 ** ((-12 - lm) / 20)).astype(np.float32)                       # önizlemelerle aynı ses seviyesi (rehber -12 LUFS; -11 tepe/ortalamayı hit bandının altına itiyordu)
mix = Limiter(threshold_db=-3.0, release_ms=80)(mix, FS) * 10 ** (-3.0 / 20)   # Limiter eşiği 0 dBFS'e yükseltir; geri al
l2 = meter.integrated_loudness(mix.T)                                          # ilk kademesi sesi 1-4 dB yükseltebiliyor
if l2 > -12: mix = mix * 10 ** ((-12 - l2) / 20)
end = int(min(N, (Z["sure"] + 4) * FS)); mix = mix[:, :end]
if A.klip:                                                                     # yalnız söylenen bölge
    act = np.where(np.abs(lead) > 10 ** (-45 / 20))[0]
    if len(act):
        k0 = max(0, int(act[0] - 2 * 4 * BEAT * FS)); k1 = min(mix.shape[1], int(act[-1] + 4 * BEAT * FS))
        mix = mix[:, k0:k1].copy(); f = int(0.3 * FS)
        mix[:, :f] *= np.linspace(0, 1, f); mix[:, -f:] *= np.linspace(1, 0, f)
        print(f"klip: şarkının {k0 / FS:.1f}–{k1 / FS:.1f} saniyeleri")
outdir = A.cikti or A.tmp; os.makedirs(outdir, exist_ok=True)
wav = os.path.join(A.tmp, A.ad + ".wav"); sf.write(wav, mix.T, FS)
mp3 = os.path.join(outdir, A.ad + ".mp3")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-b:a", "192k", mp3], check=True)
sf.write(os.path.join(A.tmp, A.ad + "_vokal.wav"), vox.T, FS)
sf.write(os.path.join(A.tmp, A.ad + "_altyapi.wav"), back.T.astype(np.float32), FS)   # ölçüm için (vokal ile aynı ölçekte)

# ---------- 7. Rapor ----------
R = [f"# Kayıt raporu: {os.path.basename(A.kayit)}", "",
     f"- **Hizalama:** kayıt şarkıya göre {O * HOP:+.2f} sn kaydırıldı.",
     f"- **Ton:** {'şarkının tonunda söylemişsin' if TON == 0 else f'{TON:+d} yarım ses farklı söylemişsin; altyapıyı senin tonuna kaydırdım'}.",
     f"- **Oktav:** " + ("yazılan melodinin oktavında." if OKT == 0 else f"yazılan melodinin {abs(OKT)} oktav {'altında' if OKT < 0 else 'üstünde'}."),
     f"- **Akort:** {'autotune efekti, sertlik ' + str(A.sertlik) if A.sertlik else f'doğal; yalnızca {A.esik:.0f} centten fazla kayan notalar düzeltildi'} ({touched} nota). Satır zamanlaması {'düzeltildi' if A.zaman else 'olduğu gibi bırakıldı'}.",
     f"- **Izgarada kalan ses (±15 cent):** akorttan önce %{grid_before:.0f}, sonra %{grid_after:.0f}. Hit aralığı %45-65 (medyan %51); %70 üstü robotik duyulur."
     + (" Fazla düz: `--kalan 15` ya da `--esik 35` ile yeniden çalıştır." if grid_after > 65 else
        " Az: detone duyulan satır varsa `--esik 15` ile yeniden çalıştır." if grid_after < 45 else " Aralıkta."), "",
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
