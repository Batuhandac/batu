"""Rehber vokal v2: Türkçe sinirsel konuşma sesini melodiye oturtur (konuşmadan şarka).

MBROLA'nın robot sesi yerine Piper'ın Türkçe erkek sesini (dfki, ~100 Hz) kullanır:
1. Her satırı söylenen haliyle ("bi", "dicektim") konuşturur, fonem başına süreyi alır.
2. Fonemleri hecelere böler (ünlü = hece çekirdeği, Türkçe hece kuralı).
3. WORLD vokoderiyle sesi ayrıştırır; her heceyi notasının süresine gerer
   (ünsüzler doğal uzunlukta, ünlü notanın sonuna kadar), perdeyi melodiye çeker,
   notalar arasında kısa kayış ve uzun notada hafif titreme ekler.
Anlaşılırlık için (konuşma tanıma ile ölçüldü): ünlüler şarkıdaki gibi açık söylenir
(æ->e, ɪ->i, ʊ->u); uzun ünlüde geçişler konuşma hızında kalır, orta kısım tek yönde
yavaşça ilerler (ileri-geri gezinme "nınını" diye duyuluyordu); k, t, b, g gibi
patlamalılardan önce kısa kapanma konur (yoksa "gel"in g'si eriyordu); ünlü yalnız dolu
kısmından uzatılır (satır sonunda sönen ya da ötümsüzleşen ünlüde nota sessiz kalıyordu);
ezgide iki kelime arasında nefes varsa konuşturucuya virgül verilir (yoksa kelimeleri ulayıp
"musun eski"yi "musu neski" diye söylüyordu). İki ünlü arasındaki tek "l" bu seste eriyor
("siliyorum" -> "seviyorum" duyuluyordu); öyle yerlerde tanım dosyasında hece "sil[si]" diye
yazılır: söylenen "sil-li", ekranda görünen "si-li".

Kullanım: [TON=-3] python3 sarkici.py <zamanlama.json> <cikti.wav> [ses_modeli.onnx]
  TON: yarım ses kaydırma (kalın ses için -3 = Mi minör, -5 = Re minör).
Ses modeli yoksa indirilir (rhasspy/piper-voices, tr_TR-dfki-medium).
LİSANS: Ses modeli CC BY-NC-SA 4.0 (dfki-ot-data). Bu araçla çıkan vokal yalnızca prova
içindir, ticari yayına girmez. Asıl vokal sanatçının kendi sesi olacak.
Gerekenler: pip install piper-tts onnx pyworld soundfile
"""
import sys, os, json, math, random, urllib.request
import numpy as np, soundfile as sf, pyworld as pw

FS = 22050
FP = 5.0                       # WORLD çerçeve aralığı (ms)
UNLU = set("aeiɪɯoøuyœʏʊɛæɑɔ")
ATLA = {"ˈ", "ˌ", " ", ",", ".", "?", "!", ";", ":", "-", "_", "^", "$"}
DURAK_SESSIZ = {"p", "t", "k", "c", "q", "tʃ"}   # patlamalılar: önlerine kısa kapanma (sessizlik) konur
DURAK_SESLI = {"b", "d", "g", "ɟ", "dʒ", "ɡ"}       # sesli patlamalılar: kapanmada kısık "ses çubuğu"
ISTEK = "https://huggingface.co/rhasspy/piper-voices/resolve/main/tr/tr_TR/dfki/medium/"
random.seed(11)
DURAK_VIRGUL = float(os.environ.get("DURAK_VIRGUL", "0.25"))     # sn; 0 = kapalı (bkz. soylenen_satir)

def model_yolu(p=None):
    p = p or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".sesler", "tr_TR-dfki-medium.onnx")
    if not os.path.exists(p):
        os.makedirs(os.path.dirname(p), exist_ok=True)
        for ek in ("", ".json"):
            urllib.request.urlretrieve(ISTEK + "tr_TR-dfki-medium.onnx" + ek, p + ek)
    return p

def low(c): return {"I": "ı", "İ": "i"}.get(c, c.lower())

def soylenen_satir(line):
    """Hecelerin söylenen halini, yazılıştaki kelime aralarına göre boşlukla birleştirir."""
    text, pos, out = line["text"], 0, []
    for k, sy in enumerate(line["syl"]):
        while pos < len(text) and not low(text[pos]).isalpha(): pos += 1
        for ch in sy.get("y", sy["t"]):
            if pos < len(text) and text[pos] == "'" and ch != "'": pos += 1
            pos += 1
        out.append(sy["t"])
        if k < len(line["syl"]) - 1:
            j = pos
            while j < len(text) and not low(text[j]).isalpha(): j += 1
            if j > pos:
                # Ezgide iki kelime arasında nefes varsa (DURAK_VIRGUL sn ve üstü) konuşturucuya da virgül verilir:
                # yoksa iki kelimeyi ulayarak söylüyor, öndeki ünsüz sonraki kelimenin başına yapışıyordu
                # ("musun eski" -> "musu neski").
                bos = line["syl"][k + 1]["n"][0][1] - sy["n"][-1][2]
                out.append(", " if DURAK_VIRGUL and bos >= DURAK_VIRGUL else " ")
            else: out.append("")
    return "".join(out)

# Şarkıda ünlüler konuşmadakinden açık ve gergin söylenir: Piper "gel"i [ɟæl], "sin"i [sɪn] diye
# konuşuyor; uzatılınca "gel" "gal", "sin" "sın" gibi duyuluyordu. Söylerken düz ünlüye çevrilir.
SARKI_UNLU = {"æ": "e", "ɛ": "e", "ɪ": "i", "ʊ": "u", "ʏ": "y"}

def fonemler(voice, metin):
    """[(fonem, başlangıç örneği, bitiş örneği, uzun)], ses (float)"""
    cfg = voice.config.phoneme_id_map
    inv = {}
    for k, ids in cfg.items():
        for i in ids: inv.setdefault(i, k)
    ses, liste, t0 = [], [], 0
    for cumle in voice.phonemize(metin):
        cumle = [SARKI_UNLU.get(p, p) if SARKI_UNLU.get(p, p) in cfg else p for p in cumle]
        ids = voice.phonemes_to_ids(cumle)
        a, n = voice.phoneme_ids_to_audio(ids, include_alignments=True)
        a = np.asarray(a, dtype=np.float64)
        t = t0
        for i, s in zip(ids, n):
            ph = inv.get(i, "?")
            if ph in ATLA:
                if liste and ph in ("_",): liste[-1][2] += int(s)   # aradaki boşluk payı önceki foneme
                t += int(s); continue
            if ph == "ː":                                             # uzunluk: önceki foneme eklenir
                if liste: liste[-1][2] += int(s); liste[-1][3] = True
                t += int(s); continue
            liste.append([ph, t, t + int(s), False]); t += int(s)
        ses.append(a); t0 += len(a)
    return [tuple(x) for x in liste], np.concatenate(ses)

def hecele(fon, n):
    """Fonemleri n heceye böler: [(önses [(s,e)], ünlü (s,e), sonses [(s,e)])]"""
    # tʃ / dʒ tek ünsüz
    birim = []
    for ph, s, e, uzun in fon:
        if birim and ph in ("ʃ", "ʒ") and birim[-1][0] in ("t", "d") and not birim[-1][4]:
            p0 = birim[-1]; birim[-1] = (p0[0] + ph, p0[1], e, False, False); continue
        birim.append((ph, s, e, ph in UNLU, uzun))
    ui = [i for i, b in enumerate(birim) if b[3]]
    # ünlü sayısı az ise uzun ünlüleri ikiye böl ("ağaç" -> a-aç, "meğer" -> me-er)
    while len(ui) < n:
        uz = [i for i in ui if birim[i][4]]
        if not uz: break
        i = uz[0]; ph, s, e, _, _ = birim[i]; m = (s + e) // 2
        birim[i:i + 1] = [(ph, s, m, True, False), (ph, m, e, True, False)]
        ui = [i for i, b in enumerate(birim) if b[3]]
    # ünlü sayısı fazla ise yan yana aynı ünlüleri birleştir ("yalvardığım" -> [ɯɯɯ]: dı-ğım için ɯ + ɯɯ)
    while len(ui) > n:
        for k in range(len(birim) - 1, 0, -1):
            if birim[k][3] and birim[k - 1][3] and birim[k][0] == birim[k - 1][0]:
                x, y = birim[k - 1], birim[k]; birim[k - 1:k + 1] = [(x[0], x[1], y[2], True, False)]; break
        else: break
        ui = [i for i, b in enumerate(birim) if b[3]]
    if len(ui) != n: return None
    heceler = []
    for k, v in enumerate(ui):
        bas = 0 if k == 0 else None
        heceler.append([[], (birim[v][1], birim[v][2]), []])
    for k in range(len(ui) + 1):
        a = -1 if k == 0 else ui[k - 1]; b = len(birim) if k == len(ui) else ui[k]
        ara = [(x[1], x[2]) for x in birim[a + 1:b]]
        if k == 0: heceler[0][0] = ara
        elif k == len(ui): heceler[-1][2] = ara
        else:
            sonraki = ara[-1:] if ara else []
            heceler[k - 1][2] = ara[:-1] if ara else []
            heceler[k][0] = sonraki
    return heceler

def hz(m): return 440.0 * 2 ** ((m - 69) / 12)

def satir_soyle(voice, line, oktav=-1, ton=0):
    metin = soylenen_satir(line)
    fon, ses = fonemler(voice, metin)
    syl = line["syl"]
    hec = hecele(fon, len(syl))
    etiket = {s_: p_ for p_, s_, e_, u_ in fon}          # fonem başı -> fonem (tʃ/dʒ başı t/d olarak)
    for p_, s_, e_, u_ in fon:
        if p_ in ("ʃ", "ʒ"):
            for p2, s2, e2, u2 in fon:
                if e2 == s_ and p2 in ("t", "d"): etiket[s2] = p2 + p_
    if hec is None:
        print("  ! hece sayısı tutmadı:", line["key"], metin, file=sys.stderr); return None, None
    f0, t = pw.harvest(ses, FS, frame_period=FP, f0_floor=60, f0_ceil=300)
    sp = pw.cheaptrick(ses, f0, t, FS); ap = pw.d4c(ses, f0, t, FS)
    fr = lambda smp: min(len(f0) - 1, max(0, int(round(smp / FS * 1000 / FP))))
    # çıktı zaman çizelgesi (sn): satır içi göreli
    t_bas = syl[0]["n"][0][1]
    out_f0, out_sp, out_ap = [], [], []
    nb = sp.shape[1]
    ap_tavan = np.linspace(0.02, 0.6, nb) ** 1.0          # ünlüde alçak frekanslar tam periyodik, tizde biraz nefes
    lsp = np.log(np.maximum(sp, 1e-16))
    def kare(x):                                           # kesirli çerçevede log-spektrum ara değeri
        i = int(math.floor(x)); w = x - i; j = min(i + 1, len(f0) - 1)
        return np.exp((1 - w) * lsp[i] + w * lsp[j]), (1 - w) * ap[i] + w * ap[j], f0[i] > 0 or f0[j] > 0
    E = sp.sum(axis=1)
    def kararli(a, b):
        """Ünlünün dolu kısmı: enerjisi tepe değerinin %30'undan yüksek, tepeyi içeren kesintisiz çerçeveler.
        Satır sonunda sönen ("soruyor"un o'su) ya da ötümsüzleşen ("utan"ın u'su, "yut"un u'su) ünlü
        uzatılınca notanın çoğu sessiz kalıyordu; uzatma yalnız bu dolu kısımdan yapılır."""
        b = max(a, b); pk = a + int(np.argmax(E[a:b + 1])); esik = 0.3 * E[pk]; lo = hi = pk
        while lo > a and E[lo - 1] >= esik: lo -= 1
        while hi < b and E[hi + 1] >= esik: hi += 1
        return lo, hi
    def v_cerceve(vs, ve): return fr(vs), max(fr(vs), fr(ve) - 1)
    v_en = [E[slice(*(lambda lo, hi: (lo, hi + 1))(*kararli(*v_cerceve(vs, ve))))].mean() for _, (vs, ve), _ in hec]
    hedef_en = float(np.median(v_en))
    def ekle(src_a, src_b, dur, f_hedef, sesli_zorla=False, perde=None, kazanc=1.0):
        nfr = max(1, int(round(dur * 1000 / FP)))
        a, b = fr(src_a), max(fr(src_a), fr(src_b) - 1)
        n_src = b - a + 1
        klo, khi = kararli(a, b) if sesli_zorla else (a, b)
        g = min(5, n_src // 3) if sesli_zorla else 0         # ünlünün giriş/çıkış geçişi (en çok 25 ms)
        for j in range(nfr):
            if sesli_zorla and nfr > n_src and g > 0 and nfr > 2 * g + 1:
                # Ünlüyü gererken ünsüzden gelen ve ünsüze giden geçişler konuşma hızında kalır
                # (yoksa "gel" uzayınca g/l rengi bütün notaya yayılıp kelime çamurlaşıyor);
                # arada kararlı kısım yavaşça, tek yönde ilerler. Eski ileri-geri gezinme
                # ~7 Hz'lik bir dalgalanma yapıyor, uzun notada "nınınını" diye duyuluyordu.
                k0, k1 = max(a + g, klo), max(max(a + g, klo), min(b - g, khi))
                if j < g: x = a + j
                elif j >= nfr - g: x = min(b, k1 + g) - (nfr - 1 - j)     # çıkış geçişi dolu kısmın hemen ardından
                else: x = k0 + (k1 - k0) * ((j - g) / max(nfr - 2 * g - 1, 1))
            else:
                x = a + (b - a) * (j / max(nfr - 1, 1))
            spx, apx, sesli = kare(min(max(x, 0), len(f0) - 1))
            if sesli_zorla:
                kzz = kazanc
                if g <= j < nfr - g:     # kararlı kısımda hiçbir çerçeve hedefin yarısından sönük kalmasın
                    kzz = max(kazanc, min(40.0, 0.5 * hedef_en / max(float(spx.sum()), 1e-12)))
                apx = np.minimum(apx, ap_tavan); spx = spx * kzz
            out_sp.append(spx); out_ap.append(apx)
            ff = perde(j * FP / 1000) if perde else f_hedef
            out_f0.append(ff if (sesli or sesli_zorla) else 0.0)
    def unsuz(s, e, d, f):
        """Ünsüz. Patlamalıda (k, t, b, g...) sesin %40'ı kadar (en çok 35 ms) kapanma: konuşmadan
        şarkıya geçişte "gel"in g'si, "ben"in b'si ünlülerin arasında eriyip kayboluyordu."""
        ph = etiket.get(s, "")
        if ph in DURAK_SESSIZ | DURAK_SESLI and d >= 0.05:
            kp = min(0.035, 0.4 * d); n = int(round(kp * 1000 / FP)); i = fr(s)
            for _ in range(n):
                if ph in DURAK_SESLI:
                    out_sp.append(sp[i] * 3e-3); out_ap.append(ap[i]); out_f0.append(f)
                else:
                    out_sp.append(sp[i] * 1e-5); out_ap.append(np.ones_like(ap[i])); out_f0.append(0.0)
            ekle(s, e, d - n * FP / 1000, f)
        else:
            ekle(s, e, d, f)
    imlec = -sum(min(max((e - s) / FS, 0.035), 0.11) for s, e in hec[0][0])   # ilk ünsüzler notadan önce
    t_cikis = t_bas + imlec
    for k, sy in enumerate(syl):
        notes = [(m + 12 * oktav + ton, a - t_bas, z - t_bas) for m, a, z in sy["n"]]
        on, (vs, ve), co = hec[k]
        durak = lambda s: etiket.get(s, "") in DURAK_SESSIZ | DURAK_SESLI
        on_d = [min(max((e - s) / FS, 0.06 if durak(s) else 0.035), 0.11) for s, e in on]
        co_d = [min(max((e - s) / FS, 0.035), 0.10) for s, e in co]
        n0 = notes[0][1]; nson = notes[-1][2] - 0.02
        bas = max(imlec, n0 - sum(on_d))
        if bas > imlec + 1e-3:   # sessizlik
            nfr = int(round((bas - imlec) * 1000 / FP))
            for _ in range(nfr):
                out_sp.append(sp[0] * 1e-6); out_ap.append(np.ones_like(ap[0])); out_f0.append(0.0)
            imlec = bas
        if on_d and n0 - imlec < sum(on_d):
            kk = max(n0 - imlec, 0.025 * len(on_d)) / sum(on_d); on_d = [d * kk for d in on_d]
        f_ilk = hz(notes[0][0])
        for (s, e), d in zip(on, on_d): unsuz(s, e, d, f_ilk); imlec += d
        v_bas = imlec; v_son = max(v_bas + 0.06, nson - sum(co_d))
        def perde(tt, notes=notes, v_bas=v_bas):
            ta = v_bas + tt
            cur = notes[0]
            for nt in notes:
                if ta >= nt[1] - 0.001: cur = nt
            i = notes.index(cur)
            f = hz(cur[0])
            if i > 0 and ta - cur[1] < 0.05:                    # notalar arası kayış
                p0 = hz(notes[i - 1][0]); w = (ta - cur[1]) / 0.05
                f = p0 * (f / p0) ** (0.5 - 0.5 * math.cos(math.pi * w))
            elif i == 0 and tt < 0.04 and k > 0:               # heceye hafif alttan giriş
                f = f * 2 ** (-0.35 * (1 - tt / 0.04) / 12)
            uzun = ta - cur[1]
            if cur[2] - cur[1] > 0.4 and uzun > 0.25:          # uzun notada titreme
                derin = min(1.0, (uzun - 0.25) / 0.3) * 0.28
                f = f * 2 ** (derin * math.sin(2 * math.pi * 5.4 * uzun) / 12)
            return f
        kz = float(np.clip(hedef_en / max(v_en[k], 1e-12), 1.0, 16.0))  # sönük ünlüleri kaldır (en çok 12 dB)
        ekle(vs, ve, v_son - v_bas, f_ilk, sesli_zorla=True, perde=perde, kazanc=kz); imlec = v_son
        f_son = hz(notes[-1][0])
        for (s, e), d in zip(co, co_d): unsuz(s, e, d, f_son); imlec += d
    f0o = np.array(out_f0, dtype=np.float64)
    # pürüzsüzleştirme yok: kayışlar yukarıda; çok kısa sessiz delikleri kapat
    y = pw.synthesize(f0o, np.ascontiguousarray(np.array(out_sp)), np.ascontiguousarray(np.array(out_ap)), FS, frame_period=FP)
    return y, t_cikis

def kusur(y, t0, line, ton, oktav=-1):
    """Satırda notasının ortasında ses olmayan ya da ±50 cent dışına düşen nota sayısı (perde_kontrol.py ölçüsü)."""
    try: import parselmouth
    except ImportError: return 0
    pitch = parselmouth.Sound(y.astype(np.float64), FS).to_pitch(time_step=0.01, pitch_floor=60, pitch_ceiling=700)
    n = 0
    for sy in line["syl"]:
        for m, a, b in sy["n"]:
            lo, hi = a - t0 + 0.3 * (b - a), b - t0 - 0.3 * (b - a)
            vals = sorted(v for v in (pitch.get_value_at_time(lo + i * (hi - lo) / 6) for i in range(7)) if v and not math.isnan(v))
            if not vals or abs(1200 * math.log2(vals[len(vals) // 2] / hz(m + 12 * oktav + ton))) > 50: n += 1
    return n

def main():
    zam, cikti = sys.argv[1], sys.argv[2]
    from piper_tts import PiperVoice
    voice = PiperVoice.load(model_yolu(sys.argv[3] if len(sys.argv) > 3 else None), include_alignments=True)
    Z = json.load(open(zam, encoding="utf-8"))
    toplam = np.zeros(int((Z["sure"] + 3) * FS))
    ton = int(os.environ.get("TON", "0")); yeniden = 0
    for line in Z["satirlar"]:
        # Piper her seferinde biraz farklı konuşur; kimi seferinde kısa bir hece ("pı", "git") ötümsüz çıkıp
        # notası sessiz kalıyor. Satır, perde_kontrol.py ile aynı ölçüyle denetlenir; kusurluysa yeniden
        # söyletilir (en çok 6 kez) ve en az kusurlu olanı alınır.
        en_iyi = None
        for deneme in range(6):
            y, t0 = satir_soyle(voice, line, ton=ton)
            if y is None: break
            k = kusur(y, t0, line, ton)
            if en_iyi is None or k < en_iyi[0]: en_iyi = (k, y, t0)
            if k == 0: break
            yeniden += 1
        if en_iyi is None: continue
        if en_iyi[0]: print("  ! kusurlu nota kaldı:", line["key"], en_iyi[0], file=sys.stderr)
        y, t0 = en_iyi[1], en_iyi[2]
        a = max(0, int(round(t0 * FS)))
        y = y.astype(np.float64)
        b = a + len(y)
        if b > len(toplam): toplam = np.pad(toplam, (0, b - len(toplam)))
        ramp = min(len(y) // 4, int(0.01 * FS))
        y[:ramp] *= np.linspace(0, 1, ramp); y[-ramp:] *= np.linspace(1, 0, ramp)
        toplam[a:b] += y
    toplam = toplam / max(1e-6, np.abs(toplam).max()) * 0.8
    sf.write(cikti, toplam.astype(np.float32), FS)
    print("tamam:", cikti, "%.1f sn" % (len(toplam) / FS), "| yeniden söyletilen satır denemesi:", yeniden)

if __name__ == "__main__":
    main()
