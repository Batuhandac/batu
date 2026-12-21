"""Stüdyo vokal işlemleri: rehber ses (uretim.py) ve senin kaydın (vokal_isle.py) aynı zinciri kullanır.

18 Aralık: kullanıcı "altyapı baskın, ses stüdyoda kaydedilmiş gibi otursun" dedi. 117 hitin kanallara ayrılmış vokali ölçüldü
(denetim.md §6c): vokal geri kalanın ortanca 2,5 dB altında (çeyrekler -4,8 … -0,9), seviye oynaklığı 3,1 dB (2,2-4,2),
vokalin yan/orta oranı -13,2 dB (-17,1 … -9,8). Buradaki adımlar bir miks mühendisinin elle yaptıklarının karşılığı:
  surucu      fader'la vokal sürme: 300 ms'lik seviye, ses olan yerde ortancaya doğru çekilir
  doygunluk   paralel hafif bozulma: ses gövdeli ve önde duyulur, büyümeden
  cift        çift kayıt (±10 cent, 18 / 27 ms, iki yana); YALNIZ son nakaratta ve kanca satırının ("Utanmasam ...") altında değil
              (research_notes/Tek şarkı analizi/tiktok.md §9 madde 4: kanca satırının altına temiz çift ses yok, çift ses yalnız son nakaratta)
  atislar     satır sonu yankı atışları: her satırın son hecesi noktalı sekizlik / dörtlük gecikmeye gider
  oyuk        ses varken altyapının ortasında 1-4 kHz bandı birkaç dB iner (söz bandı vokale kalır; yanlar yerinde)
  yanki       kısa plaka (sürekli gecikme isteğe bağlı, varsayılan kapalı). 18 Aralık (2): kullanıcı "reverb çok fazla" dedi. BLOK3/Çakal/Poizi vokal kanallarında
              cümle sonundan 80-250 ms sonraki kuyruk ortanca -18,7 dB (Demucs ile ayrılmış; çeyrekler -20,6 … -16,4). Rehber
              (plaka 2 sn, 13 LU altı) -16 çıktı; kullanıcının kaydı (Freeverb + telefonun kendi odası) bundan da ıslaktı.
              Ölçü ve seçilen ayar: yanki() ve research_notes/Yapanlar nasıl yapıyor/hype_olcumu.md §4
  esitle      satır ve hece seviyesi (miks mühendisinin "clip gain"i): satırlar birbirine, satır içinde zayıf başlayan ya da
              sonu erken sönen heceler satırın ortancasına doğru çekilir. Kullanıcı "Her gece özledim'de ses çok düşük başlıyor",
              "gel dicem sana'da cümle biterken çok hızlı düşmüşüm" dedi: ölçüde satır öbür kıta satırlarından alçaktı, satır
              sonunda da perde değil ses düşüyordu (kaydın sayıları depo dışında)
  kuyruk_kes  telefon kaydının kendi oda yankısını cümle sonlarında kısar (yalnız perdesiz ve alçak yerde; nefes kalır)
  sesli_not   telefonla alınmış sesli not rengi: alt ve üst dar, orta önde, sıkı kompresör, kayıt boyunca hafif hışırtı
"""
import numpy as np
import pyloudnorm as pyln
from pedalboard import (Pedalboard, HighpassFilter, LowpassFilter, LowShelfFilter, Distortion, Delay, PitchShift, Convolution,
                        PeakFilter, Compressor)
from scipy.signal import butter, sosfiltfilt

_METRE = {}
def _metre(fs):
    if fs not in _METRE: _METRE[fs] = pyln.Meter(fs)
    return _METRE[fs]

def wet_at(wet, dry, lu, fs):
    """wet'i dry'ın 'lu' LU altına ayarla (ikisi de (2, n))."""
    m = _metre(fs); lw, ld = m.integrated_loudness(wet.T), m.integrated_loudness(dry.T)
    return wet * 10 ** ((ld - lu - lw) / 20) if np.isfinite(lw) and np.isfinite(ld) else wet

def pan2(y, pan): return np.stack([y * np.sqrt(0.5 - pan / 2) * 1.414, y * np.sqrt(0.5 + pan / 2) * 1.414])

def pencere(araliklar, n, fs, rampa=0.03):
    e = np.zeros(n)
    for a, b in araliklar: e[max(0, int(a * fs)):max(0, int(b * fs))] = 1.0
    k = max(1, int(rampa * fs)); return np.convolve(e, np.ones(k) / k, "same")[:n]

def surucu(x, fs, guc=0.7, sinir=6.0, ses=None, bosluk=0.15):
    """Vokal sürme: 25 ms adımlarla 300 ms'lik seviye; sesin olduğu yerde (en yüksek %1'in 30 dB altına kadar)
    ortancaya doğru 'guc' oranında çekilir, en çok ±sinir dB.
    ses: örnek başına 0-1 perde (sesli) maskesi verilirse kazanç yalnız perdeli çerçevelerden hesaplanır; kısa perdesiz
    yerler (ünsüz) komşu kazancı alır, 'bosluk' sn'den uzun perdesiz yerlerde (nefes, durak) kazanç en çok 0 dB.
    21 Aralık (saflık ölçüsü): maskesiz sürücü satır önündeki nefesi/odayı alçak diye sinir dB'ye kadar açıyordu;
    maskeyle bu açılma belirgin biçimde azaldı."""
    hop = int(0.025 * fs); n = len(x) // hop
    e = (x[:n * hop].astype(np.float64) ** 2).reshape(n, hop).mean(1)
    lv = 10 * np.log10(np.convolve(e, np.ones(12) / 12, "same") + 1e-12)
    akt = lv > np.percentile(lv, 99) - 30
    if ses is None:
        g = np.where(akt, np.clip((np.median(lv[akt]) - lv) * guc, -sinir, sinir), 0.0)
    else:
        v = np.asarray(ses[:n * hop], dtype=np.float64).reshape(n, hop).mean(1) > 0.5
        akt = akt & v
        g = np.where(akt, np.clip((np.median(lv[akt]) - lv) * guc, -sinir, sinir), np.nan) if akt.any() else np.zeros(n)
        ok = ~np.isnan(g); idx = np.arange(n)
        g = np.interp(idx, idx[ok], g[ok]) if ok.any() else np.zeros(n)
        k = int(round(bosluk / 0.025)); uz = np.zeros(n, bool); i = 0
        while i < n:                                          # uzun perdesiz yer: yükseltme yok (nefes açılmasın)
            if ok[i]: i += 1; continue
            j = i
            while j < n and not ok[j]: j += 1
            if j - i >= k: uz[i:j] = True
            i = j
        g = np.where(uz, np.minimum(g, 0.0), g)
    g = np.convolve(g, np.ones(4) / 4, "same")
    return (x * 10 ** (np.interp(np.arange(len(x)), np.arange(n) * hop + hop / 2, g) / 20)).astype(np.float32)

def doygunluk(v, fs, lu=14):
    """Paralel doygunluk: 400 Hz-5 kHz arası hafif bozulma, kuru sesin 'lu' LU altına eklenir."""
    from scipy.signal import resample_poly                    # 20 Aralık: bozulma 4 kat örneklemede (katlanma "cızırtı" yapıyordu)
    u = resample_poly(v.astype(np.float64), 4, 1).astype(np.float32)
    u = Pedalboard([HighpassFilter(400), Distortion(drive_db=14)])(u[None, :], 4 * fs)[0]
    from scipy.signal import butter, sosfiltfilt                # 5 kHz üstü dik kesim (eski tek kutuplu süzgeç 5-12 kHz'e
    sat = sosfiltfilt(butter(6, 5000, "lp", fs=fs, output="sos"), resample_poly(u.astype(np.float64), 1, 4)[:len(v)]).astype(np.float32)  # bozulma hışırtısı bırakıyordu)
    return (v + wet_at(np.stack([sat, sat]), np.stack([v, v]), lu, fs)[0]).astype(np.float32)

def _sinir(l): return l["syl"][0]["n"][0][1], l["syl"][-1]["n"][-1][2]

def cift_araliklari(Z):
    """Çift kaydın gideceği satırlar: son nakarat, kanca satırları (bölümün 1. ve 3. satırı: "Utanmasam ...") hariç."""
    out, i = [], 0
    for l in Z["satirlar"]:
        if l["sec"] != "Son nakarat": continue
        if i % 2 == 1:
            a, b = _sinir(l); out.append((a - 0.05, b + 0.1))
        i += 1
    return out

def son_heceler(Z):
    return [(l["syl"][-1]["n"][0][1], l["syl"][-1]["n"][-1][2] + 0.05) for l in Z["satirlar"]]

def cift(v, fs, araliklar):
    """İki kopya (±10 cent, 18 / 27 ms geç), iki yana; ölçeklenmemiş (2, n). Seviyeyi wet_at ile ver."""
    n = len(v); ne = pencere(araliklar, n, fs, 0.05); out = np.zeros((2, n))
    for kanal, (ps, gec) in enumerate(((0.10, 0.018), (-0.10, 0.027))):
        d = PitchShift(semitones=ps)(v[None, :].astype(np.float32), fs)[0]
        d = np.concatenate([np.zeros(int(gec * fs)), d])[:n] * ne
        d = Pedalboard([HighpassFilter(150), LowShelfFilter(300, -3)])(d[None, :].astype(np.float32), fs)[0]
        out += pan2(d, -0.75 if kanal == 0 else 0.75)
    return out

def hizala(ref, y, fs, araliklar, pay=0.2, pencere_ms=40, adim_ms=10, ara_ms=8):
    """Çift sesi ana sese hizalar (stüdyoda VocAlign'ın işi). Başka tekrardan gelen çift ses ana sesten onlarca ms önde
    ya da geride söylenmiş olur; üst üste binince ünsüzler bulanır, söz anlaşılmaz (19 Aralık 5: nakaratta 50-150 ms
    kayma). Her aralıkta log-mel özniteliklerle alt dizi DTW'si ana sesin zamanını çift sese eşler, WSOLA bu eşlemeyle
    çift sesi büker: perde ve tını çift sesin kendi, zamanlama ana sesin. Aralık dışı olduğu gibi kalır.
    pay: çift ses ana sesten en çok bu kadar sn kayık aranır."""
    import librosa
    out = np.asarray(y, dtype=np.float64).copy()
    H, W, tol = int(adim_ms * fs / 1000), int(pencere_ms * fs / 1000), int(ara_ms * fs / 1000)
    win = np.hanning(W)
    oz = lambda x: (lambda m: m - m.mean(axis=1, keepdims=True))(librosa.power_to_db(librosa.feature.melspectrogram(
        y=x.astype(np.float32), sr=fs, n_fft=2048, hop_length=H, center=False, n_mels=40, fmin=80, fmax=8000) + 1e-10))
    for a, b in araliklar:
        i0, i1 = max(int(a * fs), 0), min(int(b * fs), len(ref))
        j0, j1 = max(int((a - pay) * fs), 0), min(int((b + pay) * fs), len(y))
        R, Y = np.asarray(ref[i0:i1], float), np.asarray(y[j0:j1], float)
        if len(R) < 8 * W or len(Y) < len(R) or np.abs(Y).max() < 1e-5 or np.abs(R).max() < 1e-5: continue
        FR, FY = oz(R), oz(Y)
        _, wp = librosa.sequence.dtw(X=FR, Y=FY, metric="cosine", subseq=True)
        wp = wp[::-1]
        m = np.array([wp[wp[:, 0] == r, 1].mean() if np.any(wp[:, 0] == r) else np.nan for r in range(FR.shape[1])])
        ok = np.isfinite(m); m = np.interp(np.arange(len(m)), np.flatnonzero(ok), m[ok])
        k = 7; m = np.convolve(np.pad(m, k // 2, mode="edge"), np.ones(k) / k, "valid")      # yumuşak eşleme
        duz = np.arange(len(m)) + (i0 - j0) / H                                         # kaymasız eşleme
        m = np.maximum.accumulate(np.clip(m, duz - pay * fs / H, duz + pay * fs / H))
        n = len(R); o = np.zeros(n + W); ws = np.zeros(n + W); onceki = None
        for kk in range(0, n, H):
            p = int(np.interp(kk / H, np.arange(len(m)), m) * H)
            if onceki is not None and onceki + H + W <= len(Y):                         # WSOLA: dalga biçimi sürsün
                lo, hi = max(p - tol, 0), min(p + tol, len(Y) - W)
                if hi > lo:
                    c = np.correlate(Y[lo:hi + W], Y[onceki + H:onceki + H + W], "valid"); p = lo + int(np.argmax(c))
            p = int(np.clip(p, 0, len(Y) - W))
            o[kk:kk + W] += Y[p:p + W] * win; ws[kk:kk + W] += win; onceki = p
        o = o[:n] / np.maximum(ws[:n], 1e-3)
        r = min(int(0.01 * fs), n // 4); w = np.ones(n); w[:r] = np.linspace(0, 1, r); w[-r:] = np.linspace(1, 0, r)
        out[i0:i1] = o * w + out[i0:i1] * (1 - w)
    return out

def atislar(vst, fs, spb, araliklar, rampa=0.02):
    """Satır sonu yankı atışları: solda noktalı sekizlik, sağda dörtlük; ölçeklenmemiş (2, n)."""
    at = (vst * pencere(araliklar, vst.shape[1], fs, rampa)[None, :]).astype(np.float32)
    zincir = lambda d: Pedalboard([HighpassFilter(400), LowpassFilter(5000), Delay(delay_seconds=d, feedback=0.30, mix=1.0)])
    return np.stack([zincir(spb * 0.75)(at[0:1], fs)[0], zincir(spb * 1.0)(at[1:2], fs)[0]])

def oyuk(inst, v, fs, db=3.0):
    """Ses varken altyapının ortasında (L+R) 1-4 kHz bandını 'db' kadar indir (vokale bağlı dinamik eşitleyici).
    Zarf 5 ms'de açılır, 150 ms'de kapanır; eşiğin 10 dB üstünde tam oyuk. Yanlar dokunulmaz: genişlik yerinde kalır."""
    if db <= 0: return inst
    sos = butter(4, [1000, 4000], btype="bandpass", fs=fs, output="sos")
    env = np.abs(v).astype(np.float64); a_at, a_bir = np.exp(-1 / (0.005 * fs)), np.exp(-1 / (0.15 * fs))
    zarf = np.zeros_like(env); z = 0.0
    for i in range(0, len(env), 32):                       # 32 örnekte bir (hız için)
        e = env[i:i + 32].max(); z = (a_at ** 32) * z + (1 - a_at ** 32) * e if e > z else (a_bir ** 32) * z + (1 - a_bir ** 32) * e
        zarf[i:i + 32] = z
    esik = np.percentile(zarf[zarf > 0], 60) * 10 ** (-20 / 20) if np.any(zarf > 0) else 1.0
    var = np.clip((20 * np.log10(zarf + 1e-9) - 20 * np.log10(esik)) / 10.0, 0, 1)
    n = min(inst.shape[1], len(var))
    orta = inst[:, :n].mean(0).astype(np.float64); band = sosfiltfilt(sos, orta)
    out = inst.copy(); out[:, :n] = inst[:, :n] - (band * (1 - 10 ** (-db / 20)) * var[:n])[None, :]
    return out.astype(np.float32)

def yanki(vst, fs, spb, ir, lu=15.0, gecikme_lu=None):
    """Vokal yankısı (yalnız ıslak kısım, (2, n)): kısa plaka 'lu' LU kuru sesin altında; 'gecikme_lu' verilirse
    sürekli dörtlük gecikme de o kadar LU altında. ir: oda.ir_uret(yol, rt60=1.4, on_gecikme_ms=28, parlaklik=0.85, erken=False).
    Ayar, kullanıcının kaydında aşama aşama ölçülerek seçildi (cümle sonundan 80-250 ms sonraki kuyruk): kuyruğu en çok
    sürekli dörtlük gecikme büyütüyordu (önceki hecelerin ekosu cümle sonu boşluğuna düşüyor), plakanın payı küçüktü.
    Bu yüzden sürekli gecikme kapalı. Hitlerle aynı ölçüyle (karışım Demucs ile ayrılıp; hitlerde ortanca -18,7,
    çeyrekler -20,6 … -16,4) plaka 15 LU + atış 18 LU + oda kesici 10 dB çeyrek aralığının kuru ucuna düştü (seçilen;
    vokal_isle varsayılanı); atış 22 + oda kesici 14 aralığın dışında, fazla kuru kaldı. Kaydın sayıları depo dışında."""
    vst = vst.astype(np.float32)
    rev = Pedalboard([HighpassFilter(300), LowpassFilter(8000), Convolution(ir, mix=1.0)])(vst, fs)
    out = wet_at(rev, vst, lu, fs)
    if gecikme_lu is not None and gecikme_lu < 60:
        dly = Pedalboard([HighpassFilter(400), LowpassFilter(5000), Delay(delay_seconds=spb, feedback=0.22, mix=1.0)])(vst, fs)
        out = out + wet_at(dly, vst, gecikme_lu, fs)
    return out

def _zarf_db(x, fs, adim=0.01, pencere=0.06):
    hop = int(adim * fs); n = len(x) // hop
    e = (x[:n * hop].astype(np.float64) ** 2).reshape(n, hop).mean(1)
    k = max(1, int(round(pencere / adim)))
    return 10 * np.log10(np.convolve(e, np.ones(k) / k, "same") + 1e-12), hop

def esitle(x, fs, satirlar, satir_g=0.7, hece_g=0.8, sinir_satir=4.0, sinir_hece=8.0, pay=3.0, taban=20.0, ses=None):
    """satirlar: [(bas_sn, son_sn[, grup]), ...] şarkı zamanında. Önce her satırın ortanca seviyesi kendi grubundaki (bölüm:
    "Kıta 1", "Nakarat" ...) satırların ortancasına 'satir_g' oranında çekilir (en çok ±sinir_satir dB): bölümler arası fark
    (nakarat kıtadan yüksek) korunur; bütün satırları tek ortancaya çekmek nakarat-kıta farkını yarıya indirmişti. Sonra satır içinde, satırın ortancasından 'pay' dB'den fazla alçak
    çerçeveler (60 ms) farkın 'hece_g' katı kadar açılır (en çok +sinir_hece dB); satırın 'taban' dB altındaki çerçevelere
    (nefes, sessizlik) dokunulmaz. Kazanç 40 ms'de yumuşar. Yalnız yükseltir (hece), sesi kısmaz: tepe kontrolü kompresörde.
    ses: örnek başına 0-1 sesli (perdeli) maskesi verilirse hece açma yalnız sesli yerde olur: odanın kuyruğu açılmaz."""
    x = x.astype(np.float64); lv, hop = _zarf_db(x, fs); n = len(lv)
    sm = None if ses is None else np.asarray(ses[:n * hop], dtype=np.float64).reshape(n, hop).mean(1)
    g = np.zeros(n); med = []
    satirlar = [tuple(t) + (0,) * (3 - len(t)) for t in satirlar]
    olc = _metre(fs)
    for a, b, _ in satirlar:                  # satırın gürlüğü: LUFS (kulak ağırlıklı); kendi tepesine göre ortanca yanıltıyordu
        i0, i1 = max(int(a / (hop / fs)), 0), min(int(b / (hop / fs)) + 1, n)
        if i1 - i0 < 5: med.append(np.nan); continue
        lu = olc.integrated_loudness(x[int(a * fs):int(b * fs)]) if (b - a) > 0.5 else -np.inf
        if np.isfinite(lu): med.append(lu); continue
        seg = lv[i0:i1]; akt = seg > seg.max() - 25
        med.append(np.median(seg[akt]) if akt.any() else np.nan)
    gruplar = {}
    for (_, _, k), m in zip(satirlar, med): gruplar.setdefault(k, []).append(m)
    for (a, b, k), m in zip(satirlar, med):
        if not np.isfinite(m): continue
        ort = np.nanmedian(gruplar[k])
        i0, i1 = max(int((a - 0.05) / (hop / fs)), 0), min(int((b + 0.25) / (hop / fs)) + 1, n)
        gs = float(np.clip((ort - m) * satir_g, -sinir_satir, sinir_satir))
        ic = lv[max(int(a / (hop / fs)), 0):min(int(b / (hop / fs)) + 1, n)]
        ic_m = np.median(ic[ic > ic.max() - 25]) if len(ic) else m
        seg = lv[i0:i1] + gs; mm = ic_m + gs
        acik = np.clip(((mm - pay) - seg) * hece_g, 0, sinir_hece)
        acik *= np.clip((seg - (mm - taban)) / 6.0, 0, 1)     # sessizliğe yaklaşırken açma azalır: kuyruk birden kesilmez
        if sm is not None: acik *= np.clip(sm[i0:i1] * 2 - 0.4, 0, 1)
        g[i0:i1] = gs + acik
    k = 4; g = np.convolve(g, np.ones(k) / k, "same")
    return (x * 10 ** (np.interp(np.arange(len(x)), np.arange(n) * hop + hop / 2, g) / 20)).astype(np.float32)

def sesli_not(v, fs, histirti_db=-36.0, tohum=7):
    """Telefonla alınmış sesli not rengi (mono, (n,)): 220 Hz altı ve 6,5 kHz üstü kesik, 2,5 kHz önde, 400 Hz çamuru az,
    telefonun otomatik kazancı gibi sıkı kompresör; sesin 'histirti_db' altında hafif hışırtı (kaydın tamamında, nota
    aralarında da: sesli notun kendi zemini). Ses yüksekliği girişle aynı tutulur."""
    v = v.astype(np.float32)
    y = Pedalboard([HighpassFilter(220), LowpassFilter(6500), PeakFilter(400, -3.0, 1.0), PeakFilter(2500, 3.5, 0.8),
                    Compressor(threshold_db=-28, ratio=5, attack_ms=4, release_ms=150), Distortion(drive_db=4)])(v[None, :], fs)[0]
    m = _metre(fs); lv_, ly = m.integrated_loudness(v), m.integrated_loudness(y)
    if np.isfinite(lv_) and np.isfinite(ly): y = y * 10 ** ((lv_ - ly) / 20)
    r = np.random.default_rng(tohum).standard_normal(len(y))
    r = Pedalboard([HighpassFilter(1500), LowpassFilter(7000)])(r[None, :].astype(np.float32), fs)[0]
    rms = np.sqrt(np.mean(y[np.abs(y) > 1e-4] ** 2)) if np.any(np.abs(y) > 1e-4) else 0.0
    r = r / (np.sqrt(np.mean(r ** 2)) + 1e-12) * rms * 10 ** (histirti_db / 20)
    return (y + r).astype(np.float32)

def kuyruk_kes(x, fs, ses, satirlar, derinlik=10.0, alt=12.0, bekle=0.04, en_uzun=0.5, nefes=0.25, yumusat=0.0):
    """Oda kuyruğu kesici (telefon kaydının kendi yankısı için): perdesiz aralıklar en az 120 ms sürüyorsa, aralığın
    başından 'bekle' sn sonra en çok 'en_uzun' sn boyunca, satır ortancasının 'alt' dB altındaki çerçeveler 'derinlik' dB
    kısılır. Bir sonraki sesten önceki 'nefes' sn'ye dokunulmaz (nefes kalır); kısa ünsüzler (s, ş, t) 120 ms'den kısa
    olduğu için etkilenmez. Telefon kaydının odası tek başına hitlerin kuyruğundan ıslaktı; kompresör bunu büyütüyor."""
    x = x.astype(np.float64); lv, hop = _zarf_db(x, fs, pencere=0.03); n = len(lv); fr = hop / fs
    sm = np.asarray(ses[:n * hop], dtype=np.float64).reshape(n, hop).mean(1) > 0.5
    ref = np.full(n, np.nan)
    for a, b in satirlar:
        i0, i1 = max(int(a / fr), 0), min(int((b + 0.6) / fr), n)
        seg = lv[i0:i1]
        if len(seg) > 5: ref[i0:i1] = np.median(seg[seg > seg.max() - 25])
    g = np.zeros(n); i = 0
    while i < n:
        if sm[i]: i += 1; continue
        j = i
        while j < n and not sm[j]: j += 1
        if (j - i) * fr >= 0.12 and i > 0:
            a0 = i + int(bekle / fr); a1 = min(i + int(en_uzun / fr), j - int(nefes / fr))
            for k in range(a0, a1):
                if np.isfinite(ref[k]) and lv[k] < ref[k] - alt: g[k] = -derinlik
        i = j
    if yumusat > 0:                                           # 21 Aralık: 3 çerçeve kutu ~14 dB / 30 ms basamak yapıyordu
        L = max(3, int(round(yumusat / fr)) | 1); w = np.hanning(L + 2)[1:-1]; g = np.convolve(g, w / w.sum(), "same")
    else:
        g = np.convolve(g, np.ones(3) / 3, "same")
    return (x * 10 ** (np.interp(np.arange(len(x)), np.arange(n) * hop + hop / 2, g) / 20)).astype(np.float32)

def nefes_bul(x, fs, en_kisa=0.16, harm=0.45, c_alt=500.0, c_ust=4200.0, taban_db=45.0, koru=0.03):
    """Nefes öbekleri [(bas_sn, son_sn)]: 30 ms çerçevede (10 ms adım) perdesiz (öz ilinti tepesi 2-14 ms gecikmede < harm),
    ağırlık merkezi c_alt..c_ust Hz (nefes; "s" ve "ş" daha tizde), seviyesi en yüksek yerin taban_db altından yüksek ve en az
    en_kisa sn süren yerler. Perdeli çerçeveye 'koru' sn kala durur (sesli hecenin başı kalır). Ses/perde maskesine
    güvenilmez: maske nefesin çoğunu sesli sayıyordu (20 Aralık denemesi)."""
    x = np.asarray(x, dtype=np.float64); hop = int(0.01 * fs); W = int(0.03 * fs); n = (len(x) - W) // hop
    if n <= 0: return []
    out, kr = [], int(round(koru / 0.01))
    e_all, c_all, h_all = np.empty(n), np.empty(n), np.empty(n)
    win = np.hanning(W); fr = np.fft.rfftfreq(W, 1 / fs); lo, hi = int(0.002 * fs), int(0.014 * fs)
    for s0 in range(0, n, 4000):                                              # bellek: 40 sn'lik parçalar
        k = np.arange(s0, min(n, s0 + 4000))
        F = x[np.arange(W)[None, :] + hop * k[:, None]] * win[None, :]
        e_all[k] = 10 * np.log10((F ** 2).mean(1) + 1e-14)
        S = np.abs(np.fft.rfft(F, axis=1)); c_all[k] = (S * fr[None, :]).sum(1) / (S.sum(1) + 1e-12)
        P = np.fft.irfft(np.abs(np.fft.rfft(F, 2 * W, axis=1)) ** 2, axis=1)[:, :W]
        h_all[k] = (P[:, lo:hi] / (P[:, :1] + 1e-12)).max(1)
    top = np.percentile(e_all, 99)
    br = (h_all < harm) & (c_all > c_alt) & (c_all < c_ust) & (e_all > top - taban_db)
    perde = h_all > 0.6
    i = 0
    while i < n:
        if not br[i]: i += 1; continue
        j = i
        while j < n and br[j]: j += 1
        b = j
        while b > i and np.any(perde[b:min(b + kr + 1, n)]): b -= 1
        if (b - i) * 0.01 >= en_kisa: out.append((i * 0.01, b * 0.01 + W / fs / 2))
        i = j
    return out

def nefes_kis(x, fs, ses=None, derinlik=9.0, araliklar=None, rampa=0.02, kosinus=False, koru_ses=False, **kw):
    """Nefes kısıcı (20 Aralık: kullanıcı "bazı yerlerde nefes alışlarım var" dedi): nefes_bul'un bulduğu öbekler
    'derinlik' dB kısılır, kenarlar 'rampa' sn'de yumuşar. Nefes silinmez, geri çekilir (tamamen silinen nefes yapay duyulur).
    araliklar: [(bas, son)] verilirse yalnız bu aralıklara düşen kısım kısılır (satır araları; satır içindeki
    nefesli heceye dokunulmasın diye).
    koru_ses: ses (perde maskesi, 0-1) 0,5'i geçen yerler (±30 ms) kısılmaz. 21 Aralık: kalın seste (periyot
    30 ms pencereye göre uzun) öz ilinti tepesi pencere yüzünden 0,45'in altında kalabiliyor; uzun tutulan "i"
    ünlüsü nefes sanılıp ortasından 9 dB çukur açılıyordu. Satır arası nefesler için nefes_zarfi var.
    kosinus: kenar dB alanında yükseltilmiş kosinüs (21 Aralık: 20 ms doğrusal kenar 9 dB'de "tık" sayılıyordu; 0,06 öneri)."""
    x = np.asarray(x, dtype=np.float32); g = np.ones(len(x)); gdb = np.zeros(len(x))
    r = int(rampa * fs)
    obek = nefes_bul(x, fs, **kw)
    if araliklar is not None:
        obek = [(max(a, p), min(b, q)) for a, b in obek for p, q in araliklar if min(b, q) > max(a, p)]
    if koru_ses and ses is not None and len(obek):
        sm = np.asarray(ses, dtype=np.float64); hop = int(0.01 * fs)
        v = np.array([sm[i:i + hop].max() > 0.5 for i in range(0, len(sm), hop)])
        v = np.convolve(v.astype(float), np.ones(7), "same") > 0                # ±30 ms pay
        yeni = []
        for a, b in obek:
            k0, k1 = int(a * 100), min(int(np.ceil(b * 100)), len(v))
            serbest = np.flatnonzero(~v[k0:k1])
            for p in np.split(serbest, np.where(np.diff(serbest) > 1)[0] + 1):
                if len(p): yeni.append((max(a, (k0 + p[0]) / 100), min(b, (k0 + p[-1] + 1) / 100)))
        obek = yeni
    for a, b in obek:
        i0, i1 = max(int(a * fs), 0), min(int(b * fs), len(x))
        if i1 - i0 < 2 * r: continue
        if kosinus:
            w = np.ones(i1 - i0); u = np.arange(r) / r; w[:r] = 0.5 - 0.5 * np.cos(np.pi * u); w[-r:] = w[:r][::-1]
            gdb[i0:i1] = np.minimum(gdb[i0:i1], -derinlik * w); continue
        w = np.ones(i1 - i0); w[:r] = np.linspace(0, 1, r); w[-r:] = np.linspace(1, 0, r)     # kısma ağırlığı: ortada tam
        g[i0:i1] = np.minimum(g[i0:i1], 1 - (1 - 10 ** (-derinlik / 20)) * w)
    return (x * (10 ** (gdb / 20) if kosinus else g)).astype(np.float32)

def sibilant(x, fs, derinlik=7.0, bant=(3000, 9000), esik=0.3):
    """Islık kesici (de-esser): 3-9 kHz bandının o andaki payı (genlik oranı) 'esik'i geçince yalnız o bandı kısar;
    payın iki katında tam 'derinlik' dB. Sesli harflere dokunmaz (onlarda pay 0,1 dolayında).
    18 Aralık (4) ölçümü: BLOK3/Çakal/Poizi vokal kanalında 3-6 kHz payı 0,02 (0,01-0,04). Telefon kaydında nakaratta
    bandın üstüne çıkıyordu; fazlalığın neredeyse tamamı "ş/ç/s" anlarındaydı ("hiçbi' şey olmamış")."""
    if derinlik <= 0: return x
    x64 = x.astype(np.float64); b = sosfiltfilt(butter(4, list(bant), btype="bandpass", fs=fs, output="sos"), x64)
    n = int(0.004 * fs); k = np.ones(n) / n
    eb = np.sqrt(np.convolve(b ** 2, k, "same") + 1e-14); et = np.sqrt(np.convolve(x64 ** 2, k, "same") + 1e-14)
    az = np.clip(20 * np.log10(eb / et / esik + 1e-9) / 6.0, 0, 1) * derinlik
    az = az * (et > np.percentile(et, 95) * 10 ** (-40 / 20))
    m = int(0.003 * fs); g = np.convolve(10 ** (-az / 20), np.ones(m) / m, "same")
    return (x64 - b * (1 - g)).astype(np.float32)

def kirp(x, tavan_db=-1.0, diz=0.7):
    """Yumuşak kırpma, 4 kat örneklemede (hype.limit ile aynı): tepeyi anında keser; sınırlayıcı gibi arkasından
    karışımı kısmaz (her kick'te altyapının çökmesi buradan geliyordu). x: (2, n)."""
    from scipy.signal import resample_poly
    u = resample_poly(x.astype(np.float64), 4, 1, axis=-1)
    c = 10 ** (tavan_db / 20); d = diz * c; a = np.abs(u)
    u = np.sign(u) * np.where(a <= d, a, d + (c - d) * np.tanh((a - d) / (c - d)))
    return np.clip(resample_poly(u, 1, 4, axis=-1), -1.0, 1.0).astype(np.float32)

def perde_onar(f0, fp_ms, sapma=4.0, pencere_ms=75.0, dusus=6.0):
    """WORLD'den önce perde izini onarır (20 Aralık, "cızırtı"): harvest alçak satır sonlarında ve hırıltılı seste
    (vocal fry) perdeyi bir anda oktav ya da beşli aşağı/yukarı kaçırıyor; o yanlış perdeyle yeniden sentezlenen ses
    hırıltılı, cızırtılı çıkıyor. Her sesli parçada: kayan ortancadan 'sapma' yarım sesten çok ayrılan kare ortancaya;
    parçanın ortancasından 'dusus' yarım ses aşağı düşen kuyruk kareleri son sağlam perdede tutulur.
    Ortanca süzgeci basamağı korur: gerçek atlamalar (ezgi) kalır. Dönüş: (onarılmış f0, onarılan kare sayısı)."""
    from scipy.ndimage import median_filter
    f = f0.copy(); v = f > 0; n_on = 0
    if not v.any(): return f, 0
    st = np.where(v, 12 * np.log2(np.maximum(f, 1e-6) / 440) + 69, 0.0)
    k = max(3, int(round(pencere_ms / fp_ms)) | 1)
    idx = np.where(v)[0]
    for r in np.split(idx, np.where(np.diff(idx) > 1)[0] + 1):
        if len(r) < 5: continue
        s = st[r].copy(); m = median_filter(s, size=min(k, len(r) | 1), mode="nearest")
        kot = np.abs(s - m) > sapma
        orta = np.median(s); kot |= s < orta - dusus
        if not kot.any(): continue
        iyi = ~kot
        if not iyi.any(): continue
        s[kot] = np.interp(np.where(kot)[0], np.where(iyi)[0], s[iyi])   # aradaysa iki sağlam kare arasında, uçtaysa son sağlam perdede
        f[r] = 440 * 2 ** ((s - 69) / 12); n_on += int(kot.sum())
    return f, n_on

def sinirla(x, fs, tavan_db=-1.0, ileri_ms=5.0, birak_ms=80.0):
    """İleri bakışlı tepe sınırlayıcı (20 Aralık, "cızırtı"): tepe 4 kat örneklemede bulunur, kazanç tepe gelmeden
    ileri_ms içinde iner, birak_ms ile döner; kalan küçük aşımlara çok sert dizli kırpma. Aynı yükseklikte (-12 LUFS)
    eski yumuşak kırpmanın 2-12 kHz bozulması (en kötü %5 pencere) sinyalin 12-14 dB altındaydı, bunda 30 dB'den fazla
    altında. Kazanç inişi zamanın %95'inde 1,5 dB'den az: pompalama duyulmaz. x: (2, n)."""
    from scipy.signal import resample_poly
    from scipy.ndimage import minimum_filter1d
    c = 10 ** (tavan_db / 20); N = x.shape[1]; Bk = 16
    pk = np.abs(resample_poly(x.astype(np.float64), 4, 1, axis=-1)).max(0)[:4 * N]
    pk = np.pad(pk, (0, 4 * N - len(pk))).reshape(-1, 4).max(1)
    nb = -(-N // Bk); pk = np.pad(pk, (0, nb * Bk - N)).reshape(nb, Bk).max(1)
    L = max(1, int(ileri_ms / 1000 * fs / Bk))
    g = minimum_filter1d(np.minimum(1.0, c / np.maximum(pk, 1e-9)), size=2 * L + 1)
    rel = np.exp(-Bk / (birak_ms / 1000 * fs)); out = np.empty_like(g); cur = 1.0
    for i in range(nb):                                       # iniş anında (ileri bakış zaten önden indirdi), dönüş yavaş
        cur = g[i] if g[i] < cur else g[i] + (cur - g[i]) * rel
        out[i] = cur
    sm = np.minimum(np.convolve(np.pad(out, (L, L), mode="edge"), np.ones(L) / L, "same")[L:-L], out)
    return kirp(x * np.interp(np.arange(N), np.arange(nb) * Bk + Bk / 2, sm)[None, :], tavan_db, 0.9)

def sikistir(x, fs, kirpma_db=2.5, esik_db=-28.0, oran=4.0, atak_ms=5.0, birak_ms=120.0):
    """Vokal veriyolu sıkıştırması (kuru sese, yankıdan önce): kompresör (eşik tepeye göre), ardından tepeden 'kirpma_db'
    yumuşak kırpma. 18 Aralık (4) ölçümü, BLOK3/Çakal/Poizi vokal kanalı: 0,4 sn'lik seviyenin oynaklığı 2,4 dB (1,6-2,8),
    tepe/ortalama 14,9 dB (13,8-15,4). Telefon kaydı öbür işlemlerden sonra ikisinde de bandın üstünde kalıyordu.
    21 Aralık (saflık ölçüsü): Windows kaydında -28/4:1 her şeyi sıkıştırıyordu (seviye oynaklığı hit bandının altına
    indi); perdesiz yerler (nefes, oda, ünsüz) sesliye göre belirgin biçimde açıldı.
    Windows kaydı için öneri: esik_db -20, oran 3, atak 10, bırak 150 (oynaklık hit bandına döndü)."""
    tp = float(np.max(np.abs(x))) + 1e-9
    y = Compressor(threshold_db=esik_db, ratio=oran, attack_ms=atak_ms, release_ms=birak_ms)((x / tp)[None, :].astype(np.float32), fs)[0].astype(np.float64)
    if kirpma_db > 0:                      # 20 Aralık: 4 kat örneklemede (örneklemesiz kırpma katlanma yapıyordu: "cızırtı")
        from scipy.signal import resample_poly
        u = resample_poly(y, 4, 1)
        c = np.max(np.abs(u)) * 10 ** (-kirpma_db / 20); z = 0.6 * c; a = np.abs(u)
        u = np.sign(u) * np.where(a <= z, a, z + (c - z) * np.tanh((a - z) / (c - z)))
        y = resample_poly(u, 1, 4)[:len(y)]
    return (y * tp).astype(np.float32)

def genislet(x, fs, derinlik_db=8.0, esik_db=-32.0, oran=2.0):
    """Aşağı genişletici (stüdyodaki expander/kapı): sıkıştırmanın yükselttiği oda gürültüsünü duraklarda geri indirir.
    Eşik, sesin yüksek yerlerinin (95. yüzdelik, 10 ms'lik) bu kadar dB altında; altındaki düzeyler 'oran' ile iner,
    en çok 'derinlik_db'. Ünsüzler (s, ş, t) eşiğin üstünde kalır. Açılış 3 ms, bırakış 120 ms, bekleme 40 ms."""
    w = int(0.010 * fs); n = len(x) // w
    if n < 4 or derinlik_db <= 0: return x.astype(np.float32)
    e = 10 * np.log10(np.mean(x[:n * w].reshape(n, w) ** 2, axis=1) + 1e-14)
    ust = np.percentile(e[e > -90], 95) if np.any(e > -90) else 0.0
    t = ust + esik_db
    g = np.clip((e - t) * (oran - 1), -derinlik_db, 0.0)          # dB, eşik altında negatif
    bek = 4                                                       # 40 ms: kısa duraklarda kapı açılıp kapanmasın
    g = np.array([g[max(0, i - bek):i + 1].max() for i in range(n)])
    out = np.empty(n); a_k, r_k = np.exp(-10 / 3.0), np.exp(-10 / 120.0)
    s = 0.0
    for i in range(n):                                            # açılış hızlı, bırakış yavaş (dB alanında)
        k = a_k if g[i] > s else r_k
        s = k * s + (1 - k) * g[i]; out[i] = s
    gs = np.interp(np.arange(len(x)), np.arange(n) * w + w / 2, 10 ** (out / 20))
    return (x * gs).astype(np.float32)


# ---- 21 Aralık: satır zamanı (ölçülen) ve satır arası nefes zarfı ----
def ozellik(x, fs, hop=0.01, win=0.03):
    """10 ms adım, 30 ms Hann: e (dB), c (ağırlık merkezi Hz), h (öz ilinti tepesi 2-14 ms, 0-1), t (çerçeve ortası sn)."""
    x = np.asarray(x, dtype=np.float64); H = int(hop * fs); W = int(win * fs); n = (len(x) - W) // H
    e, c, h = np.empty(n), np.empty(n), np.empty(n)
    w = np.hanning(W); fr = np.fft.rfftfreq(W, 1 / fs); lo, hi = int(0.002 * fs), int(0.014 * fs)
    for s0 in range(0, n, 4000):
        k = np.arange(s0, min(n, s0 + 4000))
        F = x[np.arange(W)[None, :] + H * k[:, None]] * w[None, :]
        e[k] = 10 * np.log10((F ** 2).mean(1) + 1e-14)
        S = np.abs(np.fft.rfft(F, axis=1)); c[k] = (S * fr[None, :]).sum(1) / (S.sum(1) + 1e-12)
        P = np.fft.irfft(np.abs(np.fft.rfft(F, 2 * W, axis=1)) ** 2, axis=1)[:, :W]
        h[k] = (P[:, lo:hi] / (P[:, :1] + 1e-12)).max(1)
    return dict(e=e, c=c, h=h, t=np.arange(n) * hop + win / 2)

def _satir_seviye(e, t, ls, le):
    k = (t >= ls) & (t <= le); seg = e[k]
    return float(np.median(seg[seg > seg.max() - 25])) if seg.size else np.nan

KORU = {**{h: (0.15, 0.06) for h in "sşçzfj"}, 'h': (0.10, 0.06), **{h: (0.06, 0.03) for h in "ktp"}}

def zaman_bul(x, ses, satirlar, fs, koru_ses=False):
    """Her satır için dict(on, bas, gir, bit, sonum, ref). satirlar: [(bölüm, söz, ls, le)]. x: zincirden önceki lead
    (şarkı zamanında), ses: perde maskesi (0-1). Sesli çerçeve: maske >0,5, h>0,5, ağırlık merkezi <3 kHz, satırın 20 dB
    altından yüksek. Ötümsüz ünsüzle başlayan satırda (s, ş, ç, h, k, t, p ...) baş geriye doğru korunur.
    koru_ses: satır sonu, sesli sonun hemen ardından kesintisiz süren (en çok 30 ms ara) gevşek sesliye (h>0,35, ağırlık
    merkezi <2,6 kHz) kadar uzar; satır başı da geriye doğru, en çok 0,2 sn'lik ötümsüz ünsüz köprüsüyle, satır
    seviyesine yakın (en çok 12 dB altı) gevşek sesliye (h>0,3, ağırlık merkezi <2 kHz, en az iki ardışık çerçeve) kadar
    uzar; nefes tizde kaldığı için girmez.
    21 Aralık: kalın seste uzun tutulan "i"de h 0,5'in altında kalıyordu (nefes_kis'teki sorunun aynısı); satır sonu
    ünlünün ortasında sayılıyor, uzatılan "gibiii" kuyruk diye kısılıyordu. Son "Bi' utanmasam"da kısık söylenen "Bi'"
    de satır öncesi boşluk sanılıp zarfla kısılıyordu.
    21 Aralık (4): koru_ses ile sönüm (satır sonundan sonra seviyenin sürdüğü yer) perdesiz ve tiz iki çerçevede durur.
    Satırın hemen ardından alınan nefes sönüm sayılıyor, boşluk daralıyor, zarf nefese ulaşamıyordu."""
    F = ozellik(x, fs); t, e, h, c = F['t'], F['e'], F['h'], F['c']
    sm = np.asarray(ses)[np.clip((t * fs).astype(int), 0, len(ses) - 1)]
    T = []
    for i, (sec, txt, ls, le) in enumerate(satirlar):
        ref = _satir_seviye(e, t, ls, le)
        v = (sm > 0.5) & (h > 0.5) & (c < 3000) & (e > ref - 20)
        k0, k1 = np.searchsorted(t, ls - 0.35), np.searchsorted(t, ls + 0.6)
        ko = None
        for k in range(k0, k1 - 4):
            erken = t[k] < ls - 0.15
            if (v[k:k + 4].sum() >= (4 if erken else 3)) and v[k] and (not erken or (h[k:k + 4] > 0.6).sum() >= 3):
                ko = k; break
        if ko is None: ko = int(np.searchsorted(t, ls))
        if koru_ses:                                                          # kısık/kalın satır başı ("Bi' u-tan..."): geriye doğru
            vb = (sm > 0.5) & (h > 0.3) & (c < 2000) & (e > ref - 12)         # gevşek sesli, ötümsüz ünsüz köprüsü en çok 0,2 sn
            kmin = int(np.searchsorted(t, max(ls - 0.15, t[ko] - 0.6)))
            k, ilk = ko - 1, ko
            while k >= max(kmin, 1) and t[ilk] - t[k] <= 0.2:
                if vb[k] and vb[k - 1]: ilk = k - 1; k -= 2
                else: k -= 1
            ko = ilk
        on = t[ko] - 0.015
        bas_harf = txt.lstrip('"\'').lower()[:1]
        if bas_harf in KORU:
            lim, taban = KORU[bas_harf]; j = ko - 1
            while j >= 0 and t[ko] - t[j] <= lim and e[j] > ref - 24: j -= 1
            bas, gir = min(on - taban, t[j + 1] - 0.015) - 0.02, 0.05
        else:
            bas, gir = on - 0.01, 0.03
        T.append(dict(on=float(on), bas=float(bas), gir=gir, ref=float(ref), ko=int(ko)))
    for i, (sec, txt, ls, le) in enumerate(satirlar):
        ref = T[i]['ref']
        v = (sm > 0.5) & (h > 0.5) & (c < 3000) & (e > ref - 25)
        son_sinir = T[i + 1]['bas'] - 0.05 if i + 1 < len(satirlar) else le + 1.5
        kk = np.where(v & (t >= T[i]['on']) & (t <= son_sinir))[0]
        bit = t[kk[-1]] + 0.015 if len(kk) else le
        if koru_ses and len(kk):                                              # sesli sonun ardından gevşek koşulla devam
            vg = (sm > 0.5) & (h > 0.35) & (c < 2600) & (e > ref - 25)
            k, bos = kk[-1] + 1, 0
            while k < len(t) and t[k] <= son_sinir and bos <= 3:
                if vg[k]: bos, bit = 0, t[k] + 0.015
                else: bos += 1
                k += 1
        bit = max(bit, min(le - 0.2, son_sinir))
        k = np.searchsorted(t, bit); kmax = np.searchsorted(t, min(bit + 0.3, son_sinir))
        while k < kmax and e[k] > ref - 28:
            if koru_ses and k + 1 < len(t) and h[k] < 0.35 and h[k + 1] < 0.35 and c[k] > 2000 and c[k + 1] > 2000:
                break                                                         # 21 Aralık (4): nefes sönüm sayılmaz
            k += 1
        T[i].update(bit=float(bit), sonum=float(min(t[k] if k < len(t) else bit, son_sinir)))
    return T

def _rc(u): return 0.5 - 0.5 * np.cos(np.pi * np.clip(u, 0, 1))

def sus_kazanc(n, fs, araliklar):
    """Elle verilen aralıkların kazancı (doğrusal, (n,)). araliklar: [(a, b, rampa, dB)]; aralık içinde dB kadar kısılır,
    kenarlar dB alanında yükseltilmiş kosinüs ('rampa' sn, aralığın içinde). 21 Aralık (4): kullanıcının işaretlediği
    nefes ve yutkunmalar satır penceresinin içinde kalıyordu; kompresör onları sesin birkaç dB altına çekmişti. Zincirden
    sonra uygulanır: kompresör geri açamaz. Uzun rampa, uzatılan satır sonunu sönümlemek için (kompresör sönümü düzlüyordu)."""
    gdb = np.zeros(n); tt = np.arange(n) / fs
    for a, b, r, d in araliklar:
        i0, i1 = max(int(a * fs), 0), min(int(b * fs), n)
        if i1 <= i0: continue
        u = tt[i0:i1]; w = np.ones(i1 - i0)
        if r > 0: w = np.minimum(np.minimum(w, _rc((u - a) / r)), _rc((b - u) / r))
        gdb[i0:i1] = np.minimum(gdb[i0:i1], -d * w)
    return 10 ** (gdb / 20)

def nefes_zarfi(T, n, fs, G=24.0, G_uzun=40.0, uzun=1.2, tf_cik=0.12, tf_gir=0.05, tf_cik_uzun=0.25):
    """Satır arası kazanç (doğrusal, (n,)) ve her boşluğun tam kısılmış düzlüğü [(a, b) ya da None]. Boşluk: önceki satırın
    doğal sönümünün bittiği yerden (sonum) bu satırın korunan başına (bas); orada -G dB, önceki sesten 'uzun' sn'den çok sonra
    gelen satırın önünde -G_uzun dB. Kenarlar dB alanında yükseltilmiş kosinüs; giriş bas'ta tam 0 dB. Kısa boşlukta kenarlar
    kısalır, sığmazsa derinlik orantılı azalır."""
    gdb = np.zeros(n); tt = np.arange(n) / fs
    bosluk = [(0.0, T[0]['bas'], True, T[0].get('gir', tf_gir))] + [(T[i - 1]['sonum'], T[i]['bas'], T[i]['bas'] - T[i - 1]['bit'] > uzun,
              T[i].get('gir', tf_gir)) for i in range(1, len(T))] + [(T[-1]['sonum'], n / fs, True, tf_gir)]
    plato = []
    for a, b, u, gir in bosluk:
        if b - a < 0.06: plato.append(None); continue
        g = G_uzun if u else G
        t1, t2 = (tf_cik_uzun if u else tf_cik), gir
        if a <= 0.0: t1 = 0.0
        if b >= n / fs: t2 = 0.0
        if not u: t1 = min(t1, 0.4 * (b - a)); t2 = min(t2, max(0.3 * (b - a), 0.02))
        if t1 + t2 > b - a:
            k = (b - a) / (t1 + t2); g *= k; t1 *= k; t2 *= k
        i0, i1 = int(a * fs), min(int(b * fs), n)
        u_ = tt[i0:i1]; d = np.ones(i1 - i0)
        if t1 > 0: d = np.minimum(d, _rc((u_ - a) / t1))
        if t2 > 0: d = np.minimum(d, _rc((b - u_) / t2))
        gdb[i0:i1] = np.minimum(gdb[i0:i1], -g * d)
        plato.append((a + t1, b - t2))
    return 10 ** (gdb / 20), plato
