"""İmza ezgisi ve zengin eşlik katmanları (21 Aralık (5)).

Kullanıcının geri bildirimi: BLOK3 "Sebebi Yar", "Çok Güzel Gülüyorsun", Poizi "Perde" gibi şarkılarda girişte bir enstrüman
kendi ezgisini çalıyor, şarkı onunla tanınıyor; bizimki "basic bi beat" kalıyor. İstenen: girişte "aha bu o şarkı" dedirten
bir imza ezgi ve zengin, prodüksiyonlu bir eşlik.

Ölçü (htdemucs eşlik kanalı, AudioSet etiketleri): BLOK3 ve Poizi'de eşliği çoğunlukla telli çalgı (gitar, "plucked string")
taşıyor, "Çok Güzel Gülüyorsun"da keman, Çakal'da org ve piyano. Aynı referanslarda vokal varken eşlikte öne çıkan bir ezgi
yok denecek kadar az (üst ezgi payı ortanca 0,005): imza ezgi vokalin olmadığı yerlerde çalar (giriş, ara, nakarat sonrası,
kapanış); nakaratta zenginlik yaylılardan, kemanın uzun karşı ezgisinden ve küçük süslerden gelir.

İmza ezgi bizim: her ölçüde akorun seslerinden 3-3-2 ritminde yükselip basamakla iner (Sol minör, akor başına bir hücre);
Re7'de Hicaz dönüşü (Do-Re-Mi♭-Re-Do-La-Fa♯) Sol'e çözülür. Hiçbir şarkının ezgisi ya da döngüsü kopyalanmadı.

Sesler: çelik telli gitar FreePats "FSS Steel-String" (GPL 3 + müzik istisnası); keman, keman/viyola/çello grupları, arp,
glockenspiel Versilian Studios "VSCO-2" (CC0). Örnekler depoya konmaz.
"""
import os, re, glob, json, subprocess
from fractions import Fraction
import numpy as np, soundfile as sf, mido
from scipy.signal import resample_poly

# ---------- İmza ezgisi: akor başına bir ölçülük hücre (vuruş, süre, nota) ----------
MOTIF = {
    "Gm":  [(0, .75, "G4"), (.75, .75, "Bb4"), (1.5, 1.0, "D5"), (2.5, .5, "C5"), (3.0, .5, "Bb4"), (3.5, .5, "A4")],
    "F":   [(0, .75, "A4"), (.75, .75, "C5"), (1.5, 1.0, "F5"), (2.5, .5, "Eb5"), (3.0, .5, "D5"), (3.5, .5, "C5")],
    "Eb":  [(0, .75, "Bb4"), (.75, .75, "Eb5"), (1.5, 1.0, "G5"), (2.5, .5, "F5"), (3.0, .5, "Eb5"), (3.5, .5, "D5")],
    "D7":  [(0, .5, "C5"), (.5, .25, "D5"), (.75, .75, "Eb5"), (1.5, .5, "D5"), (2.0, .5, "C5"), (2.5, .5, "A4"), (3.0, 1.0, "F#4")],
    "Dm7": [(0, .75, "A4"), (.75, .75, "D5"), (1.5, 1.0, "F5"), (2.5, .5, "D5"), (3.0, .5, "C5"), (3.5, .5, "A4")],
    "Cm":  [(0, .75, "G4"), (.75, .75, "C5"), (1.5, 1.0, "Eb5"), (2.5, .5, "D5"), (3.0, .5, "C5"), (3.5, .5, "Bb4")],
}
MOTIF["Ebmaj7"] = MOTIF["Eb"]
VURGU = (1.0, 0.86, 1.04, 0.8, 0.76, 0.72, 0.8)      # 3-3-2: hücrenin 1. ve 3. notası vurgulu, tepe nota en güçlü
DIZI = (7, 9, 10, 0, 2, 3, 5)                       # Sol minör perde sınıfları (kaymanın başladığı alt basamak için)

def alt_basamak(m):
    """Notanın dizideki bir alt basamağına uzaklık (yarım ses): tepe notaya alttan kayarak girilir."""
    for k in (1, 2):
        if (m - k) % 12 in DIZI: return k
    return 2

def hucre(ch, p, v=92, oktav=0):
    """Akorun imza hücresi: [(x, süre, midi, hız, kayma_yarımses)]. p: nota adı → midi (sarki01.p)."""
    out = []
    for j, (x, d, nt) in enumerate(MOTIF[ch]):
        m = p(nt) + 12 * oktav
        kay = alt_basamak(m) if j == 2 and ch != "D7" else 0      # tepe notaya kayarak; Re7'de Hicaz dönüşü temiz kalır
        out.append((x, d, m, int(np.clip(v * VURGU[j], 1, 127)), kay))
    return out

# Nakaratın keman karşı ezgisi (8 ölçü, Gm F Eb D7 ×2): uzun notalar, vokalin üstünde; (vuruş, süre, nota)
KARSI = [(0, 2, "D6"), (2, 2, "Bb5"), (4, 2, "C6"), (6, 2, "A5"), (8, 2, "Bb5"), (10, 1.5, "G5"), (11.5, .5, "A5"),
         (12, 2, "F#5"), (14, 1, "A5"), (15, 1, "C6"), (16, 3, "Bb5"), (19, .5, "A5"), (19.5, .5, "G5"), (20, 2, "A5"),
         (22, 2, "F5"), (24, 2, "G5"), (26, 2, "Bb5"), (28, 2, "A5"), (30, 2, "F#5")]
# 21 Aralık (7): "girişte gitar baskın, irite edici; giriş uzasın, akılda kalıcı bir imza müziği". Giriş 4 ölçü, kancayı keman
# çalar (gitar girişten çıkar). İki aday, kullanıcının kulağına sorulur. (vuruş, süre, nota), girişin başından; 16 vuruş.
# A (Mi♭ Re7 Mi♭ Re7): yeni ezgi. Kısa ön vuruş + uzun tepe nota; Re7'de Fa♯-Sol-Fa♯-Mi♭-Re Hicaz dönüşü (artık ikili Mi♭-Fa♯).
#   İkinci yarı daha yükseğe çıkar ve nakaratın "olmamış gibi" kuyruğuyla (Re Do Si♭ La Fa♯) biter: vokal hemen ardından girer.
# B (Sol Fa Mi♭ Re7): nakaratın ezgisi ("Utanmasam arıycam..." / "...olmamış gibi") kemanla önden; tekrarlanan heceler tek nota.
KANCA = {
    "A": [(0.5, .25, "Bb4"), (0.75, .75, "Eb5"), (1.5, 1.5, "G5"), (3.0, .5, "F5"), (3.5, .5, "Eb5"),
          (4.0, 1.0, "F#5"), (5.0, .5, "G5"), (5.5, .5, "F#5"), (6.0, .5, "Eb5"), (6.5, 1.5, "D5"),
          (8.5, .25, "Bb4"), (8.75, .75, "Eb5"), (9.5, .5, "G5"), (10.0, 1.0, "Bb5"), (11.0, .5, "G5"), (11.5, .5, "F5"),
          (12.0, .75, "Eb5"), (12.75, .75, "D5"), (13.5, .5, "C5"), (14.0, .5, "Bb4"), (14.5, .5, "A4"), (15.0, 1.0, "F#4")],
    "B": [(0.75, .25, "Bb4"), (1.0, 1.0, "D5"), (2.0, .5, "C5"), (2.5, .5, "Bb4"), (3.0, .5, "C5"), (3.5, 1.25, "D5"),
          (5.0, .75, "D5"), (5.75, .75, "C5"), (6.5, .5, "Bb4"), (7.0, 1.0, "A4"),
          (8.5, .5, "Bb4"), (9.0, 1.0, "Eb5"), (10.0, 1.0, "D5"), (11.0, 1.25, "Eb5"),
          (12.5, .5, "Eb5"), (13.0, 1.0, "D5"), (14.0, .5, "D5"), (14.5, .25, "C5"), (14.75, .5, "Bb4"), (15.25, .25, "A4"), (15.5, .5, "F#4")]}
# Ara (Mi♭ Re7, 2 ölçü): A'nın ilk yarısı; B'nin ikinci yarısı ("kapına gelicem, hiçbi' şey olmamış gibi" de Mi♭ Re7 üstünde)
KANCA_ARA = {"A": KANCA["A"][:10], "B": [(x - 8, d, n) for x, d, n in KANCA["B"] if x >= 8]}
# Köprü (Cm Gm Abmaj7 D7): seyrek, alçak keman
KOPRU = [(0, 3, "Eb5"), (3, 1, "D5"), (4, 4, "Bb4"), (8, 2, "C5"), (10, 2, "Eb5"), (12, 2, "D5"), (14, 2, "F#5")]
# Yaylı grubu yerleşimi: (çello, viyola, [kemanlar]); kemanlar yakın sesle yürür (G-B♭ → F-A → G-B♭ → F♯-A)
SES = {
    "Gm": ("G2", "D4", ["G4", "Bb4"]), "F": ("F2", "C4", ["F4", "A4"]), "Eb": ("Eb2", "Eb4", ["G4", "Bb4"]),
    "Ebmaj7": ("Eb2", "D4", ["G4", "Bb4"]), "D7": ("D2", "C4", ["F#4", "A4"]), "Dm7": ("D2", "C4", ["F4", "A4"]),
    "Cm": ("C2", "Eb4", ["G4", "C5"]), "Abmaj7": ("Ab2", "Eb4", ["G4", "C5"]),
}

# ---------- Örnekleyici ----------
_NOTA = {"c": 0, "c#": 1, "d": 2, "d#": 3, "e": 4, "f": 5, "f#": 6, "g": 7, "g#": 8, "a": 9, "a#": 10, "b": 11}
_DIN = {"pp": 1, "p": 1, "mp": 2, "mf": 3, "f": 4, "ff": 4}

def _ad_bilgi(ad):
    a = ad.lower(); m = re.search(r"_([a-g]#?)(\d)(?=_|$)", a)
    if not m: return None, 3
    midi = 12 * (int(m.group(2)) + 1) + _NOTA[m.group(1)]
    d = re.search(r"_(pp|p|mp|mf|f|ff)(?=_|$)", a[m.end():] + "_")
    if d: return midi, _DIN[d.group(1)]
    # 21 Aralık (7d): VSCO'nun yaylı grubu, çello, kontrbas ve flüt adlarında şiddet "_v1/_v2/_v3" diye yazılı. Eskiden okunmuyordu:
    # yumuşak ve sert katman aynı sayılıyor, notalar sırayla birinden ötekine geçiyordu (kontrbasta ardışık notalar arasında 14 dB).
    v = re.search(r"_v(\d)(?=_|$)", a[m.end():] + "_") if os.environ.get("VKATMAN") == "1" else None
    return midi, (10 + int(v.group(1))) if v else 3

def _kok(y, fs, ad_midi):
    """Örneğin gerçek kök perdesi: addaki notanın oktavları arasından harmonik toplamı en yüksek olan
    (addaki oktav örnek setleri arasında tutarsız: keman grubu 'a2' A4 çalıyor)."""
    s = y[int(0.25 * fs):int(1.75 * fs)]
    if len(s) < fs // 2: s = y[:fs]
    n = 1 << 18; S = np.abs(np.fft.rfft(s * np.hanning(len(s)), n=n)); df = fs / n
    def tepe(hz):
        i, w = int(hz / df), max(2, int(0.02 * hz / df))
        return float(S[max(i - w, 0):i + w + 1].max()) if i + w < len(S) else 0.0
    def puan(m):
        f0 = 440 * 2 ** ((m - 69) / 12)
        return sum(tepe(k * f0) for k in range(1, 7)) - sum(tepe((k - 0.5) * f0) for k in range(1, 7))
    return max((ad_midi + 12 * k for k in (-2, -1, 0, 1, 2)), key=puan)

def _ince(y, fs, kok):
    """21 Aralık (7): örneğin akort sapması (cent): kökün ±1 yarım sesi içinde YIN, 0,15-1,15 sn'nin ortancası. VSCO solo
    keman örnekleri -8…+25 cent sapıyordu (tiz kanca hafif yamuk duyuluyordu); yaylı grubu ve kontrbas ±5 cent civarı."""
    import librosa
    f0 = 440 * 2 ** ((kok - 69) / 12)
    a = int(0.15 * fs); s = y[a:a + int(1.0 * fs)]
    if len(s) < int(0.3 * fs): s = y
    fr = int(2 ** np.ceil(np.log2(4 * fs / (f0 * 2 ** (-1 / 12)))))
    if len(s) < fr: return 0.0
    f = librosa.yin(s.astype(np.float64), fmin=f0 * 2 ** (-1 / 12), fmax=f0 * 2 ** (1 / 12), sr=fs, frame_length=fr)
    return float(np.clip(1200 * np.log2(np.median(f) / f0), -60, 60))

class Ornekleyici:
    def __init__(self, klasor, fs, onbellek, ince=None):
        if ince is None: ince = os.environ.get("INCE_AKORT") == "1"
        self.fs = fs; self.ornek = []; self._sig = {}; self._kes = {}; self._c = {}; self._din_f = {}
        kayit = json.load(open(onbellek)) if os.path.exists(onbellek) else {}
        for f in sorted(glob.glob(os.path.join(klasor, "**", "*.flac"), recursive=True) + glob.glob(os.path.join(klasor, "**", "*.wav"), recursive=True)):
            ad = re.sub(r"^.*\(|\).*$", "", os.path.basename(f)); m, din = _ad_bilgi(ad)
            if m is None: continue
            if f not in kayit:
                y, fs_ = sf.read(f, always_2d=True); kayit[f] = _kok(y.mean(axis=1), fs_, m)
            if ince:
                if "c|" + f not in kayit:
                    y, fs_ = sf.read(f, always_2d=True); kayit["c|" + f] = _ince(y.mean(axis=1), fs_, kayit[f])
                self._c[f] = kayit["c|" + f]
            self.ornek.append((kayit[f], din, f)); self._din_f[f] = din
        json.dump(kayit, open(onbellek, "w"))
        if os.environ.get("VKATMAN") == "1":      # seyrek katmanı (en kalabalığın %40'ından az örnek) at: notalar arasında katman sıçramasın
            say = {d: sum(1 for o in self.ornek if o[1] == d) for d in {o[1] for o in self.ornek}}
            self.ornek = [o for o in self.ornek if say[o[1]] >= 0.4 * max(say.values())]
        self.dinler = sorted({d for _, d, _ in self.ornek})

    def _oku(self, f):
        if f not in self._sig:
            y, fs_ = sf.read(f, always_2d=True); y = y.mean(axis=1)
            if fs_ != self.fs: y = resample_poly(y, self.fs, fs_)
            if os.environ.get("VKATMAN") == "1":     # 21 Aralık (7d): örnekler notadan notaya 10 dB'ye kadar farklı kaydedilmiş: hepsi aynı
                seg = y[int(0.05 * self.fs):int(1.0 * self.fs)]  # gürlüğe (0,05-1 sn RMS), yumuşak katman her basamakta 6 dB altta
                r = float(np.sqrt(np.mean(seg ** 2))) if len(seg) else 0.0
                k = len(self.dinler) - 1 - self.dinler.index(self._din_f[f])
                if r > 1e-6: y = y / r * 0.1 * 10 ** (-6 * k / 20)
            self._sig[f] = y.astype(np.float64)
        return self._sig[f]

    def nota(self, m, v, rr=0):
        """m perdesinde, v hızına uygun dinamik katmandan, en yakın kökten perde kaydırılmış ham örnek."""
        hedef = self.dinler[min(len(self.dinler) - 1, int(v / 128 * len(self.dinler)))]
        aday = [o for o in self.ornek if o[1] == hedef] or self.ornek
        if os.environ.get("VKATMAN") == "1" and min(abs(o[0] - m) for o in aday) > 3:   # seyrek katman: uzak kökten kaydırma yerine
            aday = sorted(self.ornek, key=lambda o: (abs(o[0] - m), abs(o[1] - hedef)))   # en yakın kök, sonra en yakın şiddet
            aday = [o for o in aday if abs(o[0] - m) == abs(aday[0][0] - m) and o[1] == aday[0][1]]
        en = min(abs(o[0] - m) for o in aday)
        yakin = [o for o in aday if abs(o[0] - m) == en]
        kok, _, f = yakin[rr % len(yakin)]
        anahtar = (f, m)
        if anahtar not in self._kes:
            y = self._oku(f); kf = kok + self._c.get(f, 0.0) / 100              # ince akort (varsa): gerçek perdesi
            if abs(m - kf) > 0.02:
                r = Fraction(2 ** ((kf - m) / 12)).limit_denominator(240 if abs(kf - kok) < 1e-6 else 2000)   # yukarı kaydırma = daha az örnek
                y = resample_poly(y, r.numerator, r.denominator)
            self._kes[anahtar] = y
        return self._kes[anahtar]

def legato(olaylar, orn, fs, n, smp, spb, giris=0.06, birak=0.35, gecis=0.08, rr=True):
    """Tek sesli bağlı çizgi (keman): ardışık notalar 'gecis' sn'de birbirine geçer; boşluktan sonra 'giris' ile girer,
    son nota 'birak' ile söner. olaylar: [(vuruş, süre, midi, hız)]."""
    y = np.zeros(n); ev = sorted(olaylar)
    for k, (b, d, m, v) in enumerate(ev):
        sonraki = ev[k + 1][0] if k + 1 < len(ev) else None
        bagli_once = k > 0 and abs(ev[k - 1][0] + ev[k - 1][1] - b) < 0.05
        bagli_sonra = sonraki is not None and abs(b + d - sonraki) < 0.05
        x = orn.nota(m, v, rr=k if rr else 0)
        a = gecis if bagli_once else giris; r = gecis if bagli_sonra else birak
        L = min(len(x), int((d * spb + r) * fs)); sig = x[:L].copy()
        ia = int(a * fs); sig[:ia] *= np.sin(np.linspace(0, np.pi / 2, ia)) ** 2
        t0 = int(d * spb * fs)
        if t0 < L:
            kuy = sig[t0:]; sig[t0:] = kuy * (np.cos(np.linspace(0, np.pi / 2, len(kuy))) ** 2 if bagli_sonra else np.exp(-np.arange(len(kuy)) / (r / 4 * fs)))
        i = smp(b) - (ia // 2 if bagli_once else 0)
        if 0 <= i < n: j = min(n, i + len(sig)); y[i:j] += sig[:j - i] * (0.35 + 0.65 * v / 127)
    return y

def tek(olaylar, orn, fs, n, smp, spb, birak=0.25, dogal=False):
    """Çok sesli tek vuruşlar (arp, glockenspiel, yaylı akorları). dogal=True: örnek kendi sönümüyle çalar."""
    y = np.zeros(n)
    for k, (b, d, m, v) in enumerate(olaylar):
        x = orn.nota(m, v, rr=k)
        L = len(x) if dogal else min(len(x), int((d * spb + birak) * fs)); sig = x[:L].copy()
        ia = int(0.004 * fs); sig[:ia] *= np.linspace(0, 1, ia)
        if not dogal:
            t0 = int(d * spb * fs)
            if t0 < L: sig[t0:] *= np.exp(-np.arange(L - t0) / (birak / 4 * fs))
            g = int(0.12 * fs); sig[:g] *= np.linspace(0.0, 1.0, g) ** 0.7          # yaylı akorunda yumuşak yay girişi
        i = smp(b)
        if 0 <= i < n: j = min(n, i + len(sig)); y[i:j] += sig[:j - i] * (0.35 + 0.65 * v / 127)
    return y

# ---------- Çelik telli gitar (fluidsynth), alttan kayan tepe notalarıyla ----------
def gitar(olaylar, sf2path, tmp, etiket, fs, bpm, n, gain="0.6"):
    """olaylar: [(vuruş, süre, midi, hız, kayma)]. Kayma: nota çalınırken perde 'kayma' yarım ses alttan 70 ms'de yerine oturur."""
    mf = mido.MidiFile(type=1, ticks_per_beat=480); t = mido.MidiTrack(); mf.tracks.append(t)
    t.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(bpm), time=0))
    t.append(mido.Message("program_change", channel=0, program=0, time=0))
    msg = []
    spb = 60 / bpm
    for b, d, m, v, kay in olaylar:
        tk = int(round(max(b, 0) * 480))
        if kay:
            msg.append((tk - 1, 0, mido.Message("pitchwheel", channel=0, pitch=int(-8191 * kay / 2))))
            adim = int(round(0.07 / spb * 480))
            for q in range(1, 8): msg.append((tk + adim * q // 7, 2, mido.Message("pitchwheel", channel=0, pitch=int(-8191 * kay / 2 * (1 - q / 7) ** 2))))
        msg.append((tk, 1, mido.Message("note_on", channel=0, note=int(m), velocity=int(v))))
        msg.append((int(round((b + d) * 480)), 0, mido.Message("note_off", channel=0, note=int(m), velocity=0)))
    son = 0
    for tk, _, mm in sorted(msg, key=lambda e: (e[0], e[1])):
        tk = max(tk, 0); t.append(mm.copy(time=max(0, tk - son))); son = max(son, tk)
    mp, wp = os.path.join(tmp, f"h_{etiket}.mid"), os.path.join(tmp, f"h_{etiket}.wav")
    mf.save(mp)
    subprocess.run(["fluidsynth", "-ni", "-q", "-g", gain, "-R", "0", "-C", "0", "-r", str(fs), "-F", wp, sf2path, mp], check=True, capture_output=True)
    y, _ = sf.read(wp, always_2d=True); y = y.mean(axis=1)
    return np.pad(y, (0, max(0, n - len(y))))[:n]

def plak(fs, n, rng, yogunluk=7.0):
    """Plak cızırtısı: seyrek, rastgele güçte tıkırtılar ve çok hafif hışırtı (giriş ve kapanış dokusu)."""
    y = np.zeros(n); k = rng.poisson(yogunluk * n / fs)
    for i in rng.integers(0, n - 400, k):
        L = int(rng.integers(30, 160)); c = rng.standard_normal(L) * np.exp(-np.arange(L) / (L / 4)) * rng.exponential(0.3)
        y[i:i + L] += c
    h = rng.standard_normal(n) * 0.004
    from scipy.signal import butter, sosfilt
    y = sosfilt(butter(2, 1200, "hp", fs=fs, output="sos"), y) + sosfilt(butter(2, [2500, 7000], "bp", fs=fs, output="sos"), h)
    return y

# ---------- Gerçek ziller (VSCO-2 orkestra perküsyonu, CC0): sentez crash ve ters crash yerine ----------
def _oku_fs(f, fs):
    y, fs_ = sf.read(f, always_2d=True); y = y.mean(axis=1)
    if fs_ != fs: y = resample_poly(y, fs, fs_)
    k = np.flatnonzero(np.abs(y) > np.max(np.abs(y)) * 10 ** (-45 / 20)); y = y[k[0]:] if len(k) else y
    return y / (np.max(np.abs(y)) + 1e-12)

def zil_vurus(klasor, fs, desen="cymbal-crash1_mf", rr=0, sure=4.0):
    """Gerçek crash vuruşu (ilk 'sure' saniye, sonu yumuşak kapanır)."""
    fl = sorted(f for f in glob.glob(os.path.join(klasor, "*.flac")) if desen in f)
    y = _oku_fs(fl[rr % len(fl)], fs)[:int(sure * fs)]
    r = int(0.8 * fs); y[-r:] *= np.linspace(1, 0, r) ** 2
    return y

def zil_kabar(klasor, fs, uz_sn):
    """Gerçek asma zil kabarması (tokmakla crescendo): tepe noktasında 50 ms'de kesilir; son 'uz_sn' saniyesi alınır.
    Döner: sinyal (sonu tepe noktası). Yerleştirme: hedef vuruştan len/fs saniye önce."""
    ad = "cresc-short" if uz_sn <= 2.5 else "cresc-median" if uz_sn <= 4.5 else "cresc-long"
    f = sorted(f for f in glob.glob(os.path.join(klasor, "*.flac")) if ad in f)[0]
    y = _oku_fs(f, fs); e = np.convolve(np.abs(y), np.ones(int(0.05 * fs)) / int(0.05 * fs), "same")
    tp = int(np.argmax(e)); y = y[max(0, tp - int(uz_sn * fs)):tp + int(0.05 * fs)].copy()
    a = int(min(0.4, uz_sn / 3) * fs); y[:a] *= np.linspace(0, 1, a) ** 2
    r = int(0.05 * fs); y[-r:] *= np.linspace(1, 0, r)
    return y / (np.max(np.abs(y)) + 1e-12)
