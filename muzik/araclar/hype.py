"""Hype düzeni: BLOK3 / Çakal / Poizi çizgisinde, bölüm bölüm hissi değişen prodüksiyon (uretim.py'nin gitar merkezli düzeninin yerine).

Kullanım: python3 hype.py <sarki_klasoru> <gecici_klasor> <ornek_klasoru> [ton]
  SARKI=<tanim.json> ile şarkının sözü, ezgisi, akorları ve bölümleri okunur (sarki01.py).
  VOKAL=<gecici klasördeki rehber wav>: rehber sesle önizleme. Verilmezse yalnız altyapı yazılır.
  KANAL=1: davul / bas / eşlik kanallarını <gecici>/hype_kanal/ altına yazar (referans parmak iziyle karşılaştırmak için).
Çıktı: <sarki>/onizleme/hype_<ön ek>_rehber_vokal.mp3 ve hype_<ön ek>_altyapi.mp3; <gecici>/hype_altyapi_ton±N.wav (vokal_isle.py --altyapi).

Neden (18 Aralık): kullanıcı gitar düzenini "fena değil ama istediğimiz hype bu değil; hitlerde bazı bölümler hızlı, bazıları yavaş;
bizde tek gitar var, prodüksiyonlu bir iş lazım; hedef BLOK3, Çakal, Poizi" diye geri çevirdi. Referansların ölçümü
(19 şarkının kanallara ayrılmış önizlemesi, research_notes/Yapanlar nasıl yapıyor/hype_olcumu.md):
  - hi-hat vuruş başına ortanca 2,1 (çeyrekler 1,6-2,2); sekizlik payı 0,54, on altılık 0,18; Çakal'da triole ve rulo
  - 808 kayması 10 saniyede ortanca 0,5; eşlik parlaklığı ~1400 Hz, saniyede ~3,5 atak
  - çalgı (AST etiketi): BLOK3 ve Poizi'de gitar ana renk ama yanında yaylı, pizzicato, kanun/saz benzeri telli, akordeon;
    Çakal'da org/synth tuşlu, nefesli. Yani gitar zorunlu değil, tek başına da değil.
Düzen (tempo 94 sabit; "hız" hissi davul kalıbıyla değişir):
  - Açılış: masada titreyen telefon, kanca; eşlik süzgeçten (telefon hoparlöründen çalıyor gibi).
  - Kıta 1: YARIM ZAMAN (yavaş): kick 1'de, trampet 3'te, sekizlik hi-hat. "yazıp yazıp" altında klavye sesi.
  - Nakarat öncesi: trampet yoğunlaşır, riser; "Adın ekranda" telefondan; son sözden sonra sessizlik, ekrana dokunma, nakarat düşer.
  - Nakarat: DÜZ (BLOK3 kalıbı: kick 0 ve 10. adım, trampet + el çırpma 2 ve 4), hi-hat sekizlik + on altılık, iki ölçüde bir rulo;
    808 kick'le, bölüm sonunda oktav kayması. Pad, pizzicato, naylon gitar. Her nakarat büyür: 2'de yaylı, 3'te koro, saz
    ezgiyi oktavla çalar, vokale üçlü armoni.
  - Nakarat sonrası: saz "Ah"ı oktav üstten ikiler (arabesk), son ölçüde klarnetle Hicaz cevabı.
  - Kıta 2: DRILL (hızlı): triole hi-hat, trampet 3'te, kaymalı 808, zil ostinatosu; soru satırında davul susar.
  - Köprü: davulsuz; piyano, pad, yaylı; son sözden önce eşlik teyp gibi yavaşlayıp durur.
  - Kapanış: süzgeç kapanır; son satır çıplak; ekrana dokunma ve çalan telefon (karşı taraf açmıyor). Şarkı "arıycam" ile
    başlayıp arayarak biter.
Bütün davul, 808, telli, pad, zil, efekt ve telefon sesleri sesler.py'de sentezlenir; naylon gitar ve piyano FreePats (CC0),
klarnet FreePats, pizzicato / yaylı / koro FluidR3 GM (MIT). Ezgiler şarkının kendi ezgisinden türetilir.
19 Aralık: kaydedilmiş sesler isteğe bağlı (örnekler depoda yok; ornekleri_indir.sh indirir ve değişkenleri yazar):
  DAVUL_ORNEK (SampleRadar trap tek vuruşları), ORNEK_808 + SURUS_808 (808 tınısı), PAD_SF2 (FreePats Synth Pad Bowed),
  RHODES (jRhodes3d; açılış, kıtalar, köprü), INTRO_LP / INTRO_HP (açılış süzgeci). Verilmezse eski sentez düzeni çalar.
"""
import sys, os, glob, json, subprocess
import numpy as np, mido, soundfile as sf, pyloudnorm as pyln, pyworld as pw
from scipy.signal import butter, sosfilt, sosfiltfilt, resample_poly
from pedalboard import (Pedalboard, Compressor, HighpassFilter, LowpassFilter, PeakFilter, HighShelfFilter,
                        LowShelfFilter, Limiter, Delay, Chorus, Convolution, Distortion)
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sarki01 as S
import gitar as G
import oda, studyo
import sesler as SS

SONG_DIR, TMP, SMP = sys.argv[1:4]
TON = int(sys.argv[4]) if len(sys.argv) > 4 else 0
if TON:
    _p = S.p; S.p = lambda n: _p(n) + TON
FS, SPB = 44100, S.SPB
rng = np.random.default_rng(7)
NB = S.NBARS
N = int((NB * 4 * SPB + 6) * FS)
END = int((NB * 4 * SPB + 5) * FS)
# 22 Aralık: SON_T=<sn> → kapanıştaki telefon, son sözün gerçekten bittiği ana göre (kayıtta son satır yazılı ezgiden geç söylenmiş);
# çalar ton sığsın diye gerekirse şarkı uzar.
_SON_T = float(os.environ.get("SON_T", "0") or 0)
if _SON_T: N = max(N, int((_SON_T + 8.0) * FS)); END = max(END, int((_SON_T + 7.0) * FS))
def smp(b): return int(round(b * SPB * FS))
def sf2(pat): return glob.glob(os.path.join(SMP, "**", pat), recursive=True)[0]
P_NYLON, P_PIANO, P_CLAR = sf2("SpanishClassicalGuitar*.sf2"), sf2("UprightPianoKW*.sf2"), sf2("Clarinet*.sf2")
P_GM = "/usr/share/sounds/sf2/FluidR3_GM.sf2"
P_PERC = sf2("WorldPercussion*.sf2")            # gerçek kaydedilmiş el çırpma (FreePats, CC0); nota 59
# 23 Aralık: ZAMANLAMA=<json> → sözün zamanlaması bu dosyadan (SARKI ile verilen düzen depodakinden farklıysa, ör. başa giriş ve ara
# eklenmişse, satırların gerçek zamanı da o düzene göre olmalı; yoksa saz ve klavye sesi sözden kayık çalar).
Z = json.load(open(os.environ.get("ZAMANLAMA") or os.path.join(SONG_DIR, "zamanlama_orijinal.json"), encoding="utf-8"))

SEC = {}
for name, label, s, n, chords, lines, dmode, lb in S.SONG:
    SEC[name] = (s * 4, n, chords, lines, lb)
def chords_of(name):
    b0, n, chords, _, _ = SEC[name]
    return [(b0 + 4 * i, ch) for i, ch in enumerate(chords)]
def line_beat(sec, idx): return SEC[sec][0] + SEC[sec][4] * idx
def akor_at(beat):
    for name in SEC:
        for b, ch in chords_of(name):
            if b <= beat < b + 4: return ch
    return None
def satir(sec, key):
    """Bölümdeki satırın notaları: [(vuruş, süre_vuruş, midi)] (midi tondan kaydırılmış)."""
    t0, t1 = SEC[sec][0] * SPB, (SEC[sec][0] + 4 * SEC[sec][1]) * SPB
    for s in Z["satirlar"]:
        ns = [n for y in s["syl"] for n in y["n"]]
        if s["key"] == key and t0 - 0.1 <= ns[0][1] < t1:
            return [(a / SPB, (b - a) / SPB, m + TON) for m, a, b in ns]
    return []
def hece_zaman(sec, key, hece_sira):
    """Satırdaki hecelerin (başlangıç_sn, bitiş_sn) listesi, verilen sıra numaraları için."""
    t0, t1 = SEC[sec][0] * SPB, (SEC[sec][0] + 4 * SEC[sec][1]) * SPB
    for s in Z["satirlar"]:
        if s["key"] == key and t0 - 0.1 <= s["syl"][0]["n"][0][1] < t1:
            return [(s["syl"][i]["n"][0][1], s["syl"][i]["n"][-1][2]) for i in hece_sira]
    return []

# ---------- Kanallar ----------
ST = {}
def ekle(stem, sig, i, g=1.0):
    if stem not in ST: ST[stem] = np.zeros(N)
    if i < 0 or i >= N: return
    j = min(N, i + len(sig)); ST[stem][i:j] += sig[:j - i] * g
def put(stem, sig, beat, g=1.0): ekle(stem, sig, smp(beat), g)
def put_sn(stem, sig, sn, g=1.0): ekle(stem, sig, int(sn * FS), g)
EV = {k: [] for k in ("nylon", "pizz", "yayli", "piyano", "klarnet", "koro", "elcirp", "elcirp2", "rhodes")}
RHODES = os.environ.get("RHODES")      # 19 Aralık: jRhodes3d-mono klasörü (Jeff Learman; müzikte kullanımı CC0, örneklerin kendisi CC BY 4.0; depoda yok)
# 21 Aralık (5): IMZA=1 → girişte imza ezgisi ve zengin eşlik (imza.py; VSCO=<VSCO-2 klasörü>). Verilmezse eski düzen birebir aynı.
IMZA = os.environ.get("IMZA") == "1"
if IMZA: import imza as IM
# 22 Aralık: "kemanı gerçek biri çalsın, elektronik ortamda ne kadar gerçeğe yakınsa". IOWA=<iowa_bol.py çıkışı> → kemanlar
# keman.py ile çalınır (Iowa MIS kayıtları; vibrato, bağlı geçiş, yay değiştirme, tel seçimi; kanca dört üst üste çalış).
IOWA = os.environ.get("IOWA")
if IOWA: import keman as KM
KM_I = KM.Keman(IOWA, FS) if IOWA else None
# 21 Aralık (7): KANCA=A|B (IMZA ile) → girişte imza gitarı yerine kemanla kanca ezgisi (imza.KANCA); tanim.json girişi 4 ölçü
# verilir (A: Mi♭ Re7 Mi♭ Re7, B: Sol Fa Mi♭ Re7). Arada da kanca çalar. Verilmezse IMZA düzeni aynı kalır.
KANCA = os.environ.get("KANCA", "") if IMZA else ""
# 21 Aralık (7c): "Game of Thrones / dizi girişi gibi, TR ilk 50 hit değil": KANCA_STIL=pop (varsayılan) kancayı naylon gitar
# riff'i olarak çalar, girişte davul ve 808 vardır, yaylı yoktur. KANCA_STIL=orkestra eski katmanlı yaylı kancası.
KANCA_STIL = os.environ.get("KANCA_STIL", "flut") if KANCA else ""
# 21 Aralık (7e): "tüm çalgılar aynı anda başlayınca ayırt etmesi zorlaşıyor; girişte 'a evet o şarkı' denmeli". KADEME=1 (flut'ta
# varsayılan): giriş kademeli kurulur. 1.-2. ölçü yalnız flüt kancası ve alçak pad; 3. ölçüde yaylılar, Rhodes, hi-hat ve el
# çırpma; 4. ölçüde yarım zaman davul ve 808. KADEME=0 eski flüt girişi (hepsi birlikte).
KADEME = KANCA_STIL in ("flut", "katman") and os.environ.get("KADEME", "1") == "1"
# 22 Aralık: "3'ünü de beğenmedim; kemanlar önce bi kısmı girsin yaylıların, sonra diğer kısmı eklensin; (pluck) arcade oyun gibi".
# KANCA_STIL=katman: kancayı keman grubu çalar (iki çalış, sağ/sol); 2. ölçüde ikinci kemanlar akorla eklenir, 3. ölçüde viyola
# ve çello, 4. ölçüde kontrbas, davul ve 808. Piyano, arp, gitar, pad yok (pad 3. ölçüden). Şarkının içi flüt düzeniyle aynı
# (yaylılar 1. nakaratta da duyulur); arada ve nakarat sonralarında kancayı yine kemanlar çalar.
# 21 Aralık (7d): "yan flüt gibi bi şey; gitar hâlâ irite ediyo; yaylıları da şarkının içinde gerektiği kadar duyalım".
# KANCA_STIL=flut (varsayılan): kancayı iki flüt çalar (vibratolu + düz, VSCO-2), girişte gitar yok, altta yaylı akorları,
# pop girişinin davulu ve 808'i; nakarat sonralarında çelik gitar imzası yerine flüt kancası; yaylılar 1. nakaratta da duyulur.
def note(tr, b, d, m, v, jit=0.01):
    b = b + rng.normal(0, jit) if jit else b
    EV[tr].append((max(b, 0), d, int(m), int(np.clip(v + rng.integers(-6, 7), 1, 127))))

# ---------- Davul ----------
KICK, SNR, CLP, RIM = SS.kick(FS, rng), SS.snare(FS, rng), SS.clap(FS, rng), SS.rim(FS)
HATS = [SS.hat(FS, rng) for _ in range(6)]; OHAT = SS.hat(FS, rng, acik=True)
# 19 Aralık: kullanıcı "müziği aşırı kaliteli enstrüman, beat ve pad'le" istedi. DAVUL_ORNEK=<SampleRadar trap 'Drum_Hits' klasörü>
# verilirse davul kaydedilmiş tek vuruşlardan kurulur (telifsiz, yeniden dağıtılamaz: depoda yok, LISANSLAR.md). Örnekler hitlerin
# davul kanalında ölçülen sönüm hedeflerine kısılır (kick altı 23 ms'de 10 dB / 82 ms'de 20 dB; trampet 1-5 kHz 7 / 34 ms;
# hi-hat 44 ms'de 10 dB). Hazır döngü (loop) kullanılmaz: yalnız tek vuruş, kalıplar bizim.
DAVUL_ORNEK = os.environ.get("DAVUL_ORNEK")
HAT_ORNEK = []
def _ornek(ad, kuyruk_ms=None, bekle_ms=10, sure=None, perde=1.0):
    y, fs_ = sf.read(os.path.join(DAVUL_ORNEK, ad), always_2d=True); y = y.mean(axis=1)
    if fs_ != FS: y = resample_poly(y, FS, fs_)
    if perde != 1.0: y = resample_poly(y, 1000, int(round(1000 * perde)))
    k = np.flatnonzero(np.abs(y) > np.max(np.abs(y)) * 10 ** (-50 / 20)); y = y[k[0]:] if len(k) else y
    t = np.arange(len(y)) / FS; tp = np.argmax(np.abs(y)) / FS + bekle_ms / 1000
    if kuyruk_ms: y = y * np.where(t > tp, np.exp(-(t - tp) / (kuyruk_ms / 1000)), 1.0)
    if sure: y = y[:int(sure * FS)]
    r = min(int(0.008 * FS), len(y)); y[-r:] *= np.linspace(1, 0, r)
    return y / (np.max(np.abs(y)) + 1e-12)
if DAVUL_ORNEK:
    KICK = _ornek(os.environ.get("KICK_ORNEK", "Kick_07.wav"), kuyruk_ms=float(os.environ.get("KICK_KUYRUK", "60")), bekle_ms=12, sure=0.3)
    _a, _b = _ornek("Snare_Clap_Layer_02.wav", kuyruk_ms=70, sure=0.3), _ornek("Snare_02.wav", kuyruk_ms=60, sure=0.25)
    SNR = np.pad(_a, (0, max(0, len(_b) - len(_a)))); SNR[:len(_b)] += 0.55 * _b; SNR = SNR / np.max(np.abs(SNR))
    CLP = _ornek("Clap_02.wav", kuyruk_ms=45, sure=0.3)
    RIM = _ornek("Rimshot_01.wav", kuyruk_ms=20, sure=0.12)
    HAT_ORNEK = [_ornek(a, kuyruk_ms=90, bekle_ms=5, sure=0.2) for a in ("ClosedHat_04.wav", "ClosedHat_03.wav")]
    HATS = [_ornek(a, kuyruk_ms=90, bekle_ms=5, sure=0.2, perde=p) for a, p in
            (("ClosedHat_04.wav", 1.0), ("ClosedHat_03.wav", 1.0), ("ClosedHat_04.wav", 1.025), ("ClosedHat_03.wav", 0.98),
             ("ClosedHat_04.wav", 0.985), ("ClosedHat_03.wav", 1.015))]
    OHAT = _ornek("OpenHat_01.wav", kuyruk_ms=110, bekle_ms=20, sure=0.45)
def hat_sesi(ton):
    if not DAVUL_ORNEK: return SS.hat(FS, rng, ton=ton)
    return _ornek(("ClosedHat_04.wav", "ClosedHat_03.wav")[_hk[0] % 2], kuyruk_ms=90, bekle_ms=5, sure=0.2, perde=ton)
_hk = [0]
def hh(b, v, ton=1.0):
    sig = HATS[_hk[0] % 6] if ton == 1.0 else hat_sesi(ton); _hk[0] += 1
    put("hat", sig, b + rng.normal(0, 0.005), v * rng.uniform(0.9, 1.05))
def kk(b, v=0.9): put("kick", KICK, b, v)
def tr(b, v=0.85, el=True):
    put("snare", SNR, b, v)
    if el:
        put("clap", CLP, b + 0.008, v * 0.6)                    # el çırpma ayrı kanalda, iki yana açık (Haas)
        # 18 Aralık (4): gerçek el çırpma katmanı, iki kişi iki yanda (ses etiketleyici davulumuzu hitlerinkinden çok daha
        # "davul makinesi" buluyordu: 0,28–0,40; hitlerde 0,06). Zamanı ve gücü her vuruşta biraz oynar.
        if os.environ.get("ELCIRP", "1") == "1":
            for _e, _o in (("elcirp", -0.006), ("elcirp2", 0.010)):
                EV[_e].append((max(b + (_o + rng.normal(0, 0.004)) / SPB, 0), 0.4, 59, int(np.clip(127 * v * rng.uniform(0.82, 1.0), 1, 127))))
# 21 Aralık (6), IMZA: "davullar yapay ve sıradan" geri bildirimi. El hissi: kick ve trampet zamanı birkaç ms, gücü biraz oynar;
# trampet her vuruşta aynı örneğin üç perde çeşidinden biri (makineli tüfek etkisi kalkar); hi-hat'te vuruş başı güçlü, arası
# hafif, on altılık arkaları ~%55 salınır. Rulolar dört ölçüde bire iner (davul() içinde), yerine hayalet trampet.
if IMZA:
    rng_d = np.random.default_rng(73)
    _SNR_RR = [SNR]
    if DAVUL_ORNEK:
        for _p in (0.988, 1.013):
            _a, _b = _ornek("Snare_Clap_Layer_02.wav", kuyruk_ms=70, sure=0.3, perde=_p), _ornek("Snare_02.wav", kuyruk_ms=60, sure=0.25, perde=_p)
            _x = np.pad(_a, (0, max(0, len(_b) - len(_a)))); _x[:len(_b)] += 0.55 * _b; _SNR_RR.append(_x / np.max(np.abs(_x)))
    _sr = [0]
    def _sal(b): return b + 0.028 if abs(b % 0.5 - 0.25) < 0.01 else b
    def kk(b, v=0.9): put("kick", KICK, b + rng_d.normal(0, 0.006), v * rng_d.uniform(0.93, 1.0))
    def tr(b, v=0.85, el=True):
        _sr[0] += 1; b_ = b + rng_d.normal(0, 0.006); v_ = v * rng_d.uniform(0.9, 1.0)
        put("snare", _SNR_RR[_sr[0] % len(_SNR_RR)], b_, v_)
        if el:
            put("clap", CLP, b_ + 0.008, v_ * 0.6)
            for _e, _o in (("elcirp", -0.006), ("elcirp2", 0.010)):
                EV[_e].append((max(b_ + (_o + rng_d.normal(0, 0.004)) / SPB, 0), 0.4, 59, int(np.clip(127 * v_ * rng_d.uniform(0.82, 1.0), 1, 127))))
    def hh(b, v, ton=1.0):
        sig = HATS[_hk[0] % 6] if ton == 1.0 else hat_sesi(ton); _hk[0] += 1
        vurgu = 1.0 if abs(b % 1.0) < 0.01 else 0.88 if abs(b % 0.5) < 0.01 else 0.78
        put("hat", sig, _sal(b) + rng_d.normal(0, 0.006), v * vurgu * rng_d.uniform(0.86, 1.04))
# 22 Aralık: "davul çok yapay duruyo". Etiketleyici davul kanalımıza 0,25–0,34 "davul makinesi" diyordu (20 Türk hiti: ortanca
# 0,06, en yüksek 0,21); davul tek başına çalınınca 0,67. DAVUL_CANLI=<MuldjordKit klasörü> (FreePats, CC-BY 4.0): kick, trampet
# ve hi-hat gerçek setten, vuruş gücüne göre katman ve dönüşümlü kayıt (canli_davul.py); trap kick'in yalnız 90 Hz altı alt
# katman olarak kalır. Tek başına denemede "davul makinesi" 0,67 -> 0,02. CANLI_PARCA ile parça seçilir (varsayılan üçü).
DAVUL_CANLI = os.environ.get("DAVUL_CANLI")
if DAVUL_CANLI:
    import canli_davul as CD
    KS = CD.Set(DAVUL_CANLI, FS, seed=77)
    _CP = set(os.environ.get("CANLI_PARCA", "kick,snare,hat").split(","))
    _ts = np.arange(int(0.38 * FS)) / FS                 # alt katman: 85 Hz'den 46 Hz'e inen sinüs (trap kick'in altı zayıftı: payı -6,6 dB, hitlerde -3,9)
    _SUB = np.sin(2 * np.pi * np.cumsum(46 + 39 * np.exp(-_ts / 0.035)) / FS) * np.exp(-_ts / 0.12) * np.minimum(1, _ts / 0.002)
    _SUB = _SUB / (np.abs(_SUB).max() + 1e-9)
    _SNRS = [id(x) for x in [SNR] + list(globals().get("_SNR_RR", []))]
    _put0 = put
    def put(stem, sig, beat, g=1.0):
        if stem == "kick" and "kick" in _CP and sig is KICK:
            _put0("kick", KS.vurus("KdrumL", float(np.clip(0.45 + 0.5 * g, 0, 1)), sure=0.6).mean(0), beat, 1.0)
            return _put0("kick", _SUB, beat, 0.5 * g)   # hitlerde davulun 60 Hz altı payı -3,9 dB (ortanca); trap altıyla -6,9, sinüs 1,0'la -1,8
        if stem == "snare" and "snare" in _CP and id(sig) in _SNRS:
            return _put0("snare", KS.vurus("Snare1", float(np.clip(0.1 + 0.85 * g, 0, 1)), sure=0.9).mean(0), beat, (g / 0.85) ** 0.3)
        if stem == "hat" and "hat" in _CP:
            if sig is OHAT: return _put0("hat", KS.vurus("HihatOpen", float(np.clip(0.2 + 0.7 * g, 0, 1)), sure=0.9).mean(0), beat, 1.0)
            return _put0("hat", KS.vurus("HihatClosed", float(np.clip(0.1 + 0.8 * g, 0, 1)), sure=0.5).mean(0), beat, (g / 0.7) ** 0.3)
        return _put0(stem, sig, beat, g)
def rulo(b, uz, hiz, v0=0.3, v1=0.75, yuksel=0.0):
    k = int(round(uz * hiz))
    for i in range(k): hh(b + i / hiz, v0 + (v1 - v0) * i / max(1, k - 1), 1.0 + yuksel * i / max(1, k - 1))

def davul(name, mod, bars=None):
    b0, n = SEC[name][0], SEC[name][1]
    for i in range(n):
        if bars is not None and i not in bars: continue
        b = b0 + 4 * i
        if mod == "yarim":            # yarım zaman: kick 1'de ve 3-ve'de, trampet 3'te
            kk(b); kk(b + 2.75, 0.8)
            if i % 2 == 1: kk(b + 1.75, 0.55)
            tr(b + 2)
            for k in range(8):
                if i % 4 == 3 and k == 7: put("hat", OHAT, b + 3.5, 0.4); continue
                hh(b + 0.5 * k, 0.7 if k % 2 == 0 else 0.6)
        elif mod == "duz":            # BLOK3: kick 0 ve 10. adım, trampet 4 ve 12
            kk(b); kk(b + 2.5, 0.85)
            if i % 4 == 3: kk(b + 3.75, 0.6)
            tr(b + 1); tr(b + 3)
            for k in range(8):
                x = 0.5 * k
                if i % 2 == 1 and x >= 3: break
                if i % 4 == 2 and k == 7: continue                       # yerine açık hi-hat
                hh(b + x, 0.72 if k % 2 == 0 else 0.62)
            if i % 2 == 0: hh(b + 2.75, 0.55)                         # tek on altılık (referans: sekizlik payı 0,54, on altılık 0,18)
            if IMZA and i % 4 == 1: put("snare", SNR, b + 1.75, 0.12); put("snare", SNR, b + 3.75, 0.16)   # hayalet trampet
            if i % 2 == 1 and (not IMZA or i % 4 == 3):
                if i % 4 == 1: rulo(b + 3, 1, 6, 0.52, 0.7)                # triole
                else: rulo(b + 3, 1, 8, 0.5, 0.75, yuksel=0.25)            # otuz ikilik, perdesi yükselen
            if i % 4 == 2: put("hat", OHAT, b + 3.5, 0.35)
        elif mod == "sek":            # kıta 2: BLOK3'ün sık kick'li kalıbı (ölçülen adımlar: kick 0, 3, 10 ve arada 13; trampet 4 ve 12)
            kk(b); kk(b + 0.75, 0.62); kk(b + 2.5, 0.85)
            if i % 2 == 1: kk(b + 3.25, 0.6)
            tr(b + 1); tr(b + 3)
            if i % 4 == 1: put("snare", RIM, b + 1.75, 0.35)
            for k in range(8):
                if i % 4 == 3 and k >= 6: break
                hh(b + 0.5 * k, 0.72 if k % 2 == 0 else 0.62)
            hh(b + 0.75, 0.5)
            if i % 2 == 1: hh(b + 2.75, 0.5)
            if i % 4 == 3: rulo(b + 3, 1, 8, 0.45, 0.75, yuksel=0.25)
            if i % 4 == 1: put("hat", OHAT, b + 3.5, 0.35)
        elif mod == "drill":          # (kullanılmıyor) trampet 3'te, triole hi-hat
            kk(b)
            if i % 2 == 0: kk(b + 1.5, 0.7)
            else: kk(b + 2.75, 0.75)
            tr(b + 2); put("snare", RIM, b + 3.75, 0.3)
            for bt in range(4):
                if bt % 2 == 0: hh(b + bt, 0.7); hh(b + bt + 0.5, 0.42)
                elif i % 4 == 3 and bt == 3: rulo(b + 3, 1, 6, 0.3, 0.75, 0.2)
                else:
                    for k in range(3): hh(b + bt + k / 3, 0.6 if k == 0 else 0.36)
def trampet_rulo(b, uz, v0=0.2, v1=0.8):
    """Nakarat öncesi yükselme: dörtlükten otuz ikiliğe sıklaşan trampet."""
    x = 0.0
    while x < uz - 1e-6:
        oran = x / uz; adim = 1.0 if oran < 0.25 else 0.5 if oran < 0.55 else 0.25 if oran < 0.8 else 0.125
        put("snare", SNR, b + x, v0 + (v1 - v0) * oran); x += adim

# ---------- 808 ----------
B8 = []                     # (vuruş, süre, midi, kayma)
def kok(ch):
    r = S.p(S.ROOT[ch]) - 12
    while r < 31: r += 12            # 49-92 Hz: nakaratta köklerin hepsi 60 Hz altındaydı (bas kanalında 60-120 Hz payı 0,02; hitlerde 0,42)
    while r > 42: r -= 12
    return r
def bas(name, mod, bars=None, kaymali=()):
    cs = chords_of(name)
    for i, (b, ch) in enumerate(cs):
        if bars is not None and i not in bars: continue
        r = kok(ch); kay = i in kaymali
        if mod == "yarim":
            if i % 2 == 1: B8.extend([(b, 1.7, r, False), (b + 1.75, 0.95, r, False)])
            else: B8.append((b, 2.7, r, False))
            B8.append((b + 2.75, 1.2, r, False))
        elif mod == "duz":
            B8.append((b, 2.2, r, False))
            if kay:                                    # oktav yukarı kayar, sonraki ölçünün başına geri iner
                B8.extend([(b + 2.5, 1.0, r, False), (b + 3.5, 0.5, r + 12, True)])
                KAYAN.add(round(b + 4, 3))
            else: B8.append((b + 2.5, 1.3, r, False))
        elif mod == "sek":
            B8.extend([(b, 0.7, r, False), (b + 0.75, 1.5, r, False)])
            if kay: B8.extend([(b + 2.5, 0.7, r, False), (b + 3.25, 0.7, r + 12, True)]); KAYAN.add(round(b + 4, 3))
            else: B8.append((b + 2.5, 1.25, r, False))
        elif mod == "drill":
            B8.append((b, 1.45 if i % 2 == 0 else 2.7, r, False))
            if i % 2 == 0: B8.append((b + 1.5, 1.2, r, False))
            if kay: B8.extend([(b + 2.75, 0.75, r + 12, True), (b + 3.5, 0.5, r + 7, True)])
            else: B8.append((b + 2.75, 1.2, r, False))
        elif mod == "uzun":
            B8.append((b, 3.9, r, False))
KAYAN = set()

# ---------- Çalgılar ----------
KAPO = S.KAPO + TON
GN = G.Gitar(seed=31, kapo=KAPO, spb=SPB, zaman_ms=9)            # iki ayrı çalış: sola ve sağa (genişlik; hitlerde yan/orta -10,3 dB)
GN2 = G.Gitar(seed=33, kapo=KAPO, spb=SPB, zaman_ms=12)
# 22 Aralık: "girişteki keman güzel ama tek başına itici; BLOK3 Kayıp Kalp'in girişine bak". Kayıp Kalp'in davulsuz kıtasında
# altta koyu, geniş, tekrar eden bir akustik gitar döngüsü var (ölçü: tını merkezi ~1,5 kHz, 2 kHz üstü çok az, yan/orta -6 dB,
# 4 ölçüde bir tekrar 0,90); bizim girişte keman çıplaktı (merkez 2,9 kHz, yan/orta -12 dB). GIRIS_ZEMIN=1: girişin ilk
# ölçüsünden kemanın altında koyu, geniş, iki çalış naylon arpej (kendi kanalı "zemin"; parlatan naylon zincirinden geçmez).
GIRIS_ZEMIN = os.environ.get("GIRIS_ZEMIN") == "1"
GIRIS_KEYIF = os.environ.get("GIRIS_KEYIF") == "1"
# 22 Aralık: "elektro gibi bi şey; Kayıp Kalp çalıntısı olmamalıyız; girişe bi çıtır". GIRIS_ELEKTRO=1: naylon zemin yerine
# temiz elektro gitar (FreePats FSBS Clean, CC0; ELEKTRO_SF2), parmakla arpej değil 3-3-2 kısa akor vuruşları, iki çalış
# sağ-sol, noktalı sekizlik ping-pong gecikme ve hafif chorus. Yalnız girişte.
GIRIS_ELEKTRO = os.environ.get("GIRIS_ELEKTRO") == "1"
# 22 Aralık (2): "her yeri aynı güzellik ve uyumda". Elektro yalnız girişteyken "Utanmasam"la birlikte doku naylona dönüyordu:
# ELEKTRO_YER ile elektro açılışta ve arada sürer (oralarda naylon çalmaz), "Ah" bölümlerinde (post) ve kapanışta geri gelir.
ELEKTRO_YER = [x for x in os.environ.get("ELEKTRO_YER", "intro").split(",") if x] if GIRIS_ELEKTRO else []
GZ1 = G.Gitar(seed=41, kapo=KAPO, spb=SPB, zaman_ms=10); GZ2 = G.Gitar(seed=43, kapo=KAPO, spb=SPB, zaman_ms=14)
def naylon(name, kalip="parmak", v=70, bars=None):
    for i, (b, ch) in enumerate(chords_of(name)):
        if bars is not None and i not in bars: continue
        GN.olcu(b, S.SEKIL[ch], kalip, v=v, tur=i); GN2.olcu(b, S.SEKIL[ch], kalip, v=v * 0.95, tur=i)

SAZ = []                    # (vuruş, süre, midi, kazanç, tremolo)
def saz_cal(notalar, g=0.8, oktav=0, trem=True):
    for b, d, m in notalar: SAZ.append((b, d, m + oktav, g, trem and d >= 0.9))

PAD = []                    # (vuruş, süre_vuruş, notalar, kesim, kazanç)
def pad_bolum(name, kesim, g=1.0, bars=None):
    prev = None
    for i, (b, ch) in enumerate(chords_of(name)):
        if bars is not None and i not in bars: prev = None; continue
        nts = [S.p(x) for x in S.CH[ch][:3]] + [S.p(S.CH[ch][0]) + 12]
        if prev is not None and PAD[-1][2] == nts and PAD[-1][0] + PAD[-1][1] == b:
            PAD[-1] = (PAD[-1][0], PAD[-1][1] + 4, nts, kesim, g)
        else: PAD.append((b, 4, nts, kesim, g))
        prev = ch

def pizz(name, v=72, bars=None, bos=(0, 5)):
    # 18 Aralık (4): 'bos' sekizliklerinde (düz kalıpta kick'in bastığı 1 ve 3-ve) pizzicato susar. Kısa nota kick'le aynı ana düşünce
    # eşlik kick'ten hemen sonra 4 dB sıçrıyordu (son nakarat; hitlerde 0,06, çeyrekler -1,44…0,60); kanalın kendisinde fark 12 dB idi.
    for i, (b, ch) in enumerate(chords_of(name)):
        if bars is not None and i not in bars: continue
        c = [S.p(x) + 12 for x in S.CH[ch]]
        for k, j in enumerate((0, 1, 2, 3, 2, 1, 2, 3)):
            if k in bos: continue
            note("pizz", b + 0.5 * k, 0.4, c[j], v if k % 2 == 0 else v - 12, jit=0.006)
def yayli(name, v=62, oct_up=0, bars=None):
    for i, (b, ch) in enumerate(chords_of(name)):
        if bars is not None and i not in bars: continue
        for m in [S.p(x) + oct_up for x in S.CH[ch]]: note("yayli", b, 3.95, m, v, jit=0.02)
def koro(name, v=60, bars=None):
    for i, (b, ch) in enumerate(chords_of(name)):
        if bars is not None and i not in bars: continue
        for m in [S.p(x) for x in S.CH[ch][1:]]: note("koro", b, 3.95, m, v, jit=0.02)
def piyano(name, v=62, bars=None):
    for i, (b, ch) in enumerate(chords_of(name)):
        if bars is not None and i not in bars: continue
        tr_ = "rhodes" if RHODES else "piyano"
        r = S.p(S.ROOT[ch]); note(tr_, b, 3.9, r, v + 4, jit=0.006); note(tr_, b, 3.9, r + 12, v - 6, jit=0.006)
        sag = [S.p(x) + 12 for x in S.CH[ch][1:]]
        for x, d in ((0, 1.4), (1.5, 1.4), (3, 0.9)):
            for m in sag: note(tr_, b + x, d, m, v if x == 0 else v - 8, jit=0.008)
def rhodes_akor(name, v=52, bars=None):
    """Tutulan yumuşak akor (sol el kök, sağ el üçlü-beşli-oktav): açılışta ve kıtalarda eşliğe gövde verir; ritim gitarda kalır."""
    for i, (b, ch) in enumerate(chords_of(name)):
        if bars is not None and i not in bars: continue
        r = S.p(S.ROOT[ch]); note("rhodes", b, 3.9, r, v, jit=0.006)
        for m in [S.p(x) + 12 for x in S.CH[ch][1:]] + [r + 12]: note("rhodes", b + 0.02, 3.85, m, v - 6, jit=0.01)
def klarnet_cevap(name):
    b = SEC[name][0] + 4 * (SEC[name][1] - 1)
    for x, d, nt in S.KLARNET: note("klarnet", b + x, d * 0.95, S.p(nt) - 12, 92 if x == 0 else 80, jit=0.008)

ZIL = []                    # (vuruş, midi, kazanç)
# İmza riff (18 Aralık (3)): nakaratın kendi kancası ("-tanmasam arıycam": Re Re Do Si♭ Do Re) 3-3-2 ritminde, her ölçüde bir basamak
# iner (Sol minörde Re → Do → Si♭ → La), son ölçü Hicaz'ın Fa diyezine uğrar. Kendi ezgimizden türedi; kimsenin riff'i değil.
# Vokalin sustuğu yerde çalar (nakarat sonrası, kapanış); nakaratta çalmaz, çünkü aynı notaları başka ritimle söyleyen vokale takılır.
RIFF_ADIM = (0, 0.75, 1.5, 2, 2.75, 3.5)
RIFF_NOTA = (("D5", "D5", "C5", "Bb4", "C5", "D5"), ("C5", "C5", "Bb4", "A4", "Bb4", "C5"),
             ("Bb4", "Bb4", "A4", "G4", "A4", "Bb4"), ("A4", "A4", "G4", "F#4", "A4", "C5"))
EV["riff"] = []; RIFF_SAZ = []
def riff(b0, olculer=(0, 1, 2, 3), v=88, saz_g=0.5, okt=0):
    for k in olculer:
        for j, (x, nt) in enumerate(zip(RIFF_ADIM, RIFF_NOTA[k % 4])):
            sure = (RIFF_ADIM[j + 1] if j < 5 else 4.0) - x
            vv = v * (1.0 if j in (0, 3) else 0.86 if j in (1, 4) else 0.78)
            note("riff", b0 + 4 * k + x, sure * 0.96, S.p(nt) + 12 * okt, vv, jit=0.007)
            RIFF_SAZ.append((b0 + 4 * k + x, min(sure, 1.0), S.p(nt) + 12 * okt, saz_g * (1.0 if j in (0, 3) else 0.8)))
def zil_riff(name, bars=(0, 4)):
    """Kıta 2: riff'in ilk hücresi zil sesiyle, seyrek (eski sekizlik arpej yerine): riff'i hatırlatır, vokale yer bırakır."""
    b0 = SEC[name][0]
    for i in bars:
        for j, (x, nt) in enumerate(zip(RIFF_ADIM, RIFF_NOTA[0])): ZIL.append((b0 + 4 * i + x, S.p(nt), 0.55 if j in (0, 3) else 0.4))

FX = []                     # (vuruş, sinyal, kazanç)
def riser_to(b_end, uz_vurus, g=0.5): FX.append((b_end - uz_vurus, SS.riser(FS, rng, uz_vurus * SPB), g))
def impact(b, g=0.6): FX.append((b, SS.impact(FS, rng), g))
def crash(b, g=0.35): FX.append((b, SS.crash(FS, rng), g))
def ters_crash(b_end, g=0.4):
    sig = SS.ters_crash(FS, rng, 1.6); FX.append((b_end - 1.6 / SPB, sig, g))
def dusus(b, g=0.35): FX.append((b, SS.dusus(FS, rng, 1.6), g))
if IMZA:                    # 21 Aralık (6): sentez crash / ters crash / riser yerine gerçek ziller (VSCO-2, CC0), kendi kanalında
    _ZD = os.path.join(os.environ["VSCO"], "Zil"); _zr = [0]
    def crash(b, g=0.35): _zr[0] += 1; put("zilg", IM.zil_vurus(_ZD, FS, "cymbal-crash1_mf", _zr[0]), b, g * 1.4)
    def ters_crash(b_end, g=0.4):
        if abs(b_end - SEC["chorus2"][0]) < 1e-6: return          # 1:42: kullanıcı B'yi seçti, 2. nakarattan önce de es (1. nakarattaki gibi)
        sig = IM.zil_kabar(_ZD, FS, 1.6); put("zilg", sig, b_end - len(sig) / FS / SPB, g * 1.2)
    def riser_to(b_end, uz_vurus, g=0.5):
        sig = IM.zil_kabar(_ZD, FS, uz_vurus * SPB); put("zilg", sig, b_end - len(sig) / FS / SPB, g)

# ---------- Durak pencereleri (uretim.py ile aynı) ----------
STOPS_FULL = [
    (line_beat("pre1", 1) + S.DURAK["pre"], SEC["chorus1"][0]),
    (line_beat("pre2", 1) + S.DURAK["pre"], SEC["chorus2"][0]),
    (line_beat("bridge", len(SEC["bridge"][3]) - 1) + S.DURAK["bridge"], SEC["chorus3"][0]),
    (line_beat("tag", 1), SEC["tag"][0] + 4 * SEC["tag"][1] + 8),
]
if "son_nakarat" in S.DURAK:
    STOPS_FULL.append((line_beat("chorus3", len(SEC["chorus3"][3]) - 1) + S.DURAK["son_nakarat"], SEC["tag"][0]))
STOPS_DRUM = [(SEC["verse1"][0] + 15, SEC["verse1"][0] + 16),      # kıta 1: ikinci beyitten önce bir vuruş nefes
              (SEC["verse2"][0] + 16, SEC["verse2"][0] + 24)]      # kıta 2: soru satırı davulsuz
PRE_DUR = {k: STOPS_FULL[i][0] for i, k in enumerate(("pre1", "pre2"))}
BRIDGE_DUR = STOPS_FULL[2][0]

# ---------- Düzen ----------
# Açılış: telefon titrer, kanca; naylon gitar + pad (süzgeçli)
_tit0 = SS.titresim(FS, rng, 1)        # rng sırası değişmesin diye her durumda üretilir
if os.environ.get("ACILIS_TEL", "1") == "1": put_sn("tel", _tit0, 0.0, 1.0)   # 23 Aralık: ACILIS_TEL=0 → giriş müziği varken baştaki titreşim yok ("0-1 sn dızz")
if "acilis" not in ELEKTRO_YER: naylon("acilis", "parmak", 66)
pad_bolum("acilis", 1200, 0.8)
if RHODES: rhodes_akor("acilis", 56); rhodes_akor("verse1", 48); rhodes_akor("verse2", 46)     # 19 Aralık: "girişte müziksiz gibi" geri bildirimi
# 20 Aralık: "önce bi çıtır müzik sonra utanmasam girsin; sonra çıtır bi boşluk, şarkı 'engeli kaldırdım'la başlasın".
# tanim.json'da "intro" (açılıştan önce) ve "ara" (açılışla kıta 1 arasında) bölümleri varsa: giriş gitar, pad ve Rhodes;
# ara aynı eşlik ve imza riff'inin son iki ölçüsü (Mi♭ ve Re7 üstünde iner, kıtanın Sol minörüne çözülür). Süzgeç arada açılır.
if "intro" in SEC:
    if not IMZA: naylon("intro", "parmak", 60)          # IMZA: girişte imza gitarı tek başına
    pad_bolum("intro", 1200, 0.8)
    if RHODES: rhodes_akor("intro", 52)
if "ara" in SEC:
    if "ara" not in ELEKTRO_YER: naylon("ara", "parmak", 62)
    pad_bolum("ara", 1400, 0.85); riff(SEC["ara"][0] - 8, olculer=(2, 3), v=74, saz_g=0.35)
    if RHODES: rhodes_akor("ara", 50)
ters_crash(SEC["verse1"][0], 0.3)
# Kıta 1: yarım zaman; 808 baştan, davul 3. ölçüden, hi-hat 3. ölçüden
naylon("verse1", "blok", 70); pad_bolum("verse1", 2000, 0.7)        # kıtada arpej yerine akor vuruşu: hitlerde eşlikte tek başına yürüyen ezgi yok
bas("verse1", "yarim")
davul("verse1", "yarim", bars=range(2, 8)); kk(SEC["verse1"][0], 0.85); kk(SEC["verse1"][0] + 4, 0.7)
_yz = hece_zaman("verse1", "V1c", [6, 9])                 # "yazıp yazıp": klavye
if _yz: put_sn("tel", SS.yazma(FS, rng, _yz[1][1] - _yz[0][0] + 0.2, 9), _yz[0][0], 0.9)
def pre(name):
    b0 = SEC[name][0]; dur = PRE_DUR[name]
    naylon(name, "parmak", 64, bars=[0]); pad_bolum(name, 1600, 1.0); yayli(name, 54)
    trampet_rulo(b0, dur - b0, 0.15, 0.75); riser_to(dur, dur - b0, 0.5)
    for x in range(int(dur - b0)): hh(b0 + x, 0.4); hh(b0 + x + 0.5, 0.3)
    bas(name, "uzun", bars=[0])
    put("tel", SS.dokunma(FS, rng), SEC[name][0] + 8 - 0.35, 1.0)        # tuşa basar: nakarat
def chorus(name, n=1):
    b0 = SEC[name][0]
    davul(name, "duz"); bas(name, "duz", kaymali=(7,))
    pad_bolum(name, 2600 if n < 3 else 3200, 1.0)
    if n >= 2: pizz(name, 70)                                                  # ilk nakarat sade: gitar, pad, davul, 808
    naylon(name, "parmak", 64)
    if n >= 2: yayli(name, 62 if n == 2 else 70, 12)
    if n >= 3:
        for key in SEC[name][3]: saz_cal(satir(name, key), g=0.45, trem=False)   # saz ezgiyi yazılı perdeden ikiler; tremolosuz (titrek hâli plastik duruyordu)
    impact(b0, 0.5 + 0.1 * n); crash(b0, 0.3)
    if n > 1: ters_crash(b0, 0.35)
def post(name):
    davul(name, "duz"); bas(name, "duz", kaymali=(3,)); pad_bolum(name, 1800, 0.9)
    if name not in ELEKTRO_YER: naylon(name, "parmak", 62)
    riff(SEC[name][0])                                                         # nakarat sonrası = riff'in yeri ("Ah…" uzun nota, riff altında yürür)
    dusus(SEC[name][0] + 4 * SEC[name][1] - 4, 0.3)
# 18 Aralık (4): hitlerde davul 30 saniyede ortanca 2 kez (1,6–3,1) en az bir vuruş susuyor; bizim nakaratta hiç susmuyordu.
# Davul ve 808 susar, eşlik ve ses sürer; sonraki ölçünün başında hep birlikte girer.
SUS = []
def sus(name, olcu, v0, v1):
    b = SEC[name][0] + 4 * olcu; SUS.append((b + v0, b + v1))
pre("pre1"); chorus("chorus1", 1); post("post1")
# Kıta 2: drill
naylon("verse2", "blok", 64); pad_bolum("verse2", 2000, 0.7); zil_riff("verse2")
davul("verse2", "sek"); bas("verse2", "sek", kaymali=(3, 7)); impact(SEC["verse2"][0] + 24, 0.3)
pre("pre2"); chorus("chorus2", 2); post("post2")
# Köprü: davulsuz; piyano, pad, yaylı; sonda teyp durması (aşağıda bus üzerinde)
piyano("bridge", 64); pad_bolum("bridge", 1400, 1.0); yayli("bridge", 56)
bas("bridge", "uzun", bars=[2, 3]); dusus(SEC["bridge"][0], 0.3)
# 22 Aralık: CIPLAK=1 → son nakaratın ilk yarısı çıplak (ses, yaylılar, kontrbas, karşı ezgide keman); 5. ölçüde her şey birden
# girer (vuruş, zil, ters zil). Hem duygusal an hem TikTok'ta kullanılacak ayrı bir parça.
CIPLAK = IMZA and os.environ.get("CIPLAK", "0") == "1"
if CIPLAK:
    _cy = list(range(4, SEC["chorus3"][1])); _cb0 = SEC["chorus3"][0]
    davul("chorus3", "duz", bars=_cy); bas("chorus3", "duz", bars=_cy, kaymali=(7,))
    pad_bolum("chorus3", 1600, 0.6, bars=[0, 1, 2, 3]); pad_bolum("chorus3", 3200, 1.0, bars=_cy)
    pizz("chorus3", 70, bars=_cy); naylon("chorus3", "parmak", 64, bars=_cy); yayli("chorus3", 70, 12, bars=_cy)
    for key in SEC["chorus3"][3]: saz_cal([n for n in satir("chorus3", key) if n[0] >= _cb0 + 16 - 0.01], g=0.45, trem=False)
    impact(_cb0 + 16, 0.9); crash(_cb0 + 16, 0.35); ters_crash(_cb0 + 16, 0.4)
else: chorus("chorus3", 3)
if os.environ.get("SUS", "1") == "1":
    for _nm in ("chorus1", "chorus2"): sus(_nm, 3, 2.94, 4.0); sus(_nm, 7, 2.94, 4.0)   # 2. ve 4. satırın sonu, birer vuruş
    # kıta 2'ye duruş eklenmedi: 5.–6. ölçü zaten davulsuz (STOPS_DRUM, soru satırı); 4. ölçünün rulosu o sessizliğe götürür
    sus("chorus3", 3, 2.94, 4.0)                                                         # son nakaratın son ölçüsü zaten çıplak
# Kapanış: yarım zaman, süzgeç kapanır (bus üzerinde); son satır çıplak; dokunma ve çalan telefon
davul("tag", "yarim", bars=[0, 1]); bas("tag", "yarim", bars=[0, 1]); pad_bolum("tag", 1400, 0.8, bars=[0, 1])
if "tag" not in ELEKTRO_YER: naylon("tag", "parmak", 60, bars=[0, 1])
riff(SEC["tag"][0], olculer=(0, 1), v=80, saz_g=0.4)
_son = satir("tag", "PCz")
_t_son = (_son[-1][0] + _son[-1][1]) * SPB if _son else (SEC["tag"][0] + 16) * SPB
if _SON_T: _t_son = _SON_T
if os.environ.get("SON", "cal") == "arama":        # öneri: şarkı başladığı gibi biter, telefon titrer (o arıyor); son söz "'Arama' arıyor"
    put_sn("tel", SS.titresim(FS, rng, 2), _t_son + 0.7, 1.0)
elif os.environ.get("SON") == "calarton" and KM_I is not None and KANCA:
    # 22 Aralık: tuşa basar; çalma sesi yerine onun "çalar ton"u gelir: girişin kanca ezgisi, telefon hoparlöründen. Şarkı açıldığı
    # ezgiyle kapanır; ezgi beşlide (La) yarıda kalır: açtı mı, açmadı mı belli değil.
    put_sn("tel", SS.dokunma(FS, rng), _t_son + 0.55, 1.0)
    _ct0 = _t_son + 1.1; _cb = _ct0 / SPB
    _cev = [(_cb + x, d, S.p(nt), 80) for x, d, nt in IM.KANCA[KANCA] if x < 8]
    _cy = KM_I.grup(_cev, N, smp, SPB, kisi=3, seed=40, yayilim=0.0).mean(axis=0)
    _c8 = resample_poly(_cy, 8000, FS); _c8 = sosfilt(butter(4, [300, 3400], "bp", fs=8000, output="sos"), _c8)   # telefon hattı
    _c8 = _c8 / (np.max(np.abs(_c8)) + 1e-9); _mu = 255.0
    _c8 = np.sign(_c8) * np.log1p(_mu * np.abs(_c8)) / np.log1p(_mu); _c8 = np.round(_c8 * 127) / 127     # 8 bit μ-law
    _c8 = np.sign(_c8) * ((1 + _mu) ** np.abs(_c8) - 1) / _mu
    _cy = resample_poly(_c8, FS, 8000)[:N]; _cy = np.tanh(2.2 * _cy) / np.tanh(2.2)                    # küçük hoparlör
    _cy = sosfilt(butter(2, [480, 3200], "bp", fs=FS, output="sos"), _cy)
    _ce = int((END / FS - 0.25) * FS); _cf = int(0.35 * FS)
    _cy[_ce:] = 0; _cy[_ce - _cf:_ce] *= np.linspace(1, 0, _cf)
    ekle("calarton", _cy, 0, 1.0)
else:                                             # tuşa basar, telefon çalar
    put_sn("tel", SS.dokunma(FS, rng), _t_son + 0.55, 1.0)
    put_sn("tel", SS.calma(FS, 1), _t_son + 1.0, 0.55)

# 21 Aralık (5): imza ezgisi ve zengin eşlik (ayrıntı ve gerekçe imza.py'nin başında). Eski riff, zil ve GM yaylıları çıkar;
# imza gitarı girişte, arada, nakarat sonralarında ve kapanışta; yaylı grubu (VSCO) ön nakarat, nakarat, köprü; keman
# 2. ve son nakaratta uzun karşı ezgi, 2. nakarat sonrasında imzanın tepe notaları; arp köprüde; glockenspiel süs.
if IMZA:
    rng_i = np.random.default_rng(71)
    EV["riff"].clear(); RIFF_SAZ.clear(); ZIL.clear(); EV["yayli"].clear()
    IMZ, KEMAN, YAY, ARP, GLOCK = [], [], [], [], []
    def imza_cal(name, bars=None, v=92):
        for i, (b, ch) in enumerate(chords_of(name)):
            if bars is not None and i not in bars: continue
            for x, d, m, vv, kay in IM.hucre(ch, S.p, v):
                IMZ.append((b + x + (rng_i.normal(0, 0.006) if x else 0.0), d * 0.97, m, int(np.clip(vv + rng_i.integers(-5, 6), 1, 127)), kay))
    if not KANCA: imza_cal("intro", v=98); imza_cal("ara", v=94)
    if KANCA_STIL not in ("flut", "katman"): imza_cal("post1", v=88); imza_cal("post2", v=96)
    imza_cal("tag", bars=[0, 1], v=90)
    def karsi(name, v, liste, oktav=0):
        for x, d, nt in liste: KEMAN.append((SEC[name][0] + x, d, S.p(nt) + 12 * oktav, v))
    karsi("chorus2", 66, IM.KARSI); karsi("chorus3", 76, IM.KARSI); karsi("bridge", 58, IM.KOPRU)
    for b, ch in chords_of("post2"):                     # 2. nakarat sonrası: keman imzanın tepe notasını bir oktav üstte tutar
        _t = IM.hucre(ch, S.p)[2]; KEMAN.append((b + _t[0], 2.0, _t[2] + 12, 74))
    def yay_akor(name, v=64, cello=True):
        for b, ch in chords_of(name):
            vc, va, vl = IM.SES[ch]
            YAY.append(("vl", b, 3.95, [S.p(x) for x in vl], v)); YAY.append(("va", b, 3.95, [S.p(va)], v - 4))
            if cello: YAY.append(("vc", b, 3.95, [S.p(vc)], v - 6))
    for _nm, _v, _c in (("pre1", 56, False), ("pre2", 58, False), ("chorus1", 54, False), ("post1", 56, False),
                        ("chorus2", 64, True), ("post2", 64, True), ("bridge", 58, True), ("chorus3", 72, True)): yay_akor(_nm, _v, _c)
    for b, ch in chords_of("bridge"):                    # arp: köprüde sekizlik arpej
        c = [S.p(x) for x in S.CH[ch]]; seq = [c[0], c[1] + 12, c[2] + 12, c[3] + 12, c[2] + 24, c[3] + 12, c[2] + 12, c[1] + 12]
        for k in range(8): ARP.append((b + 0.5 * k, 1.0, seq[k], 62 if k % 2 == 0 else 50))
    for nm in (("ara", "post2") if not KANCA else ("post2",)):   # glockenspiel: imzanın ilk üç notası bir oktav üstte (KANCA: arada kanca çalar)
        for b, ch in chords_of(nm):
            for j, (x, d, m, vv, kay) in enumerate(IM.hucre(ch, S.p)):
                if j < 3: GLOCK.append((b + x, d, m + 12, 66))
    for i in (0, 4):                                     # kıta 2: imzanın Sol minör hücresi (eski zil riff'inin yeri)
        for x, d, m, vv, kay in IM.hucre("Gm", S.p): GLOCK.append((SEC["verse2"][0] + 4 * i + x, d, m + 12, 46))
    for nm in ("chorus1", "chorus2", "chorus3"): GLOCK.append((SEC[nm][0], 2.0, S.p("D6"), 78))
    # 21 Aralık (6): "girişte sönük, sadece gitar". Keman imzayı gitarla birlikte çalar (giriş, ara, kapanış); altta kontrbas
    # (yay) ve çello (akorların üçlüleri, inen çizgi); telefon süzgeci kalkar (aşağıda); girişten açılışa gerçek zil kabarması.
    # Kullanıcı: "gitar, viyolonsel, kontrbas, piyano... abartılı da olmasın": her biri yalnız birkaç bölümde, arkada.
    for nm, bars in ((("intro", None), ("ara", None)) if not KANCA else ()) + (("tag", [0, 1]),):
        for i, (b, ch) in enumerate(chords_of(nm)):
            if bars is not None and i not in bars: continue
            for x, d, m, vv, kay in IM.hucre(ch, S.p, 80): KEMAN.append((b + x, d, m, vv))
    KBAS, CELLO = [], []
    def kb_kok(ch):
        r = S.p(S.ROOT[ch])
        while r > 44: r -= 12
        while r < 33: r += 12
        return r
    for nm in ("intro", "acilis", "ara", "bridge"):
        for i, (b, ch) in enumerate(chords_of(nm)):
            if KANCA and nm == "intro" and (i < (3 if KANCA_STIL == "katman" else 2) or KANCA_STIL in ("pop", "flut")): continue   # KANCA: alt sonra girer (pop: 808 var, kontrbas yok)
            KBAS.append((b, 3.95, kb_kok(ch), 72))
    for b, ch in chords_of("tag")[:2]: KBAS.append((b, 3.95, kb_kok(ch), 66))
    if CIPLAK:                                           # çıplak yarıda alt: kontrbas yayla kökleri tutar
        for b, ch in chords_of("chorus3")[:4]: KBAS.append((b, 3.95, kb_kok(ch), 62))
    for nm, nts in (("intro", ["G3", "F#3"] if not KANCA else []), ("acilis", ["Bb3", "A3", "G3", "F#3"]), ("ara", ["G3", "F#3"]),
                    ("post1", ["G3", "F3", "G3", "F#3"]), ("post2", ["G3", "F3", "G3", "F#3"])):
        for (b, ch), nt in zip(chords_of(nm), nts): CELLO.append((b, 4.0, S.p(nt), 64))
    ters_crash(SEC["acilis"][0], 0.22)
    KANCA_EV = []
    if KANCA:
        rng_k = np.random.default_rng(74)
        _ib = SEC["intro"][0] + 4 * (SEC["intro"][1] - 4)                  # girişin son 4 ölçüsü
        if KANCA_STIL == "orkestra":
            for b, ch in chords_of("intro")[-2:]: CELLO.append((b, 4.0, S.p({"Eb": "G3", "D7": "F#3"}.get(ch, "G3")), 60))
        for x, d, nt in IM.KANCA[KANCA]:
            KANCA_EV.append((_ib + x + (rng_k.normal(0, 0.008) if x else 0.0), d, S.p(nt), (76 if x < 8 else 86) + int(rng_k.integers(-4, 5))))
        for x, d, nt in IM.KANCA_ARA[KANCA]:
            KANCA_EV.append((SEC["ara"][0] + x + rng_k.normal(0, 0.008), d, S.p(nt), 80 + int(rng_k.integers(-4, 5))))
        if KANCA_STIL == "orkestra": naylon("intro", "parmak", 50)        # altta yumuşak naylon
        if KANCA_STIL in ("flut", "katman"):                              # nakarat sonraları: son iki ölçüde (Mi♭maj7 Re7) kanca
            for nm, v0 in (("post1", 72), ("post2", 80)):
                for x, d, nt in IM.KANCA_ARA[KANCA]:
                    KANCA_EV.append((SEC[nm][0] + 8 + x + rng_k.normal(0, 0.008), d, S.p(nt), v0 + int(rng_k.integers(-4, 5))))
            if KANCA_STIL == "flut": yay_akor("intro", 44, True)
            else:                                                         # katman: yaylılar girişte sırayla girer
                for i, (b, ch) in enumerate(chords_of("intro")):
                    vc, va, vl = IM.SES[ch]
                    if i >= 1: YAY.append(("vl", b, 3.95, [S.p(x) for x in vl], 56 + 2 * i))      # 2. ölçü: ikinci kemanlar
                    if i >= 2: YAY.append(("va", b, 3.95, [S.p(va)], 58)); YAY.append(("vc", b, 3.95, [S.p(vc)], 60))   # 3.: viyola, çello
            yay_akor("acilis", 50, True); yay_akor("ara", 46, True)       # yaylılar: uzun, yumuşak akor
    KANCA_G = []
    if KANCA_STIL in ("pop", "flut", "katman"):
        # Riff: kanca notaları naylon gitarda kısa çekilir, her ölçünün başında akorun kökü (gitarın alt telleri, 40-52)
        for b, d, m, v in (KANCA_EV if KANCA_STIL == "pop" else []): KANCA_G.append((b, max(0.2, d * 0.92), m, v, False))
        for nm in (("intro", "ara") if KANCA_STIL == "pop" else ()):
            for b, ch in chords_of(nm):
                r = S.p(S.ROOT[ch])
                while r > 52: r -= 12
                while r < 40: r += 12
                KANCA_G.append((b + rng_k.normal(0, 0.006), 1.8, r, 70 + int(rng_k.integers(-4, 5)), False))
        # Davul: ilk iki ölçü sekizlik hi-hat ve 2-4'te hafif el şıklatma; son iki ölçü kıtanın yarım zamanı ve 808
        _b0, _n = SEC["intro"][0], SEC["intro"][1]
        if GIRIS_KEYIF:   # 22 Aralık: "hadi olsun bitsin bi giriş gibi; keyifli olması lazım": ilk ölçüden oturan, rahat bir vuruş
            davul("intro", "yarim", bars=list(range(_n))); bas("intro", "yarim", bars=list(range(1, _n)))   # 808 ikinci ölçüde
        else:
            for i in (range(_n - 2) if not KADEME else [_n - 2]):
                b = _b0 + 4 * i
                for k in range(8): hh(b + 0.5 * k, 0.55 if k % 2 == 0 else 0.42)
                put("clap", CLP, b + 1, 0.38); put("clap", CLP, b + 3, 0.42)
            _yb = [_n - 2, _n - 1] if not KADEME else [_n - 1]
            davul("intro", "yarim", bars=_yb); bas("intro", "yarim", bars=_yb)
    if KADEME:     # 21 Aralık (7e): ilk iki ölçüde flüt yalnız (altında yalnız pad): yaylı ve Rhodes 3. ölçüde girer
        _k0, _k1 = SEC["intro"][0], SEC["intro"][0] + 4 * (SEC["intro"][1] - 2)
        if KANCA_STIL == "flut": YAY[:] = [e for e in YAY if not (_k0 <= e[1] < _k1 - 0.1)]
        else: PAD[:] = [e for e in PAD if not (_k0 - 0.1 <= e[0] < _k1 - 0.1)]   # katman: ilk iki ölçü yalnız kemanlar
        EV["rhodes"][:] = [e for e in EV["rhodes"] if not (_k0 - 0.1 <= e[0] < _k1 - 0.1)]
    EV["piyano2"], EV["shaker"], EV["tef"] = [], [], []
    for nm, bars in (("chorus2", range(4, 8)), ("chorus3", None)):       # piyano: nakaratın üst sesinde seyrek akor
        for i, (b, ch) in enumerate(chords_of(nm)):
            if bars is not None and i not in bars: continue
            vc, va, vl = IM.SES[ch]
            for m in [S.p(x) + 12 for x in vl] + [S.p(va) + 12]: note("piyano2", b, 1.4, m, 58, jit=0.006)
            note("piyano2", b + 2.5, 1.2, S.p(vl[1]) + 12, 50, jit=0.006)
    if KANCA_STIL == "orkestra":                                        # girişin son iki ölçüsü: hafif sekizlik shaker
        for k in range(16):
            EV["shaker"].append((SEC["intro"][0] + 4 * (SEC["intro"][1] - 2) + 0.5 * k + rng_i.normal(0, 0.004), 0.2, 55 if k % 2 == 0 else 56, (40, 26)[k % 2] + int(rng_i.integers(-4, 5))))
    if GIRIS_KEYIF:                                                     # girişte yumuşak, salınımlı on altılık shaker
        for k in range(16 * SEC["intro"][1]):
            v = (50, 24, 38, 26)[k % 4] + int(rng_i.integers(-5, 6))
            EV["shaker"].append((SEC["intro"][0] + 0.25 * k + (0.03 if k % 2 else 0.0) + rng_i.normal(0, 0.004), 0.2, 55 if k % 4 == 0 else 56, v))
    for nm in ("chorus2", "post2", "chorus3"):                          # gerçek yumurta shaker: on altılık, salınımlı
        b0, n = SEC[nm][0], SEC[nm][1]
        for k in range(16 * n):
            v = (62, 30, 46, 32)[k % 4] + int(rng_i.integers(-6, 7))
            EV["shaker"].append((b0 + 0.25 * k + (0.028 if k % 2 else 0.0) + rng_i.normal(0, 0.004), 0.2, 55 if k % 4 == 0 else 56, v))
    for nm in ("post2", "chorus3"):                                     # tef: 2 ve 4'te
        b0, n = SEC[nm][0], SEC[nm][1]
        for k in range(n):
            for x in (1, 3): EV["tef"].append((b0 + 4 * k + x + rng_i.normal(0, 0.005), 0.5, 57, 70 + int(rng_i.integers(-8, 8))))

# 23 Aralık: "ortada bi boşluk varsa, gerçekten bizim şarkımızın klarnet solosu gibi, alttan yanık girsin". tanim.json'da "solo"
# bölümü varsa altını çalar: ilk ölçü yalnız pad, naylon ve uzun bas (klarnet alttan girer), 2-4. ölçüler yarım zaman davul ve
# Rhodes, 5-8. ölçüler düz vuruş ve yaylılar (klarnet kancayı çalar). Klarnetin kendisi klarnet_cal.py ile ayrıca çalınır.
# En son üretilir ve kendi rastgele sayılarını kullanır: öteki bölümlerin çalışı değişmez.
if "solo" in SEC:
    _rs = (rng, GN.rng, GN2.rng, rng_d if DAVUL_ORNEK else None)
    rng, GN.rng, GN2.rng = np.random.default_rng(91), np.random.default_rng(92), np.random.default_rng(93)
    if DAVUL_ORNEK: rng_d = np.random.default_rng(94)
    pad_bolum("solo", 1400, 0.85, bars=[0, 1, 2, 3]); pad_bolum("solo", 2400, 1.0, bars=[4, 5, 6, 7])
    naylon("solo", "parmak", 58)
    bas("solo", "uzun", bars=[0]); bas("solo", "yarim", bars=[1, 2, 3]); bas("solo", "duz", bars=[4, 5, 6, 7])
    davul("solo", "yarim", bars=[1, 2, 3]); davul("solo", "duz", bars=[4, 5, 6, 7])
    rhodes_akor("solo", 46, bars=[1, 2, 3]); yayli("solo", 56, bars=[4, 5, 6, 7])
    rng, GN.rng, GN2.rng = _rs[0], _rs[1], _rs[2]
    if DAVUL_ORNEK: rng_d = _rs[3]

# ---------- Çal ----------
def render_events(events, sf2path, tag, program=0, gain="0.5"):
    mf = mido.MidiFile(type=1, ticks_per_beat=480); t = mido.MidiTrack(); mf.tracks.append(t)
    t.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(S.BPM), time=0))
    t.append(mido.Message("program_change", channel=0, program=program, time=0))
    evs = []
    for b, d, m, v in events: evs.append((b, 1, m, v)); evs.append((b + d, 0, m, 0))
    last = 0
    for b, on, m, v in sorted(evs, key=lambda e: (e[0], e[1])):
        tick = int(round(max(b, 0) * 480))
        t.append(mido.Message("note_on" if on else "note_off", channel=0, note=m, velocity=v, time=max(0, tick - last))); last = tick
    mp, wp = os.path.join(TMP, f"h_{tag}.mid"), os.path.join(TMP, f"h_{tag}.wav")
    mf.save(mp)
    subprocess.run(["fluidsynth", "-ni", "-q", "-g", gain, "-R", "0", "-C", "0", "-r", str(FS), "-F", wp, sf2path, mp], check=True, capture_output=True)
    y, _ = sf.read(wp, always_2d=True); y = y.mean(axis=1)
    return np.pad(y, (0, max(0, N - len(y))))[:N]

_RH = {}
def _rh_ornek(m, v):
    kok = (29, 35, 40, 45, 50, 55, 59, 62, 65, 71, 76, 81, 86, 91, 96)
    r = min(kok, key=lambda k: (abs(k - m), k > m))
    kat = 5 if v < 45 else 4 if v < 72 else 3 if v < 95 else 2 if v < 115 else 1     # _5 en yumuşak katman (SFZ: lovel 1)
    for kk in (kat, kat + 1, kat - 1, kat + 2, kat - 2):
        p = glob.glob(os.path.join(RHODES, f"A_{r:03d}__*_{kk}.flac"))
        if p: break
    if (p[0], m) not in _RH:
        y, fs_ = sf.read(p[0], always_2d=True); y = y.mean(axis=1)[:int(9 * fs_)]
        adim = fs_ / FS * 2 ** ((m - r) / 12)                       # perde kaydırma: en çok ±3 yarım ses, doğrusal ara değer yeter (yumuşak tını)
        _RH[(p[0], m)] = np.interp(np.arange(0, len(y) - 1, adim), np.arange(len(y)), y)
    return _RH[(p[0], m)]
def render_rhodes(events):
    y = np.zeros(N)
    if not RHODES: return y
    for b, d, m, v in events:
        sig = _rh_ornek(m, v); i = smp(b)
        if i >= N: continue
        n_ = min(len(sig), int((d * SPB + 0.5) * FS), N - i); env = np.ones(n_); r0 = int(d * SPB * FS)
        if r0 < n_: env[r0:] = np.exp(-np.arange(n_ - r0) / (0.1 * FS))          # tuştan kalkınca sönüm (SFZ ampeg_release ~0,3 sn)
        y[i:i + n_] += sig[:n_] * env * (0.6 + 0.4 * v / 127)
    return y
def render_saz():
    y = np.zeros(N)
    for b, d, m, g, trem in SAZ:
        f = SS.hz(m)
        if trem:                                  # kanun / saz tremolosu: uzun notada vuruşta altı tezene
            k = max(1, int(d * 6))
            for j in range(k):
                sig = SS.saz(FS, f, 0.35, rng, parlak=0.6); i = smp(b + j / 6)
                if i < N: jj = min(N, i + len(sig)); y[i:jj] += sig[:jj - i] * g * (1.0 if j == 0 else 0.5)
        else:
            sig = SS.saz(FS, f, d * SPB + 0.35, rng); i = smp(b)
            if i < N: jj = min(N, i + len(sig)); y[i:jj] += sig[:jj - i] * g
    return y
def render_riff_saz():
    y = np.zeros(N)
    for n_, (b, d, m, g) in enumerate(RIFF_SAZ):                               # 18 Aralık (4): dümdüz çalınca "MIDI" duruyordu
        j_ = n_ % 6                                                            # ölçünün 1. notası alttan kayar, 4. notası üstten çarpma, son nota titrer
        sig = SS.saz(FS, SS.hz(m), d * SPB + 0.3, rng, parlak=0.75, carpma=(-1.0 if j_ == 0 else 2.0 if j_ == 3 else 0.0), titreme=(14.0 if j_ == 5 else 0.0))
        i = smp(b + (rng.normal(0, 0.008) if j_ else 0.0))
        if i < N: jj = min(N, i + len(sig)); y[i:jj] += sig[:jj - i] * g
    return y
PAD_SF2 = os.environ.get("PAD_SF2")     # 19 Aralık: kaydedilmiş pad (FreePats Synth Pad Bowed, CC0); verilmezse testere sentezi
def render_events_st(events, sf2path, tag, program=0, gain="0.5"):
    render_events(events, sf2path, tag, program, gain)
    y, _ = sf.read(os.path.join(TMP, f"h_{tag}.wav"), always_2d=True); y = y.T
    return np.pad(y, ((0, 0), (0, max(0, N - y.shape[1]))))[:, :N]
def render_pad():
    if PAD_SF2:
        ev = [(b, d, m, int(np.clip(92 * g, 1, 127))) for b, d, nts, kesim, g in PAD for m in nts]
        y = render_events_st(ev, PAD_SF2, "pad_sf2", gain="0.6")
        # bölümün süzgeci (kesim) zamanla değişir: blok blok, süzgeç durumu taşınarak (tık olmasın)
        kes = np.full(N, 2000.0)
        for b, d, nts, kesim, g in PAD: kes[smp(b):smp(b + d)] = kesim * float(os.environ.get("PAD_KESIM_KAT", "1.6"))
        out = np.zeros_like(y); blk = 1024; zi = np.zeros((1, 2, 2))
        for k in range(0, N, blk):
            sos = butter(2, min(kes[k], 16000), "lp", fs=FS, output="sos")
            out[:, k:k + blk], zi = sosfilt(sos, y[:, k:k + blk], axis=-1, zi=zi)
        return out
    y = np.zeros((2, N))
    for b, d, nts, kesim, g in PAD:
        for c in range(2):
            sig = SS.pad(FS, nts, d * SPB, rng, kesim=kesim, ses=3, sapma=20); i = smp(b)
            if i < N: jj = min(N, i + len(sig)); y[c, i:jj] += sig[:jj - i] * g
    return y
def render_zil():
    y = np.zeros(N)
    for b, m, g in ZIL:
        sig = SS.zil(FS, SS.hz(m), 0.9, oran=3.5, indeks=1.6); i = smp(b)
        if i < N: jj = min(N, i + len(sig)); y[i:jj] += sig[:jj - i] * g
    return y
for b, sig, g in FX: put("fx", sig, b, g)
# 19 Aralık: ORNEK_808=<wav> verilirse 808'in tınısı kaydedilmiş bir 808 vuruşundan (SampleRadar 808 Weight, tek devir dalga tablosu);
# perde, kayma ve zarf yine bizim notalarımızdan. Verilmezse sinüs + doygunluk.
_d808 = None
if os.environ.get("ORNEK_808"):
    _y8, _f8 = sf.read(os.environ["ORNEK_808"], always_2d=True); _d808 = SS.tek_devir(_y8.mean(axis=1), _f8, t=float(os.environ.get("ORNEK_808_T", "0.25")))
b808 = SS.b808(FS, [(b * SPB, d * SPB, m, k or round(b, 3) in KAYAN) for b, d, m, k in B8], N, dalga=_d808,
               surus=float(os.environ.get("SURUS_808", "2.8")))   # KAYAN: oktavdan geri inen ölçü başları

stems = {k: ST[k] for k in ("kick", "snare", "hat", "fx", "tel")}
if "calarton" in ST: stems["calarton"] = ST["calarton"]
_c = ST["clap"]; _d = int(0.009 * FS)
stems["clap"] = np.stack([_c, np.concatenate([np.zeros(_d), _c[:-_d]])])
if GIRIS_ZEMIN:
    for i, (b, ch) in enumerate(chords_of("intro")):
        GZ1.olcu(b, S.SEKIL[ch], "parmak", v=60, tur=i); GZ2.olcu(b, S.SEKIL[ch], "parmak", v=56, tur=i + 1)
    _z1 = render_events(GZ1.olaylar(), P_NYLON, "zemin1", gain="0.6"); _z2 = render_events(GZ2.olaylar(), P_NYLON, "zemin2", gain="0.6")
    stems["zemin"] = np.stack([_z1 + 0.25 * _z2, 0.25 * _z1 + _z2])
if GIRIS_ELEKTRO:
    _eg = []
    for _sd, _vv in ((51, 64), (53, 60)):
        _g = G.Gitar(seed=_sd, kapo=KAPO, spb=SPB, zaman_ms=8)
        for i, (b, ch) in enumerate([x for _y in ELEKTRO_YER if _y in SEC for x in (chords_of(_y)[:2] if _y == "tag" else chords_of(_y)[4:] if _y == "chorus3" and CIPLAK else chords_of(_y))]):   # akor vuruşu elektro piyano gibi duyuldu (etiket: e-piyano 0,18, gitar 0,13);
            _ns = G.notalar(S.SEKIL[ch], KAPO)[-3:]            # ince tellerde seyrek tek nota + gecikme: gitar 0,26, e-piyano 0,06
            for x, j, d in ((0, 2, 0.7), (0.75, 1, 0.6), (1.5, 0, 0.9), (2.5, 1, 0.6), (3.0, 2, 0.9)):
                _g._nota(_ns[j][0], b + x + _g.rng.normal(0, _g.zj), d, _ns[j][1], _vv + _g.rng.normal(0, 5))
        _y = render_events([e for e in _g.olaylar() if e[2] >= 52], os.environ["ELEKTRO_SF2"], f"elektro{_sd}", gain="0.6")
        _k = Pedalboard([Distortion(6), LowpassFilter(6500)])((2.0 * _y)[None, :].astype(np.float32), FS)[0]   # hafif amfi (paralel %40): gitar 0,34
        _eg.append(0.6 * _y / (np.abs(_y).max() + 1e-9) + 0.4 * _k / (np.abs(_k).max() + 1e-9))
    _gd = int(0.75 * SPB * FS); _gt = sosfilt(butter(2, 3200, "lp", fs=FS, output="sos"), 0.5 * (_eg[0] + _eg[1]))
    _gk = lambda x, k: np.concatenate([np.zeros(k), x[:-k]])
    stems["elektro"] = np.stack([_eg[0] + 0.35 * _eg[1] + 0.30 * _gk(_gt, _gd) + 0.10 * _gk(_gt, 3 * _gd),
                                 0.35 * _eg[0] + _eg[1] + 0.24 * _gk(_gt, 2 * _gd) + 0.08 * _gk(_gt, 4 * _gd)])
stems.update({
    "bas808": b808,
    "nylon": (lambda a, b: np.stack([a + 0.12 * b, 0.12 * a + b]))(render_events(GN.olaylar(), P_NYLON, "nylon", gain="0.6"),
                                                                           render_events(GN2.olaylar(), P_NYLON, "nylon2", gain="0.6")),
    "pizz": render_events(EV["pizz"], P_GM, "pizz", program=45),
    "yayli": render_events(EV["yayli"], P_GM, "yayli", program=48),
    "koro": render_events(EV["koro"], P_GM, "koro", program=52),
    "piyano": render_events(EV["piyano"], P_PIANO, "piyano"),
    "rhodes": render_rhodes(EV["rhodes"]),
    "klarnet": render_events(EV["klarnet"], P_CLAR, "klarnet"),
    "elcirp": (lambda a, b: np.stack([a + 0.25 * b, 0.25 * a + b]))(render_events(EV["elcirp"], P_PERC, "elcirp"), render_events(EV["elcirp2"], P_PERC, "elcirp2")),
    "saz": render_saz(), "pad": render_pad(), "zil": render_zil(),
})
def parlat(x, oran=0.8, surus=6.0):
    """Üst harmonik üretici: 500 Hz üstünü doyurur, çıkanın 1,5 kHz üstünü geri katar. Naylon gitar örneği koyu
    (1-4 kHz payı 0,02; hitlerin eşliğinde 0,12): süzgeçle açmak yetmiyor, harmonik eklemek gerekiyor."""
    h = sosfilt(butter(2, 500, "hp", fs=FS, output="sos"), x, axis=-1); pk = np.max(np.abs(h)) + 1e-9
    e = sosfilt(butter(2, 1500, "hp", fs=FS, output="sos"), np.tanh(surus * h / pk) * pk / surus * 3.0, axis=-1)
    return x + oran * sosfilt(butter(2, 7000, "lp", fs=FS, output="sos"), e, axis=-1)
stems["nylon"] = parlat(stems["nylon"])
_rg = render_events(EV["riff"], P_NYLON, "riff", gain="0.6"); _rs = render_riff_saz()
stems["riff"] = _rg / (np.max(np.abs(_rg)) + 1e-9) + 0.45 * _rs / (np.max(np.abs(_rs)) + 1e-9)      # naylon tel + saz tınısı tek ses gibi
FILTRESIZ = set()
if IMZA:
    del stems["riff"], stems["zil"], stems["yayli"]
    P_STEEL = sf2("FSS-SteelString*.sf2"); VSCO = os.environ["VSCO"]
    _a = IM.gitar(IMZ, P_STEEL, TMP, "imza", FS, S.BPM, N)          # iki ayrı çalış (sağ ve sol): çift kayıt gitar genişliği
    _b = IM.gitar([(b + rng_i.normal(0, 0.009), d, m, int(np.clip(v + rng_i.integers(-7, 8), 1, 127)), k) for b, d, m, v, k in IMZ], P_STEEL, TMP, "imza2", FS, S.BPM, N)
    stems["imza"] = np.stack([_a + 0.3 * _b, 0.3 * _a + _b])
    def _orn(ad): return IM.Ornekleyici(os.path.join(VSCO, ad), FS, os.path.join(TMP, f"kok_{ad}.json"))
    stems["keman"] = KM_I.cal(KEMAN, N, smp, SPB, seed=21) if KM_I is not None else IM.legato(KEMAN, _orn("SViolinVib"), FS, N, smp, SPB)
    _KW = os.environ.get("KANCA_WAV", "")
    if KANCA_STIL == "flut" and _KW:   # 22 Aralık: "yavanlık var, o ses flütte değil": kanca dışarıda çalınır (araclar/kanca_tini.py:
        if _KW == "sessiz": stems["kanca_dis"] = np.zeros((2, N))   # vokal chop, pluck, lo-fi piyano); "sessiz": kancasız altyapı
        else:
            _y, _ = sf.read(_KW, always_2d=True); _y = _y.T
            stems["kanca_dis"] = np.pad(_y, ((0, 0), (0, max(0, N - _y.shape[1]))))[:, :N]
    elif KANCA_STIL == "flut":    # 21 Aralık (7d): kanca iki flütte: vibratolu ve düz (ayrı örnekler, kendi zaman sapması), sağ/sol
        rng_f = np.random.default_rng(76)
        _f1 = IM.legato(KANCA_EV, _orn("FluteSusVib"), FS, N, smp, SPB, giris=0.03, birak=0.35, gecis=0.05)
        _f2 = IM.legato([(b + rng_f.normal(0, 0.01), d, m, v - 6) for b, d, m, v in KANCA_EV], _orn("FluteSusNV"), FS, N, smp, SPB,
                        giris=0.03, birak=0.35, gecis=0.05)
        stems["flut"] = np.stack([_f1 + 0.45 * _f2, 0.45 * _f1 + _f2])
    if KANCA_STIL == "pop":     # 21 Aralık (7c): kanca riff'i naylon gitarda, iki ayrı çalış (sağ/sol)
        _g1 = IM.gitar(KANCA_G, P_NYLON, TMP, "kanca_g1", FS, S.BPM, N)
        _g2 = IM.gitar([(b + rng_k.normal(0, 0.009), d, m, int(np.clip(v + rng_k.integers(-6, 7), 1, 127)), k) for b, d, m, v, k in KANCA_G], P_NYLON, TMP, "kanca_g2", FS, S.BPM, N)
        stems["kanca_g"] = np.stack([_g1 + 0.3 * _g2, 0.3 * _g1 + _g2])
    if KANCA_STIL == "katman" and KM_I is not None:   # 22 Aralık: tek kemancının dört üst üste çalışı (keman.py)
        stems["kanca"] = KM_I.grup(KANCA_EV, N, smp, SPB, kisi=4, seed=30, yayilim=0.7)
    elif KANCA_STIL == "katman":     # 22 Aralık: kanca keman grubunda, iki çalış (sağ/sol, kendi zaman sapması); piyano ve arp yok
        rng_k2 = np.random.default_rng(75)
        _ke = IM.legato(KANCA_EV, _orn("ViolinEnsSusVib"), FS, N, smp, SPB, giris=0.07, birak=0.5, gecis=0.09)
        _ke2 = IM.legato([(b + rng_k2.normal(0, 0.012), d, m, v - 4) for b, d, m, v in KANCA_EV], _orn("ViolinEnsSusVib"), FS, N, smp, SPB,
                         giris=0.07, birak=0.5, gecis=0.09, rr=False)
        stems["kanca"] = np.stack([_ke + 0.35 * _ke2, 0.35 * _ke + _ke2])
    if KANCA_STIL == "orkestra":   # 21 Aralık (7b): "tek başına kemanın çok önde olması ucuz bi hava katmış": kanca katmanlı ve geride.
        # Keman grubu iki ayrı çalış (sağ/sol, kendi zaman sapması), piyano aynı notalarda tını ve atak verir, arp uzun notalarda parıltı.
        rng_k2 = np.random.default_rng(75)
        _ke = IM.legato(KANCA_EV, _orn("ViolinEnsSusVib"), FS, N, smp, SPB, giris=0.09, birak=0.6, gecis=0.1)
        _ke2 = IM.legato([(b + rng_k2.normal(0, 0.012), d, m, v - 4) for b, d, m, v in KANCA_EV], _orn("ViolinEnsSusVib"), FS, N, smp, SPB,
                         giris=0.09, birak=0.6, gecis=0.1, rr=False)
        stems["kanca"] = np.stack([_ke + 0.35 * _ke2, 0.35 * _ke + _ke2])
        stems["kanca_p"] = render_events([(b, min(d, 1.5), m, int(v * 0.72)) for b, d, m, v in KANCA_EV], P_PIANO, "kanca_p")
        stems["kanca_h"] = IM.tek([(b, d, m, int(v * 0.8)) for b, d, m, v in KANCA_EV if d >= 0.75], _orn("Harp"), FS, N, smp, SPB, dogal=True)
    _yay = {t_: IM.tek([(b, d, m, v) for tt, b, d, ms, v in YAY if tt == t_ for m in ms], _orn(o_), FS, N, smp, SPB, birak=0.45)
            for t_, o_ in (("vl", "ViolinEnsSusVib"), ("va", "ViolaEnsSusVib"), ("vc", "CelloEnsSusVib"))}
    stems["yaylilar"] = np.stack([_yay["vl"] + 0.55 * _yay["va"] + 0.8 * _yay["vc"], 0.55 * _yay["vl"] + _yay["va"] + 0.8 * _yay["vc"]])   # kemanlar solda, viyolalar sağda
    stems["arp"] = IM.tek(ARP, _orn("Harp"), FS, N, smp, SPB, dogal=True)
    stems["glock"] = IM.tek(GLOCK, _orn("Glockenspiel"), FS, N, smp, SPB, dogal=True)
    stems["kontrbas"] = IM.tek(KBAS, _orn("ContrabassSusVB"), FS, N, smp, SPB, birak=0.5)
    stems["cello"] = IM.legato(CELLO, _orn("CelloEnsSusVib"), FS, N, smp, SPB, giris=0.25, birak=0.6, gecis=0.15)
    stems["piyano2"] = render_events(EV["piyano2"], P_PIANO, "piyano2")
    stems["shaker"] = render_events(EV["shaker"], P_PERC, "shaker"); stems["tef"] = render_events(EV["tef"], P_PERC, "tef")
    if "zilg" in ST: stems["zilg"] = ST["zilg"]
    _pk = IM.plak(FS, N, np.random.default_rng(72)); _pz = np.zeros(N)            # plak dokusu: giriş ve kapanış
    _i1, _i2 = smp(SEC["acilis"][0]), smp(SEC["ara"][0] + 8); _pz[:_i1] = 1.0; _pz[_i1:_i2] = np.linspace(1, 0, _i2 - _i1)
    _t0, _t1, _t2 = smp(SEC["tag"][0]), smp(SEC["tag"][0] + 8), smp(SEC["tag"][0] + 16)     # kapanışta iki ölçü sonra söner
    _pz[_t0:_t1] = 1.0; _pz[_t1:_t2] = np.linspace(1, 0, _t2 - _t1); stems["plak"] = _pk * _pz
    FILTRESIZ = {"imza", "glock", "plak"}                 # girişin telefon süzgecinden ve kapanış süzgecinden geçmez: imza net kalır

# ---------- Susmalar, sidechain ----------
def mute_env(windows, fade=0.012):
    e = np.ones(N); f = int(fade * FS)
    for a, b in windows:
        i, j = smp(a), smp(b)
        e[i:j] = 0; e[max(i - f, 0):i] *= np.linspace(1, 0, i - max(i - f, 0)); e[j:j + f] *= np.linspace(0, 1, len(e[j:j + f]))
    return e
E_FULL, E_DRUM = mute_env(STOPS_FULL), mute_env(STOPS_FULL + STOPS_DRUM)
DAVUL = ("kick", "snare", "clap", "elcirp", "hat", "bas808")
SERBEST = ("fx", "tel", "plak", "zilg", "calarton")
for k in stems:
    if k in SERBEST: continue
    stems[k] = stems[k] * (E_DRUM if k in DAVUL else E_FULL)
kenv = np.convolve(np.abs(stems["kick"]) > 0.05, np.ones(int(0.01 * FS)), "same") > 0
duck = np.ones(N); idx = np.flatnonzero(np.diff(kenv.astype(int)) == 1)
dl = int(0.24 * FS); dshape = 1 - 0.9 * np.exp(-np.arange(dl) / (0.05 * FS))
for i in idx: duck[i:i + dl] = np.minimum(duck[i:i + dl], dshape[:len(duck[i:i + dl])])
stems["bas808"] *= duck                       # kick anında alt bölge kick'in (hitlerde kick, bastan 19 dB önde; bizde 4-7 dB idi)
for k in ("pad", "pizz", "yayli", "koro", "rhodes", "yaylilar", "keman"):
    if k in stems: stems[k] = stems[k] * (0.8 + 0.2 * duck)
# 18 Aralık (4): gitar vuruşları kick'le aynı ana düşüyor; eşlik kick'ten hemen sonra 1,5–3 dB yüksek ölçüldü (hitlerde 0). Gitar da biraz kısılır.
_dg = np.ones(N); _dlg = int(0.4 * FS); _dsg = 1 - 0.9 * np.exp(-np.arange(_dlg) / (0.09 * FS))      # gitarın kısması daha uzun: tel 0,3 sn'de zaten 4 dB sönüyor
for i in idx: _dg[i:i + _dlg] = np.minimum(_dg[i:i + _dlg], _dsg[:len(_dg[i:i + _dlg])])
for k in ("nylon", "riff"):
    if k in stems: stems[k] = stems[k] * (0.4 + 0.6 * _dg)
if "imza" in stems: stems["imza"] = stems["imza"] * (0.7 + 0.3 * _dg)

# ---------- Kanal işlemleri ----------
def proc(y, board):
    if y.ndim == 1: return board(y.astype(np.float32)[None, :], FS)[0]
    return board(y.astype(np.float32), FS)
CH = {   # zincir, pan, yankı gönderimi
    "kick": (Pedalboard([HighpassFilter(30), Compressor(-10, 3, 5, 80)]), 0.0, 0.0),
    "snare": (Pedalboard([HighpassFilter(120), PeakFilter(4000, -2.0, 1.0), HighShelfFilter(7000, -2.0)]), 0.0, 0.05),
    "clap": (Pedalboard([HighpassFilter(400), PeakFilter(3500, -2.0, 1.0)]), None, 0.07),
    "elcirp": (Pedalboard([HighpassFilter(250), Compressor(-16, 3, 3, 80)]), None, 0.10),
    "hat": (Pedalboard([HighpassFilter(6000), HighShelfFilter(10000, 1.0)]), 0.35, 0.04),
    **({"hat": (Pedalboard([HighpassFilter(2500), PeakFilter(5000, 2.0, 0.8), HighShelfFilter(8000, 3.5)]), 0.35, 0.04)}
       if DAVUL_CANLI and "hat" in _CP else {}),                 # gerçek hi-hat'in gövdesi 3-6 kHz'de: 6 kHz altı kesilmez
    **({"snare": (Pedalboard([HighpassFilter(150), PeakFilter(250, -2.0, 1.0), PeakFilter(3500, 4.0, 0.8), HighShelfFilter(9000, 2.0)]), 0.0, 0.05),
        "kick": (Pedalboard([HighpassFilter(30), PeakFilter(110, -2.5, 0.9), Compressor(-10, 3, 5, 80)]), 0.0, 0.0)}
       if DAVUL_CANLI else {}),   # gerçek setle davul kanalı 2-12 kHz'de hitlerden 5-6 dB koyu, 60-150 Hz'de 3 dB fazlaydı
    "bas808": (Pedalboard([HighpassFilter(28), Compressor(-12, 2, 10, 120)]), 0.0, 0.0),
    "fx": (Pedalboard([HighpassFilter(30)]), 0.0, 0.25),
    "tel": (Pedalboard([HighpassFilter(100), Compressor(-18, 2, 5, 100)]), 0.0, 0.10),
    "calarton": (Pedalboard([HighpassFilter(300)]), 0.0, 0.04),
    "elektro": (Pedalboard([HighpassFilter(170), Chorus(0.7, 0.2, 7.0, 0.0, 0.3), PeakFilter(420, -2.5, 0.9), HighShelfFilter(4500, 1.0), LowpassFilter(9000), Compressor(-20, 2.5, 8, 120)]), None, 0.25),
    "zemin": (Pedalboard([HighpassFilter(90), LowShelfFilter(250, 2.5), PeakFilter(3000, -3.0, 0.8), LowpassFilter(2300), Compressor(-20, 2.5, 10, 150)]), None, 0.22),
    "nylon": (Pedalboard([HighpassFilter(80), LowShelfFilter(220, 2.0), PeakFilter(550, -4.5, 0.8), HighShelfFilter(1300, 6.0), LowpassFilter(9000), Compressor(-18, 3, 10, 120)]), -0.45, 0.16),
    "riff": (Pedalboard([HighpassFilter(200), PeakFilter(2200, 2.0, 1), Compressor(-16, 3, 5, 100), Delay(delay_seconds=SPB * 0.75, feedback=0.2, mix=0.14)]), 0.12, 0.2),
    "saz": (Pedalboard([HighpassFilter(250), PeakFilter(1800, 2.0, 1), Compressor(-16, 3, 5, 100)]), 0.65, 0.22),
    "pad": (Pedalboard([HighpassFilter(120), PeakFilter(380, -2.5, 0.9), PeakFilter(600, -3.0, 0.8), HighShelfFilter(1600, 4.5)]), None, 0.35),
    "pizz": (Pedalboard([HighpassFilter(200), Compressor(-18, 2, 10, 100)]), -0.8, 0.22),
    "yayli": (Pedalboard([HighpassFilter(180), LowpassFilter(9000), Chorus(rate_hz=0.4, depth=0.2, mix=0.4)]), -0.2, 0.35),
    "koro": (Pedalboard([HighpassFilter(220), Chorus(rate_hz=0.3, depth=0.25, mix=0.5)]), 0.2, 0.4),
    "piyano": (Pedalboard([HighpassFilter(70), Compressor(-18, 2, 10, 150)]), -0.1, 0.25),
    "rhodes": (Pedalboard([HighpassFilter(90), PeakFilter(300, -2.0, 0.9), Compressor(-20, 2, 10, 150), Chorus(rate_hz=0.5, depth=0.12, mix=0.35)]), 0.2, 0.22),
    "klarnet": (Pedalboard([HighpassFilter(200), PeakFilter(1500, 1.5, 1), Compressor(-18, 2.5, 10, 120)]), 0.25, 0.3),
    "zil": (Pedalboard([HighpassFilter(400), Delay(delay_seconds=SPB * 0.75, feedback=0.25, mix=0.25)]), -0.4, 0.25),
    # 21 Aralık (5), IMZA: imza gitarı (çift kayıt, kendi gecikmesi), keman, yaylı grubu, arp, glockenspiel, plak dokusu
    "imza": (Pedalboard([HighpassFilter(140), PeakFilter(260, -2.5, 0.8), PeakFilter(2800, 2.0, 0.9), HighShelfFilter(8000, 1.5), Compressor(-18, 3, 5, 120), Delay(delay_seconds=SPB * 0.75, feedback=0.22, mix=0.12)]), None, 0.22),
    "keman": (Pedalboard([HighpassFilter(250), PeakFilter(1100, -1.5, 1.0), HighShelfFilter(7000, -1.0), Compressor(-20, 2, 20, 200)]), 0.25, 0.4),
    "kanca": (Pedalboard([HighpassFilter(220), PeakFilter(400, -2.0, 0.8), HighShelfFilter(6500, -2.0), Compressor(-22, 2, 30, 250)]), None, 0.5),
    "kanca_p": (Pedalboard([HighpassFilter(200), PeakFilter(2500, 1.0, 1.0), Compressor(-18, 2, 10, 150), Delay(delay_seconds=SPB * 0.75, feedback=0.2, mix=0.12)]), 0.1, 0.4),
    "kanca_h": (Pedalboard([HighpassFilter(300)]), -0.3, 0.45),
    "kanca_dis": (Pedalboard([HighpassFilter(100)]), None, float(os.environ.get("KANCA_YANKI", "0.2"))),
    "flut": (Pedalboard([HighpassFilter(250), PeakFilter(900, -1.5, 1.0), PeakFilter(4500, 1.0, 1.0), Compressor(-22, 2.5, 10, 150), Delay(delay_seconds=SPB * 0.75, feedback=0.22, mix=0.14)]), None, 0.35),
    "kanca_g": (Pedalboard([HighpassFilter(110), PeakFilter(250, -2.0, 0.8), PeakFilter(3000, 1.5, 1.0), LowpassFilter(9000), Compressor(-20, 3, 5, 120), Delay(delay_seconds=SPB * 0.75, feedback=0.18, mix=0.1)]), None, 0.25),
    "yaylilar": (Pedalboard([HighpassFilter(110), PeakFilter(400, -2.0, 0.8), Compressor(-22, 2, 30, 250)]), None, 0.35),
    "arp": (Pedalboard([HighpassFilter(150)]), -0.35, 0.3),
    "glock": (Pedalboard([HighpassFilter(500), Delay(delay_seconds=SPB * 0.75, feedback=0.25, mix=0.2)]), 0.4, 0.3),
    "plak": (Pedalboard([HighpassFilter(800)]), 0.0, 0.0),
    "kontrbas": (Pedalboard([HighpassFilter(35), LowpassFilter(4000), Compressor(-20, 2, 20, 200)]), 0.0, 0.15),
    "cello": (Pedalboard([HighpassFilter(80), PeakFilter(300, -2.0, 0.8), Compressor(-20, 2, 20, 200)]), 0.2, 0.35),
    "piyano2": (Pedalboard([HighpassFilter(180), PeakFilter(3000, 1.5, 1.0), Compressor(-18, 2, 10, 150)]), 0.15, 0.3),
    "shaker": (Pedalboard([HighpassFilter(2000)]), 0.5, 0.1),
    "tef": (Pedalboard([HighpassFilter(1500)]), -0.45, 0.12),
    "zilg": (Pedalboard([HighpassFilter(300)]), -0.15, 0.15),
}
# 18 Aralık (3): hitlerde davul altyapının baskın kanalı (toplamın 1,8 LU altı; bas 6,0, eşlik 7,8 altı). Bizde davul 4-8 LU altta, bas en üstteydi.
# Davul artık tepe değerine göre ayarlanır (TEPE, dB): kısa bir vuruşun LUFS'u düşük çıkar; LUFS'a göre açınca kick'in tepesi +13 dB'ye
# çıkıyor, son kattaki sınırlayıcı her vuruşta bütün miksi eziyordu (davul yükselmiyor, eşlik pompalıyordu).
# 18 Aralık (4): ana çıkıştaki sınırlayıcı kalkınca davulun gerçek yeri göründü: toplamın 0…+1 LU üstü (hitlerde 1,8 altı). Hepsi 2 dB indi.
TEPE = {"kick": 4.2, "snare": 3.2, "clap": -3.0, "elcirp": 0.5, "hat": -9.9}
if DAVUL_CANLI and "hat" in _CP: TEPE["hat"] = -4.5          # gerçek hi-hat ve trampetin tepe/ortalaması yüksek: aynı tepede daha sessiz;
if DAVUL_CANLI and "snare" in _CP: TEPE["snare"] = 4.5        # davul kanalında 2-6 kHz payı -22,5 dB'di (hitlerde ortanca -16,5); 6,2 davul kırpıcısına takıldı
# (kanal kanal çözüm, nakarat 1: kick altı -5 dB, hi-hat +6 dB ile bantlar hitlerin ortancasına ±1 dB oturuyor; 2-6 kHz -19 → trampet EQ'su)
LEVEL = {"bas808": -21.0, "fx": -26.0, "tel": -25.0, "calarton": -27.0, "zemin": float(os.environ.get("ZEMIN_DB", "-25.0")), "elektro": float(os.environ.get("ELEKTRO_DB", "-24.0")),
         "nylon": -21.0, "saz": -23.5, "pad": -24.5, "pizz": -24.5, "yayli": -27.0, "koro": -27.0,
         "piyano": -21.0, "klarnet": -21.5, "zil": -27.5, "riff": -22.0, "rhodes": -23.0,
         "imza": -21.0, "keman": -27.0, "yaylilar": -25.5, "arp": -27.0, "glock": -29.0, "plak": -40.0,
         "kontrbas": -27.0, "cello": -29.0, "piyano2": -30.0, "shaker": -34.0, "tef": -34.0, "zilg": -28.0, "kanca": -24.5, "kanca_p": -29.0, "kanca_h": -32.0, "kanca_g": -21.0, "flut": -22.0, "kanca_dis": float(os.environ.get("KANCA_DB", "-22"))}
if KANCA: LEVEL["imza"] = -24.0
if KANCA_STIL == "katman": LEVEL["kanca"] = -22.5          # 22 Aralık: kemanlar kancayı flütün düzeyinde çalar                     # 21 Aralık (7): "gitar baskın, irite edici"
for _k in list(TEPE):
    if os.environ.get("TEPE_" + _k): TEPE[_k] = float(os.environ["TEPE_" + _k])
for _k in list(LEVEL):                       # deneme sırasında tek tek oynatmak için: SEV_kick=-9 gibi
    if os.environ.get("SEV_" + _k): LEVEL[_k] = float(os.environ["SEV_" + _k])
# bölüm dinamiği (dB, kompresörden sonra)
DYN = {
    "bas808": {"verse1": -3.0, "verse2": -3.0, "bridge": -4.0, "tag": -3.0},
    "kick": {"verse1": -3.5, "verse2": -4.5, "tag": -2.0},
    "snare": {"verse1": -3.0, "verse2": -3.0},
    "clap": {"verse1": -3.0, "verse2": -3.0}, "elcirp": {"verse1": -3.0, "verse2": -3.0},
    "pad": {"intro": -2.0, "acilis": -2.0, "ara": -2.0, "verse1": -4.0, "verse2": -4.0, "chorus1": 0.0, "chorus2": 0.0, "chorus3": 0.0},
    "nylon": {"verse1": -2.5, "verse2": -2.0, "chorus1": 1.0, "chorus2": 0.5, "chorus3": -2.5},
    "pizz": {"chorus2": 0.0, "chorus3": -3.5},
    "yayli": {"chorus3": -5.5}, "saz": {"chorus3": -3.5},
    "imza": {"intro": 2.5, "ara": 0.0, "post1": -1.0, "post2": 0.0, "tag": 1.0},
    "yaylilar": {"pre1": -3.0, "pre2": -3.0, "chorus1": -3.0, "post1": -2.0, "chorus2": 0.0, "post2": 0.0, "bridge": 0.0, "chorus3": 1.0},
    "keman": {"bridge": -2.0, "chorus2": 0.0, "post2": 0.5, "chorus3": 1.0},
}
if IMZA: DYN["rhodes"] = {"intro": -4.0}                 # girişte imza gitarı öne
if KANCA: DYN["rhodes"] = {"intro": -6.0, "ara": -3.0}; DYN["nylon"]["intro"] = -3.0; DYN["nylon"]["ara"] = -3.0
if KANCA_STIL in ("flut", "katman"):                     # yaylılar şarkının içinde duyulur; açılışta naylon geri
    DYN["yaylilar"].update({"intro": -2.0, "acilis": 0.0, "ara": 0.0, "pre1": 0.0, "pre2": 0.0, "chorus1": 0.0, "post1": 0.0}); DYN["nylon"]["acilis"] = -3.0
if ELEKTRO_YER: DYN["elektro"] = {"acilis": -2.0, "chorus1": -4.0, "chorus2": -4.0, "chorus3": -4.0}   # "Utanmasam" girerken bir tık geri; nakaratta sesin arkasında
if GIRIS_ZEMIN or GIRIS_ELEKTRO: DYN.setdefault("kanca", {})["intro"] = -1.5           # kemanlar zeminin üstünde biraz geride
if KANCA_STIL in ("pop", "flut", "katman"):               # girişte davul kıtadakinden hafif
    for _k, _v in (("kick", -3.0), ("snare", -3.0), ("clap", -3.0), ("hat", -2.0), ("bas808", -3.0)): DYN.setdefault(_k, {})["intro"] = _v     # 21 Aralık (7): girişte keman kancası öne
def dyn_env(table, ramp=0.06):
    e = np.ones(N)
    for name, db in table.items():
        if name not in SEC: continue
        b0, n = SEC[name][0], SEC[name][1]; e[smp(b0):smp(b0 + 4 * n)] = 10 ** (db / 20)
    k = int(ramp * FS); return np.convolve(e, np.ones(k) / k, "same")
# 18 Aralık (3): eşlik kanalında yan/orta hitlerde -2,2 dB (-5,0…-0,5), bizde +1,3…+3,6 çıktı (fazla geniş): açma kaldırıldı, pad daraltıldı
GENIS = {"pad": 1.0, "yayli": 1.4, "koro": 1.4, "pizz": 1.2}
def pan2(y, pan): return np.stack([y * np.sqrt(0.5 - pan / 2) * 1.414, y * np.sqrt(0.5 + pan / 2) * 1.414])
meter = pyln.Meter(FS)
IR_ODA = oda.ir_uret(os.path.join(TMP, "ir_oda_kisa.wav"), rt60=1.1)                  # 18 Aralık (2): yankı kısaldı ve azaldı
IR_PLAKA = oda.ir_uret(os.path.join(TMP, "ir_plaka_kisa.wav"), rt60=1.4, on_gecikme_ms=28, parlaklik=0.85, erken=False)
rev = Pedalboard([HighpassFilter(250), Convolution(IR_ODA, mix=1.0)])
def wet_at(wet, dry, lu):
    lw, ld = meter.integrated_loudness(wet.T), meter.integrated_loudness(dry.T)
    return wet * 10 ** ((ld - lu - lw) / 20) if np.isfinite(lw) and np.isfinite(ld) else wet

bus = np.zeros((2, N)); send = np.zeros((2, N)); bus_f = np.zeros((2, N)); send_f = np.zeros((2, N)); grup = {"drums": np.zeros((2, N)), "bass": np.zeros((2, N)), "other": np.zeros((2, N))}
SUS_Z = np.ones(N)                                   # davul ve 808 duruşları: 6 ms'de kapanır, 2 ms'de açılır
for _a, _b in SUS:
    i0_, i1_ = smp(_a), smp(_b); k0_, k1_ = int(0.006 * FS), int(0.002 * FS)
    SUS_Z[i0_:i1_] = 0.0; SUS_Z[i0_ - k0_:i0_] = np.minimum(SUS_Z[i0_ - k0_:i0_], np.linspace(1, 0, k0_)); SUS_Z[i1_ - k1_:i1_] = np.linspace(0, 1, k1_)
# 23 Aralık: "müziği birazcık sadeleştirsek, akustikleştirsek". SADE="elektro:-99,fx:-99,bas808:-6": kanal başına ek kazanç (dB);
# kanal yine üretilir (rastgele sayı sırası değişmez), yalnız veriyoluna kısık girer. SADE_NYLON_ALT=1: nakaratta naylonun bas telleri kısılmaz
SADE = {q.split(":")[0].strip(): float(q.split(":")[1]) for q in os.environ.get("SADE", "").split(",") if ":" in q}
DAVUL_KIRP = float(os.environ.get("DAVUL_KIRP", "3.0"))   # davul veriyolunda yumuşak kırpma (dB): tepe/ortalama hitlerde 17,3 (15,3–17,8), bizde 19–21
for k, y in stems.items():
    board, pan, rs = CH[k]
    y = proc(y, board)
    if k in DYN: y = y * dyn_env(DYN[k])
    if GIRIS_KEYIF and k in ("kick", "snare", "clap", "hat", "elcirp", "bas808"):   # girişte vuruş baştan var ama yükselerek gelir
        _ge = np.ones(N); _gd = [float(x) for x in os.environ.get("KEYIF_DB", "-8,-7,-5,-2").split(",")]
        for _i, _d in enumerate(_gd): _ge[smp(SEC["intro"][0] + 4 * _i):smp(SEC["intro"][0] + 4 * _i + 4)] = 10 ** (_d / 20)
        _ge = np.convolve(_ge, np.ones(int(0.03 * FS)) / int(0.03 * FS), "same"); _ge[:int(0.03 * FS)] = _ge[int(0.03 * FS)]
        y = y * _ge
    if k == "nylon" and os.environ.get("SADE_NYLON_ALT") != "1":   # 18 Aralık (4): nakaratta parmak kalıbının bas telleri 808'le aynı yere yığılıyordu
        _lo = sosfiltfilt(butter(2, 250, "lp", fs=FS, output="sos"), y, axis=-1)   # (eşliğin 250 Hz altı payı 0,50; hitlerde 0,24, çeyrekler 0,16–0,39)
        y = (y - _lo) + _lo * dyn_env({q: -6.0 for q in ("chorus1", "chorus2", "post1", "post2")})   # son nakaratta kalır: orada eşliğin altı zaten ince (0,06–0,13)
    if k in TEPE:                                    # davul: tepeye göre; kick'te önce yumuşak kırpma
        y = y / (np.max(np.abs(y)) + 1e-9)
        if k == "kick": y = np.tanh(y / 0.55) * 0.55      # trampet ve alkış kırpılmaz: kırpınca ilk çıtırtı ezilip kuyruk uzun ölçülüyordu
        gain = 10 ** (TEPE[k] / 20) / (np.max(np.abs(y)) + 1e-9)
    else:
        l = meter.integrated_loudness(y.T if y.ndim == 2 else y)
        gain = 10 ** ((LEVEL[k] - l) / 20) if np.isfinite(l) else 1.0
    st = y * gain if y.ndim == 2 else pan2(y * gain, pan)
    if k in SADE:                                    # SADE_BAS=<bölüm>: sadeleştirme o bölümden başlar (öncesi aynı kalır), 0,5 sn geçiş
        _sg = 0.0 if SADE[k] <= -90 else 10 ** (SADE[k] / 20); _sb = os.environ.get("SADE_BAS")
        if _sb in SEC:
            _se = np.ones(N); _si = smp(SEC[_sb][0]); _sr = int(0.5 * FS); _se[_si:] = _sg; _se[_si - _sr:_si] = np.linspace(1, _sg, _sr); st = st * _se[None, :]
        else: st = st * _sg
    if k in GENIS:                                   # eşlikte yan sinyali aç (hitlerde yan/orta -10,3 dB; mono kaybı payımız vardı)
        m_, s_ = (st[0] + st[1]) / 2, (st[0] - st[1]) / 2 * GENIS[k]; st = np.stack([m_ + s_, m_ - s_])
    g_ = "drums" if k in ("kick", "snare", "clap", "elcirp", "hat") else "bass" if k == "bas808" else "other"
    if g_ != "other": st = st * SUS_Z[None, :]
    if k in FILTRESIZ: bus_f += st; send_f += st * rs; grup[g_] += st
    else:
        if g_ != "drums": bus += st
        send += st * rs; grup[g_] += st
    if os.environ.get("KANAL"): grup["k_" + k] = st
if DAVUL_KIRP > 0:                                   # tepeyi keser, ortalamaya dokunmaz: denge aynı kalır, davul daha sıkı duyulur
    d_ = grup["drums"]; c_ = np.abs(d_).max() * 10 ** (-DAVUL_KIRP / 20); z_ = 0.6 * c_; a_ = np.abs(d_)
    grup["drums"] = np.sign(d_) * np.where(a_ <= z_, a_, z_ + (c_ - z_) * np.tanh((a_ - z_) / (c_ - z_)))
bus += grup["drums"] * 10 ** (float(os.environ.get("DAVUL_DB", "0")) / 20)   # DAVUL_DB: davul grubuna ek kazanç (dB); hit kanal ölçüsünde davul payı -4,6 (çeyrekler -6,5…-4,1)
bus += wet_at(rev(send.astype(np.float32), FS), bus, 14)        # 10 LU'da "reverb çok fazla" geldi

# Açılış süzgeci (telefon hoparlöründen çalıyor gibi) ve kapanışta kapanan süzgeç; köprü sonunda teyp durması
i0, i1 = 0, smp(SEC["verse1"][0])
# 19 Aralık: "girişte müziksiz / sert" geri bildirimi; INTRO_LP / INTRO_HP ile süzgeç açılabilir (eski: 1000 / 250 Hz)
lp = sosfilt(butter(2, float(os.environ.get("INTRO_LP", "1000")), "lp", fs=FS, output="sos"), bus[:, i0:i1], axis=-1)
lp = sosfilt(butter(1, float(os.environ.get("INTRO_HP", "250")), "hp", fs=FS, output="sos"), lp, axis=-1)
_ac = i1 - smp(SEC["ara"][0]) if "ara" in SEC else int(0.25 * FS)     # ara varsa süzgeç ara boyunca açılır
x = np.clip((np.arange(i1 - i0) - (i1 - i0 - _ac)) / _ac, 0, 1) ** (2 if "ara" in SEC else 1)       # yoksa son 0,25 sn'de
if not IMZA: bus[:, i0:i1] = lp * (1 - x) + bus[:, i0:i1] * x      # IMZA: "girişte sönük" geri bildirimi; telefon süzgeci yok
if KANCA_STIL == "orkestra":   # 21 Aralık (7b): katmanlı kanca geride kalınca giriş açılıştan 9 dB alçaktı: giriş +2,5 dB, açılışa 0,4 sn'de iner
    _ia, _r = smp(SEC["acilis"][0]), int(0.4 * FS); _g = np.full(_ia, 10 ** (2.5 / 20)); _g[-_r:] = np.linspace(10 ** (2.5 / 20), 1.0, _r)
    bus[:, :_ia] *= _g[None, :]
t0, t1 = smp(SEC["tag"][0]), smp(SEC["tag"][0] + 8); blk = 1024; zi = np.zeros((1, 2, 2))
for k in range(t0, N, blk):                    # süzgeç durumu bloktan bloğa taşınır (tık olmasın)
    fc = 12000 * (500 / 12000) ** (min(k - t0, t1 - t0) / (t1 - t0))
    bus[:, k:k + blk], zi = sosfilt(butter(2, fc, "lp", fs=FS, output="sos"), bus[:, k:k + blk], axis=-1, zi=zi)
j1 = smp(BRIDGE_DUR); j0 = j1 - int(0.7 * FS)
for c in range(2): bus[c, j0:j1] = SS.bant_durdur(bus[c, j0:j1], FS, 0.7)
if FILTRESIZ: bus += bus_f + wet_at(rev(send_f.astype(np.float32), FS), bus_f, 14)     # imza katmanları süzgeçlerden sonra

def limit(x, lufs=None, tavan_db=-1.0):
    """Yumuşak kırpma (4 kat örneklemede): tepeyi anında keser, sınırlayıcı gibi arkasından miksi kısmaz (pompalamaz)."""
    u = resample_poly(x.astype(np.float64), 4, 1, axis=-1)
    c = 10 ** (tavan_db / 20); diz = 0.7 * c; a = np.abs(u)
    u = np.sign(u) * np.where(a <= diz, a, diz + (c - diz) * np.tanh((a - diz) / (c - diz)))
    y = np.clip(resample_poly(u, 1, 4, axis=-1), -1.0, 1.0).astype(np.float32)
    if lufs is not None:
        l = meter.integrated_loudness(y.T)
        if l > lufs: y = y * 10 ** ((lufs - l) / 20)
    return y
master = Pedalboard([LowShelfFilter(80, 1.0), HighShelfFilter(6000, 1.0)])   # kompresör yok: kick'e tepki verip miksi pompalıyordu
inst = master(bus.astype(np.float32), FS)
l = meter.integrated_loudness(inst.T); alt = limit(inst * 10 ** ((-12 - l) / 20), -12)
sf.write(os.path.join(TMP, f"hype_altyapi_ton{TON:+d}.wav"), alt[:, :END].T, FS)
if os.environ.get("KANAL"):
    d = os.path.join(TMP, "hype_kanal"); os.makedirs(d, exist_ok=True)
    for k, y in grup.items(): sf.write(os.path.join(d, k + ".wav"), y[:, :END].T.astype(np.float32), FS, subtype="FLOAT")   # k_<kanal>: tek tek; kayan nokta (16 bit yazınca 0 dB üstü kırpılıyordu)
print("altyapı:", os.path.join(TMP, f"hype_altyapi_ton{TON:+d}.wav"))
if "VOKAL" not in os.environ: sys.exit(0)
ON = "hype_" + (f"ton{TON:+d}" if TON else "orijinal")

# ---------- Vokal ----------
v, vfs = sf.read(os.path.join(TMP, os.environ["VOKAL"])); v = resample_poly(v, FS, vfs)
v = np.pad(v, (0, max(0, N - len(v))))[:N].astype(np.float64)
v_ham = v.copy()
vchain = Pedalboard([HighpassFilter(100), LowShelfFilter(250, -5.5), Compressor(-24, 4, 2, 50), Compressor(-18, 2.5, 20, 200),
                     PeakFilter(1400, 2.0, 0.8), PeakFilter(3000, 1.0, 0.9), HighShelfFilter(9000, 1.5)])
v = studyo.surucu(v.astype(np.float32), FS)
v = vchain(v[None, :].astype(np.float32), FS)[0]
v = studyo.doygunluk(v, FS)
VDYN = {"acilis": -1.5, "verse1": -2.5, "pre1": -0.5, "chorus1": 0.5, "verse2": -2.0, "pre2": -0.5, "chorus2": 0.5, "bridge": -2.5, "chorus3": 1.0, "tag": -2.0}
v = v * dyn_env(VDYN)[:len(v)]
# "Adın ekranda, bakıyorum": telefondan duyulur (dar bant, hafif bozulma); "şu tuşa" yine çıplak ve yakın
tel = Pedalboard([HighpassFilter(500), LowpassFilter(3200), Distortion(10), PeakFilter(1500, 4.0, 1.0)])(v[None, :].astype(np.float32), FS)[0]
for name in ("pre1", "pre2"):
    ns = satir(name, "P1")
    if not ns: continue
    a, b = smp(ns[0][0]) - int(0.05 * FS), smp(ns[-1][0] + ns[-1][1]) + int(0.25 * FS)
    seg_t = tel[a:b]; lt, lv_ = meter.integrated_loudness(seg_t), meter.integrated_loudness(v[a:b])
    if np.isfinite(lt) and np.isfinite(lv_): seg_t = seg_t * 10 ** ((lv_ - lt) / 20)
    k = int(0.03 * FS); w = np.ones(b - a); w[:k] = np.linspace(0, 1, k); w[-k:] = np.linspace(1, 0, k)
    v[a:b] = v[a:b] * (1 - 0.8 * w) + seg_t * 0.8 * w
vst = np.stack([v, v])
YANKI_LU = float(os.environ.get("YANKI_LU", "15"))     # 18 Aralık (2): "reverb çok fazla"; ölçüm studyo.yanki'de
vox = vst + studyo.yanki(vst, FS, SPB, IR_PLAKA, YANKI_LU)   # sürekli gecikme kapalı
CIFT_LU = float(os.environ.get("CIFT_LU", "9"))
if CIFT_LU < 60: vox = vox + wet_at(studyo.cift(v, FS, studyo.cift_araliklari(Z)), vst, CIFT_LU)
vox = vox + wet_at(studyo.atislar(vst, FS, SPB, studyo.son_heceler(Z)), vst, 18)   # satır sonu atışları (eskiden 12 LU)

# Son nakarat: üçlü armoni (WORLD ile perde kaydırma; formant yerinde kalır), iki yana açılmış iki kopya
OLCEK = [0, 2, 3, 5, 7, 8, 10]                     # Sol minör dereceleri (Sol'den), F# yeden
def ucluk(m, ch):
    r = (m - TON - 7) % 12
    if r == 11: return 3
    if r not in OLCEK: return 3
    i = OLCEK.index(r); h = OLCEK[(i + 2) % 7] + (12 if i + 2 >= 7 else 0); s = h - r
    if ch in ("D7", "D") and (r + s) % 12 == 10: s += 1           # D7 altında Fa değil Fa diyez
    return s
def armoni(sec):
    a, b = smp(SEC[sec][0]) - int(0.2 * FS), smp(SEC[sec][0] + 4 * SEC[sec][1])
    x = np.ascontiguousarray(v_ham[a:b]); fp = 5.0
    f0, t = pw.dio(x, FS, frame_period=fp); f0 = pw.stonemask(x, f0, t, FS)
    sp = pw.cheaptrick(x, f0, t, FS); ap = pw.d4c(x, f0, t, FS)
    oran = np.ones(len(f0)); notalar = []
    for key in SEC[sec][3]: notalar += satir(sec, key)
    for nb, nd, m in notalar:
        s0 = nb * SPB - a / FS; s1 = (nb + nd) * SPB - a / FS + 0.12
        i0, i1 = int(s0 * 1000 / fp), int(s1 * 1000 / fp)
        oran[max(0, i0):max(0, i1)] = 2 ** (ucluk(m, akor_at(nb + 0.01)) / 12)
    y = pw.synthesize(f0 * oran, sp, ap, FS, fp)[:b - a]
    out = np.zeros(N); out[a:a + len(y)] = y; return out
if os.environ.get("ARMONI", "1") == "1":
    h = armoni("chorus3")
    h = vchain(h[None, :].astype(np.float32), FS)[0]
    d = int(0.014 * FS); hst = np.stack([h, np.concatenate([np.zeros(d), h[:-d]])]) * np.array([[1.0], [0.85]])
    hst = Pedalboard([HighpassFilter(250), LowpassFilter(8000)])(hst.astype(np.float32), FS)
    vox = vox + wet_at(hst, vst, 9)

OYUK_DB = float(os.environ.get("OYUK_DB", "3"))
inst = studyo.oyuk(inst, v, FS, OYUK_DB)
def finish(mix, path, lufs=-12.0):
    l = meter.integrated_loudness(mix.T); mix = mix * 10 ** ((lufs - l) / 20)
    lim = limit(mix)[:, :END]; l2 = meter.integrated_loudness(lim.T)
    extra = 10 ** (min(0.0, lufs - l2) / 20); mix = lim * extra
    wav = os.path.join(TMP, os.path.basename(path).replace(".mp3", ".wav")); sf.write(wav, mix.T, FS)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-b:a", "192k", path], check=True)
    return 10 ** ((lufs - l) / 20), extra
out = os.path.join(SONG_DIR, "onizleme"); os.makedirs(out, exist_ok=True)
li, lv = meter.integrated_loudness(inst.T), meter.integrated_loudness(vox.T)
VOKAL_DB = float(os.environ.get("VOKAL_DB", "2.5"))
g, extra = finish(inst + vox * 10 ** ((li + VOKAL_DB - lv) / 20), os.path.join(out, ON + "_rehber_vokal.mp3"))
alt = limit(inst * g)[:, :END] * extra
wav = os.path.join(TMP, ON + "_altyapi.wav"); sf.write(wav, alt.T, FS)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-b:a", "192k", os.path.join(out, ON + "_altyapi.mp3")], check=True)
print("tamam:", out, ON)
