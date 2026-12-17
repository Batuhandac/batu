"""Bir şarkı kesitini "dinler": dört kanala ayrılmış sesten ritim, bas, katman ve söyleyiş ölçüleri çıkarır.

Kullanım: python -I olc.py <songs.json> <sep_dizini> <cikti.jsonl> [id ...]
Girdi: sep/<id>/{drums,bass,other,vocals}.wav (demucs htdemucs), songs.json'da bpm ipucu.
Hepsi kaba ölçüdür; amaç hitlerle bizim taslağı AYNI cetvelle yan yana koymak.

Notası bilinen kendi kaydımızla sınandı (bkz. research_notes/Yapanlar nasıl yapıyor/dinleme_olcumu.md):
  güvenilir   : tempo, hece hızı, ortanca nota süresi, uzun nota payı, adım/atlama karışımı, 1 ölçülük ritim tekrarı (kabaca),
                kanal seviyeleri, davul tipi (trampet 2-4'te mi 3'te mi)
  güvenilmez  : hecenin/notanın vuruş ızgarasındaki yeri, 2 ölçülük tekrar, bağlı söylenen seste "aynı nota" payı,
                kick'ten iki adım sonra gelen trampet (kick kuyruğu yüzünden düşer), yoğun 808'li mikste kick sayısı,
                cümle ölçüleri, ton türü, bas nota değişimi
"""
import sys, json, os, warnings
import numpy as np, librosa, scipy.signal as ss
warnings.filterwarnings("ignore")
SR = 22050; HOP = 256; FT = HOP / SR

def load(p):
    y, _ = librosa.load(p, sr=SR, mono=True); return y

def db(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)

def fold(bpm, lo=70, hi=140):
    if not bpm: return None
    b = float(bpm)
    while b < lo: b *= 2
    while b >= hi: b /= 2
    return b

# ---------- vuruş ızgarası ----------
def beat_grid(drums, mix, hint):
    src = drums if db(drums) > db(mix) - 18 else mix
    oenv = librosa.onset.onset_strength(y=src, sr=SR, hop_length=HOP)
    if hint is None:
        hint = fold(float(np.atleast_1d(librosa.feature.tempo(onset_envelope=oenv, sr=SR, hop_length=HOP))[0]))
    # ipucunun çevresinde ince ayar: tarak puanı
    best = (-1, hint, 0.0)
    t = np.arange(len(oenv)) * FT
    for bpm in np.arange(hint * 0.97, hint * 1.03, 0.05):
        per = 60.0 / bpm
        for ph in np.linspace(0, per, 24, endpoint=False):
            idx = np.round((np.arange(ph, t[-1], per)) / FT).astype(int)
            idx = idx[idx < len(oenv)]
            sc = oenv[idx].mean() if len(idx) else 0
            if sc > best[0]: best = (sc, bpm, ph)
    _, bpm, ph = best
    per = 60.0 / bpm
    beats = np.arange(ph, len(mix) / SR, per)
    return bpm, beats

def steps_of(beats, sub=4):
    out = []
    for a, b in zip(beats[:-1], beats[1:]):
        out += list(a + (b - a) * np.arange(sub) / sub)
    return np.array(out)

# ---------- davul ----------
def drum_onsets(d):
    """Üç bantta ayrı ayrı atak arar: kick (25-130 Hz), trampet/clap (180-2500 Hz), hi-hat (7 kHz üstü)."""
    S = np.abs(librosa.stft(d, n_fft=1024, hop_length=HOP)); f = librosa.fft_frequencies(sr=SR, n_fft=1024)
    L = np.log1p(20 * S)
    flux = np.maximum(0, np.diff(L, axis=1, prepend=L[:, :1]))
    ev = []
    got = {}
    for kind, (a, b) in (("K", (25, 130)), ("S", (180, 2500)), ("H", (7000, 11025))):
        x = flux[(f >= a) & (f < b)].sum(0)
        ref = np.percentile(x, 99) + 1e-9
        pk, _ = ss.find_peaks(x, height=0.3 * ref, prominence=0.2 * ref, distance=int(0.05 / FT))
        got[kind] = [(p * FT, float(min(1.0, x[p] / ref))) for p in pk]
    E = S ** 2
    def share(t, a, b):
        i = int(round(t / FT)); w = slice(i, min(i + 5, E.shape[1]))
        band = E[(f >= a) & (f < b)][:, w].sum(); allb = E[(f >= 25)][:, w].sum() + 1e-12
        return band / allb
    keepS = [(t, a) for t, a in got["S"] if share(t, 25, 150) < 0.5]     # alçak bandı baskın olan vuruş kick'tir
    keepK = [(t, a) for t, a in got["K"] if share(t, 25, 150) > 0.3]
    st = np.array([t for t, _ in keepS])
    for t, a in keepK: ev.append((t, "K", a))
    for t, a in keepS: ev.append((t, "S", a))
    for t, a in got["H"]:
        if len(st) and np.min(np.abs(st - t)) < 0.03: continue      # trampetin tizi hat sayılmasın
        ev.append((t, "H", a))
    return sorted(ev)

def drum_pattern(ev, beats):
    st = steps_of(beats); n = len(st)
    if n < 32 or not ev: return None
    stepd = np.median(np.diff(st))
    P = {k: np.zeros(n) for k in "KSH"}
    for t, k, a in ev:
        i = int(np.argmin(np.abs(st - t)))
        if abs(st[i] - t) < 0.5 * stepd: P[k][i] = max(P[k][i], a)
    best = None
    for r in (0, 4, 8, 12):
        F = {k: np.array([P[k][r + j::16].mean() if len(P[k][r + j::16]) else 0 for j in range(16)]) for k in P}
        sc = F["K"][0] + max(F["S"][4] + F["S"][12], 1.6 * F["S"][8]) + 0.3 * F["K"][8]
        if best is None or sc > best[0]: best = (sc, r, F)
    _, r, F = best
    K, S, H = F["K"], F["S"], F["H"]
    nb = len(beats) - 1
    res = {"faz": r,
           "K16": [round(float(x), 2) for x in K], "S16": [round(float(x), 2) for x in S], "H16": [round(float(x), 2) for x in H],
           "kick_vurus": round(sum(1 for e in ev if e[1] == "K") / nb, 2),
           "trampet_vurus": round(sum(1 for e in ev if e[1] == "S") / nb, 2),
           "hat_vurus": round(sum(1 for e in ev if e[1] == "H") / nb, 2)}
    s24 = (S[4] + S[12]) / 2; s3 = S[8]; smax = S.max() + 1e-9
    res["trampet_2_4"] = round(float(s24 / smax), 2); res["trampet_3"] = round(float(s3 / smax), 2)
    res["dort_dortluk_kick"] = round(float(min(K[[0, 4, 8, 12]]) / (K.max() + 1e-9)), 2)
    res["dembow"] = round(float((S[3] + S[6] + S[11] + S[14] + K[3] + K[6] + K[11] + K[14]) / 4 / max(smax, K.max() + 1e-9)), 2)
    res["kick_senkop"] = round(float(K[[1, 3, 5, 6, 7, 9, 10, 11, 13, 14, 15]].sum() / (K.sum() + 1e-9)), 2)
    hats = np.array([e[0] for e in ev if e[1] == "H"])
    if len(hats) > 4:
        ioi = np.diff(hats) / stepd
        res["hat_hizli_pay"] = round(float(np.mean(ioi < 0.75)), 2)   # 16'lıktan hızlı (trap rulosu)
    else: res["hat_hizli_pay"] = 0.0
    if s3 > 1.5 * s24 and s3 > 0.25: tip = "yarı zaman (trampet 3'te)"
    elif s24 > 0.25 and s24 >= s3 * 0.67: tip = "düz (trampet 2 ve 4'te)"
    else: tip = "belirsiz / davulsuz"
    if res["dort_dortluk_kick"] > 0.45: tip += " + her vuruşta kick"
    res["tip"] = tip
    return res

# ---------- bas ----------
def bass_feats(b, beats):
    S = np.abs(librosa.stft(b, n_fft=4096, hop_length=1024)) ** 2; f = librosa.fft_frequencies(sr=SR, n_fft=4096)
    tot = S.sum() + 1e-12
    out = {"bas_60alti": round(float(S[f < 60].sum() / tot), 2), "bas_60_120": round(float(S[(f >= 60) & (f < 120)].sum() / tot), 2)}
    try:
        f0, vf, _ = librosa.pyin(b, fmin=30, fmax=200, sr=SR, frame_length=4096, hop_length=512)
        m = 12 * np.log2(f0 / 55.0); ok = ~np.isnan(m)
        if ok.sum() > 20:
            dm = np.abs(np.diff(m)) / (512 / SR)          # yarım ses / sn
            both = ok[1:] & ok[:-1]
            out["bas_kayma_pay"] = round(float(np.mean((dm[both] > 6) & (dm[both] < 60))), 3)  # 808 kayması
            out["bas_dolu_pay"] = round(float(ok.mean()), 2)
            # nota değişimi / vuruş
            q = np.round(m[ok]); ch = int(np.sum(np.diff(q) != 0)); out["bas_nota_degisim_vurus"] = round(ch / max(1, len(beats) - 1), 2)
    except Exception: pass
    return out

# ---------- vokal ----------
def vocal_feats(v, beats, faz):
    out = {}
    rms = librosa.feature.rms(y=v, frame_length=1024, hop_length=HOP)[0]
    dbv = 20 * np.log10(rms + 1e-9); thr = np.percentile(dbv, 97) - 26; thr_c = np.percentile(dbv, 97) - 15
    f0, vf, _ = librosa.pyin(v, fmin=75, fmax=800, sr=SR, frame_length=2048, hop_length=HOP)
    n = min(len(dbv), len(f0)); dbv = dbv[:n]; f0 = f0[:n]
    midi = 69 + 12 * np.log2(f0 / 440.0)
    act = (dbv > thr)
    voiced = act & ~np.isnan(midi)
    if voiced.sum() < 200: return {"vokal": "yok"}
    bper = float(np.median(np.diff(beats)))
    # cümleler: etkinlikte 0,3 vuruştan uzun boşluk ayırır
    gap = max(3, int(0.3 * bper / FT)); a = (dbv > thr_c)      # cümle sınırı: yankı kuyruğunu saymamak için daha yüksek eşik
    # kısa boşlukları kapat
    idx = np.flatnonzero(a); segs = []
    if len(idx):
        s = idx[0]; p = idx[0]
        for i in idx[1:]:
            if i - p > gap: segs.append((s, p)); s = i
            p = i
        segs.append((s, p))
    segs = [(s, e) for s, e in segs if (e - s) * FT > 0.25]
    out["cumle_sayisi"] = len(segs)
    out["vokal_kaplama"] = round(float(sum(e - s for s, e in segs) / n), 2)
    out["cumle_vurus"] = round(float(np.median([(e - s) * FT / bper for s, e in segs])), 2) if segs else None
    rests = [(segs[i + 1][0] - segs[i][1]) * FT / bper for i in range(len(segs) - 1)]
    out["sus_vurus"] = round(float(np.median(rests)), 2) if rests else None
    # hece çekirdekleri: şiddet tepe noktaları (de Jong & Wempe mantığı)
    sm = ss.savgol_filter(dbv, 9, 2)
    pk, pr = ss.find_peaks(sm, prominence=2.0, distance=int(0.09 / FT), height=thr)
    pk = np.array([p for p in pk if voiced[max(0, p - 3):p + 4].any()])
    # hece başlangıcı: tepeden geriye en yakın çukur
    ons = []
    for p in pk:
        lo = max(0, p - int(0.25 / FT)); seg = sm[lo:p + 1]
        j = lo + int(np.argmin(seg)); k = j
        # yükselişin %30'una ulaşılan yer
        lvl = sm[j] + 0.3 * (sm[p] - sm[j])
        while k < p and sm[k] < lvl: k += 1
        ons.append(k)
    ons = np.array(sorted(set(ons)))
    sing_s = sum(e - s for s, e in segs) * FT
    out["hece_sn"] = round(len(pk) / max(sing_s, 1e-6), 2)
    out["hece_vurus"] = round(out["hece_sn"] * bper, 2)
    # notalar: yarım ses içinde kalan sesli parçalar
    notes = []; i = 0
    while i < n:
        if not voiced[i]: i += 1; continue
        j = i; ref = [midi[i]]
        while j + 1 < n and voiced[j + 1] and abs(midi[j + 1] - np.median(ref[-12:])) < 0.75:
            j += 1; ref.append(midi[j])
        if (j - i) * FT >= 0.06: notes.append((i, j, float(np.median(ref))))
        i = j + 1
    if len(notes) < 8: return {"vokal": "az"}
    nd = np.array([(e - s) * FT / bper for s, e, _ in notes]); npit = np.array([m for _, _, m in notes])
    out["nota_sayisi"] = len(notes)
    out["nota_hece"] = round(len(notes) / max(1, len(pk)), 2)                     # >1: hece başına birden çok nota (süsleme)
    out["uzun_nota_pay"] = round(float(np.mean(nd >= 1.0)), 2)                   # ≥1 vuruş süren notalar
    out["uzun_nota_sure_pay"] = round(float(nd[nd >= 1.0].sum() / nd.sum()), 2)
    out["en_uzun_nota_vurus"] = round(float(nd.max()), 2)
    out["nota_ortanca_vurus"] = round(float(np.median(nd)), 2)
    out["ses_araligi_ys"] = round(float(np.percentile(npit, 95) - np.percentile(npit, 5)), 1)
    out["ortanca_nota_midi"] = round(float(np.median(npit)), 1)
    iv = np.abs(np.diff(npit))
    out["aralik_ayni"] = round(float(np.mean(iv < 0.5)), 2); out["aralik_adim"] = round(float(np.mean((iv >= 0.5) & (iv < 2.5))), 2)
    out["aralik_atlama"] = round(float(np.mean(iv >= 2.5)), 2); out["aralik_buyuk"] = round(float(np.mean(iv >= 4.5)), 2)
    # nota içi hareket, süsleme (çarpma), giriş kayması
    inn = []; orn = 0; scoop = []
    for s, e, m in notes:
        x = midi[s:e + 1]; x = x[~np.isnan(x)]
        if len(x) < 8: continue
        tr = np.polyval(np.polyfit(np.arange(len(x)), x, 1), np.arange(len(x)))
        inn.append(np.std(x - tr) * 100)
        scoop.append((np.median(x[:3]) - m) * 100)
    out["nota_ici_cent"] = round(float(np.median(inn)), 1) if inn else None
    out["giris_kayma_cent"] = round(float(np.median(scoop)), 1) if scoop else None
    out["alttan_giris_pay"] = round(float(np.mean(np.array(scoop) < -40)), 2) if scoop else None
    # çarpma: iki nota arasında 60–160 ms süren, ≥1 yarım ses uzaktaki kısa nota
    for k in range(1, len(notes) - 1):
        d = (notes[k][1] - notes[k][0]) * FT
        if 0.05 <= d <= 0.16 and notes[k][0] - notes[k - 1][1] <= 3 and notes[k + 1][0] - notes[k][1] <= 3 \
           and abs(notes[k][2] - notes[k - 1][2]) >= 0.8 and abs(notes[k + 1][2] - notes[k - 1][2]) < 1.2: orn += 1
    out["carpma_10sn"] = round(orn / max(sing_s, 1e-6) * 10, 2)
    # bağlı geçiş: araya sessizlik girmeden perde değiştiren nota geçişlerinin payı
    leg = sum(1 for k in range(1, len(notes)) if notes[k][0] - notes[k - 1][1] <= 3 and abs(notes[k][2] - notes[k - 1][2]) >= 0.8)
    out["bagli_gecis_pay"] = round(leg / max(1, len(notes) - 1), 2)
    # cümle biçimi
    fall = []; lastlong = []; startpos = []
    st = steps_of(beats); stepd = np.median(np.diff(st))
    for s, e in segs:
        ns = [x for x in notes if x[0] >= s - 2 and x[1] <= e + 2]
        if len(ns) >= 3:
            fall.append(ns[-1][2] - ns[0][2])
            d = [(y[1] - y[0]) for y in ns]; lastlong.append(d[-1] / (np.median(d) + 1e-9))
        i = int(np.argmin(np.abs(st - s * FT))); startpos.append((i - faz) % 16)
    out["cumle_inis_ys"] = round(float(np.median(fall)), 1) if fall else None
    out["cumle_inen_pay"] = round(float(np.mean(np.array(fall) < -0.5)), 2) if fall else None
    out["son_nota_kat"] = round(float(np.median(lastlong)), 2) if lastlong else None
    sp = np.array(startpos)
    if len(sp):
        out["cumle_basi_1de"] = round(float(np.mean(np.isin(sp, [0, 1, 15]))), 2)        # ölçü başında
        out["cumle_basi_auftakt"] = round(float(np.mean(np.isin(sp, [10, 11, 12, 13, 14]))), 2)  # ölçü başından önce
        out["cumle_basi_sonra"] = round(float(np.mean(np.isin(sp, [2, 3, 4, 5, 6]))), 2)       # 1'den sonra
    # hece başlangıçlarının ızgaradaki yeri
    if len(ons) > 10:
        pos = []; dev = []
        for o in ons:
            t = o * FT; i = int(np.argmin(np.abs(st - t)))
            if abs(st[i] - t) < stepd: pos.append((i - faz) % 4); dev.append((t - st[i]) * 1000)
        pos = np.array(pos)
        out["hece_vurusta"] = round(float(np.mean(pos == 0)), 2); out["hece_arada8"] = round(float(np.mean(pos == 2)), 2)
        out["hece_16lik"] = round(float(np.mean((pos == 1) | (pos == 3))), 2)
        out["hece_sapma_ms"] = round(float(np.median(dev)), 0)
        # ritim tekrarı: art arda ölçülerin hece kalıbı benzerliği
        nb = (len(st) - faz) // 16
        if nb >= 4:
            G = np.zeros((nb, 16))
            for o in ons:
                i = int(np.argmin(np.abs(st - o * FT))) - faz
                if 0 <= i < nb * 16: G[i // 16, i % 16] = 1
            def sim(a, b):
                return float((a * b).sum() / (np.sqrt(a.sum() * b.sum()) + 1e-9))
            s1 = [sim(G[i], G[i + 1]) for i in range(nb - 1) if G[i].sum() > 2 and G[i + 1].sum() > 2]
            s2 = [sim(G[i], G[i + 2]) for i in range(nb - 2) if G[i].sum() > 2 and G[i + 2].sum() > 2]
            out["ritim_tekrar_1olcu"] = round(float(np.mean(s1)), 2) if s1 else None
            out["ritim_tekrar_2olcu"] = round(float(np.mean(s2)), 2) if s2 else None
    # nota başlangıçlarının ızgaradaki yeri (sesli harfin başladığı an; vuruş algısına daha yakın)
    nst = np.array([x[0] * FT for x in notes]); pos = []; dev = []
    for t in nst:
        i = int(np.argmin(np.abs(st - t)))
        if abs(st[i] - t) < stepd: pos.append((i - faz) % 4); dev.append((t - st[i]) * 1000)
    pos = np.array(pos)
    if len(pos) > 10:
        out["nota_vurusta"] = round(float(np.mean(pos == 0)), 2); out["nota_arada8"] = round(float(np.mean(pos == 2)), 2)
        out["nota_16lik"] = round(float(np.mean((pos == 1) | (pos == 3))), 2); out["nota_sapma_ms"] = round(float(np.median(dev)), 0)
        nb = (len(st) - faz) // 16
        if nb >= 4:
            G = np.zeros((nb, 16))
            for t in nst:
                i = int(np.argmin(np.abs(st - t))) - faz
                if 0 <= i < nb * 16: G[i // 16, i % 16] = 1
            sim = lambda a, b: float((a * b).sum() / (np.sqrt(a.sum() * b.sum()) + 1e-9))
            for lag, nm in ((1, "nota_ritim_tekrar_1olcu"), (2, "nota_ritim_tekrar_2olcu")):
                v = [sim(G[i], G[i + lag]) for i in range(nb - lag) if G[i].sum() > 2 and G[i + lag].sum() > 2]
                out[nm] = round(float(np.mean(v)), 2) if v else None
            out["nota_olcu_dolu"] = round(float(np.mean(G.sum(1) > 0)), 2)
            out["nota_olcu_basi"] = round(float(G[:, 0].mean()), 2)        # ölçünün 1. vuruşunda nota başlıyor mu
    # perde sınıfı dağılımı (ton merkezi sonradan eklenir)
    pc = np.zeros(12)
    for s, e, m in notes: pc[int(round(m)) % 12] += (e - s)
    out["perde_sinifi"] = [round(float(x), 3) for x in pc / pc.sum()]
    return out

KS_MAJ = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
KS_MIN = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])
def key_of(y):
    c = librosa.feature.chroma_cqt(y=librosa.effects.harmonic(y), sr=SR).mean(1)
    sc = [(np.corrcoef(np.roll(KS_MAJ, i), c)[0, 1], i, "major") for i in range(12)] + [(np.corrcoef(np.roll(KS_MIN, i), c)[0, 1], i, "minor") for i in range(12)]
    sc.sort(reverse=True); return sc[0][1], sc[0][2], [round(float(x), 3) for x in c / c.sum()]

def layer_feats(d, b, o, v):
    mix = d + b + o + v; m = db(mix)
    out = {"davul_db": round(db(d) - m, 1), "bas_db": round(db(b) - m, 1), "calgi_db": round(db(o) - m, 1), "vokal_db": round(db(v) - m, 1)}
    H, P = librosa.effects.hpss(o)
    out["calgi_vurmali_pay"] = round(float(np.sum(P ** 2) / (np.sum(H ** 2) + np.sum(P ** 2) + 1e-12)), 2)
    on = librosa.onset.onset_detect(y=o, sr=SR, hop_length=HOP)
    out["calgi_atak_sn"] = round(len(on) / (len(o) / SR), 2)
    S = np.abs(librosa.stft(o, n_fft=2048, hop_length=512)) ** 2; f = librosa.fft_frequencies(sr=SR, n_fft=2048)
    out["calgi_agirlik_hz"] = int((S.sum(1) * f).sum() / (S.sum() + 1e-12))
    return out

def main():
    songs = {s["id"]: s for s in json.load(open(sys.argv[1], encoding="utf-8"))}
    sep = sys.argv[2]; outp = sys.argv[3]; ids = sys.argv[4:] or sorted(os.listdir(sep))
    done = set()
    if os.path.exists(outp):
        for l in open(outp, encoding="utf-8"):
            try: done.add(json.loads(l)["id"])
            except Exception: pass
    with open(outp, "a", encoding="utf-8") as fo:
        for i in ids:
            if i in done or not os.path.exists(f"{sep}/{i}/vocals.wav") or __import__("time").time() - os.path.getmtime(f"{sep}/{i}/vocals.wav") < 8: continue
            try:
                d, b, o, v = (load(f"{sep}/{i}/{k}.wav") for k in ("drums", "bass", "other", "vocals"))
                n = min(map(len, (d, b, o, v))); d, b, o, v = d[:n], b[:n], o[:n], v[:n]
                mix = d + b + o + v
                s = songs.get(i, {})
                bpm, beats = beat_grid(d, mix, fold(s.get("bpm")))
                r = {"id": i, "artist": s.get("artist"), "title": s.get("title"), "set": s.get("set"), "bpm_ipucu": s.get("bpm"), "bpm": round(bpm, 1)}
                ev = drum_onsets(d) if db(d) > db(mix) - 30 else []
                dp = drum_pattern(ev, beats)
                r["davul"] = dp
                faz = dp["faz"] if dp else 0
                r.update(layer_feats(d, b, o, v)); r.update(bass_feats(b, beats))
                tonic, mode, chroma = key_of(o + b)
                r["ton"] = tonic; r["mod"] = mode; r["kroma"] = chroma
                r["vok"] = vocal_feats(v, beats, faz)
                fo.write(json.dumps(r, ensure_ascii=False, default=lambda x: x.item() if hasattr(x, "item") else str(x)) + "\n"); fo.flush()
                print("ok", i, r.get("title"), r["bpm"], dp["tip"] if dp else "-", flush=True)
            except Exception as ex:
                print("HATA", i, repr(ex), flush=True)

if __name__ == "__main__":
    main()
