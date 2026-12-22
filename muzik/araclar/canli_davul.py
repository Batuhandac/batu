"""Gerçek davul setinden (MuldjordKit, FreePats sürümü, CC-BY 4.0) vuruş seçici.

22 Aralık: kullanıcı "davul çok yapay duruyo" dedi. Ses etiketleyici bizim davul kanalımıza 0,25–0,34 "davul makinesi"
diyordu; 20 Türk hitinin (BLOK3, Çakal, Poizi, Emir Can …) davul kanallarında ortanca 0,06, en yüksek 0,21. Bu modül
kaydedilmiş bir setin her parçasından, vuruş gücüne göre katman seçer ve aynı güçteki komşu kayıtlar arasında dönüşümlü
çalar (aynı örnek iki kez üst üste gelmez: "makineli tüfek" etkisi olmaz).

Örnekler depoya konmaz (LISANSLAR.md); yol DAVUL_CANLI ortam değişkeniyle verilir.
"""
import os, re, glob
import numpy as np, soundfile as sf
from scipy.signal import resample_poly


class Set:
    def __init__(self, klasor, fs=44100, seed=5):
        self.fs = fs; self.rng = np.random.default_rng(seed); self.k = {}; self.son = {}
        self.kok = glob.glob(os.path.join(klasor, "**", "samples"), recursive=True)[0]

    def _yukle(self, parca):
        if parca not in self.k:
            fs_ = sorted(glob.glob(os.path.join(self.kok, parca, "*.flac")), key=lambda f: int(re.match(r"(\d+)", os.path.basename(f)).group(1)))
            out = []
            for f in fs_:
                y, r = sf.read(f, always_2d=True); y = y.T
                if r != self.fs: y = resample_poly(y, self.fs, r, axis=-1)
                out.append(y.astype(np.float32))
            pk = np.array([np.abs(y).max() for y in out])
            self.k[parca] = (out, pk)
        return self.k[parca]

    def vurus(self, parca, guc, sure=None, kuyruk_ms=None):
        """guc 0..1 (kaydın en yumuşağından en sertine). Stereo dizi döner, tepe değeri kaydın kendi gücünü korur."""
        out, pk = self._yukle(parca); n = len(out)
        i0 = int(np.clip(round(guc * (n - 1)), 0, n - 1))
        aday = [j for j in range(max(0, i0 - 2), min(n, i0 + 3)) if j != self.son.get(parca)]
        j = int(self.rng.choice(aday)); self.son[parca] = j
        y = out[j].copy()
        if sure: y = y[:, :int(sure * self.fs)]
        if kuyruk_ms:
            t = np.arange(y.shape[1]) / self.fs; tp = np.argmax(np.abs(y).max(0)) / self.fs + 0.01
            y = y * np.where(t > tp, np.exp(-(t - tp) / (kuyruk_ms / 1000)), 1.0)[None, :]
        r = min(int(0.006 * self.fs), y.shape[1]); y[:, -r:] *= np.linspace(1, 0, r)[None, :]
        return y / (pk.max() + 1e-9)
