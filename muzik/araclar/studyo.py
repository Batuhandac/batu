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
"""
import numpy as np
import pyloudnorm as pyln
from pedalboard import Pedalboard, HighpassFilter, LowpassFilter, LowShelfFilter, Distortion, Delay, PitchShift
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

def surucu(x, fs, guc=0.7, sinir=6.0):
    """Vokal sürme: 25 ms adımlarla 300 ms'lik seviye; sesin olduğu yerde (en yüksek %1'in 30 dB altına kadar)
    ortancaya doğru 'guc' oranında çekilir, en çok ±sinir dB."""
    hop = int(0.025 * fs); n = len(x) // hop
    e = (x[:n * hop].astype(np.float64) ** 2).reshape(n, hop).mean(1)
    lv = 10 * np.log10(np.convolve(e, np.ones(12) / 12, "same") + 1e-12)
    akt = lv > np.percentile(lv, 99) - 30
    g = np.where(akt, np.clip((np.median(lv[akt]) - lv) * guc, -sinir, sinir), 0.0)
    g = np.convolve(g, np.ones(4) / 4, "same")
    return (x * 10 ** (np.interp(np.arange(len(x)), np.arange(n) * hop + hop / 2, g) / 20)).astype(np.float32)

def doygunluk(v, fs, lu=14):
    """Paralel doygunluk: 400 Hz-5 kHz arası hafif bozulma, kuru sesin 'lu' LU altına eklenir."""
    sat = Pedalboard([HighpassFilter(400), Distortion(drive_db=14), LowpassFilter(5000)])(v[None, :].astype(np.float32), fs)[0]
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

def atislar(vst, fs, spb, araliklar):
    """Satır sonu yankı atışları: solda noktalı sekizlik, sağda dörtlük; ölçeklenmemiş (2, n)."""
    at = (vst * pencere(araliklar, vst.shape[1], fs, 0.02)[None, :]).astype(np.float32)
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
