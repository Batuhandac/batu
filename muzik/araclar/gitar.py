"""Akustik gitar çalış motoru: gerçek akor tutuşları, tel başına tek nota, ritim kalıpları.

Neden: örnekle çalınan gitarı "klavyeyle basılmış akor" gibi değil, gitarist gibi duyurmak için
  - her akor gitardaki gerçek tutuşuyla çalınır (hangi telde hangi nota);
  - bir telde yeni nota başlayınca o teldeki eski nota susar (gerçek gitar böyle);
  - aşağı vuruş kalın telden ince tele, yukarı vuruş ince telden kalına, aralarında 6-25 ms yayılma;
  - yukarı vuruşlar daha hafif ve sadece üst 3-4 tel; vuruşlar ve zaman hafifçe insanlaştırılır;
  - "chuck" (tok, susturulmuş vuruş): sağ el avucuyla teller susturulurken vurulan perküsif ses.
Kullanım: import gitar as G; ev = G.calis(bolumler, kalip="pop", ...) -> [(vuruş, süre, nota, hız)]
"""
import numpy as np

# Standart akort, 6. telden 1. tele: E2 A2 D3 G3 B3 E4
ACIK = [40, 45, 50, 55, 59, 64]
# Perde numaraları, 6. telden 1. tele (None = çalınmaz)
TUTUS = {
    "Dm": [None, None, 0, 2, 3, 1],
    "D":  [None, None, 0, 2, 3, 2],
    "C":  [None, 3, 2, 0, 1, 0],
    "Bb": [None, 1, 3, 3, 3, 1],
    "A":  [None, 0, 2, 2, 2, 0],
    "A7": [None, 0, 2, 0, 2, 0],
    "Am": [None, 0, 2, 2, 1, 0],
    "Gm": [3, 5, 5, 3, 3, 3],
    "G":  [3, 2, 0, 0, 0, 3],
    "F":  [1, 3, 3, 2, 1, 1],
    "E":  [0, 2, 2, 1, 0, 0],
    "Em": [0, 2, 2, 0, 0, 0],
    "Dsus2": [None, None, 0, 2, 3, 0],
    "Bbmaj7": [None, 1, 3, 2, 3, 1],
    "Asus4": [None, 0, 2, 2, 3, 0],
    "Bm7":  [None, 2, 0, 2, 0, 2],
    "B7":   [None, 2, 1, 2, 0, 2],
    "Cmaj7": [None, 3, 2, 0, 0, 0],
    "Fmaj7": [None, None, 3, 2, 1, 0],
}

def notalar(akor, kapo=0):
    """[(tel 0-5, midi)] kalın telden inceye."""
    return [(s, ACIK[s] + f + kapo) for s, f in enumerate(TUTUS[akor]) if f is not None]

class Gitar:
    def __init__(self, seed=1, kapo=0, zaman_ms=8, spb=0.5):
        self.rng = np.random.default_rng(seed); self.kapo = kapo
        self.zj = zaman_ms / 1000 / spb      # ms -> vuruş
        self.spb = spb
        self.ev = []                          # [tel, başlangıç, bitiş, nota, hız]
        self.acik = [None] * 6                # her telde çalan olayın indeksi
        self.chucks = []                      # (vuruş, hız)

    def _nota(self, tel, b, d, m, v):
        i = self.acik[tel]
        if i is not None and self.ev[i][2] > b - 0.005:
            self.ev[i][2] = max(self.ev[i][1] + 0.02, b - 0.01)   # aynı teldeki önceki nota susar
        self.ev.append([tel, b, b + d, m, int(np.clip(v, 1, 127))]); self.acik[tel] = len(self.ev) - 1

    def vurus(self, b, akor, yon="D", v=80, d=2.0, teller=None, yayilma_ms=None):
        """Tek bir tarama. yon D: kalından inceye, U: inceden kalına."""
        ns = notalar(akor, self.kapo)
        if teller == "ust": ns = ns[-4:]
        elif teller == "ust3": ns = ns[-3:]
        elif teller == "alt": ns = ns[:3]
        if yon == "U": ns = ns[::-1]
        if yayilma_ms is None: yayilma_ms = (14 if yon == "D" else 9) * (1.25 - v / 160)
        step = yayilma_ms / 1000 / self.spb
        b0 = b + self.rng.normal(0, self.zj)
        for k, (tel, m) in enumerate(ns):
            acc = 1.0 - 0.05 * k if yon == "D" else 0.9 - 0.04 * k
            self._nota(tel, b0 + k * step * self.rng.uniform(0.8, 1.2), d, m, v * acc + self.rng.normal(0, 4))

    def chuck(self, b, v=70):
        b0 = b + self.rng.normal(0, self.zj * 0.6)
        for tel in range(6):                  # avuçla susturma: çalan bütün teller kesilir
            i = self.acik[tel]
            if i is not None and self.ev[i][2] > b0: self.ev[i][2] = max(self.ev[i][1] + 0.02, b0)
        self.chucks.append((b0, v))

    def tel(self, b, tel, perde, d=1.0, v=70):
        """Belirli bir teli (0 = 6. kalın tel ... 5 = 1. ince tel) belirli perdede çal (kapo eklenir)."""
        self._nota(tel, b + self.rng.normal(0, self.zj * 0.7), d, ACIK[tel] + perde + self.kapo, v + self.rng.normal(0, 4))

    def tek(self, b, akor, tel_sira, v=70, d=1.5):
        """Parmakla: tutuşun içinden tel_sira'ncı (0 = en kalın çalınan) teli çal."""
        ns = notalar(akor, self.kapo)
        tel, m = ns[min(tel_sira, len(ns) - 1)] if tel_sira >= 0 else ns[tel_sira]
        self._nota(tel, b + self.rng.normal(0, self.zj), d, m, v + self.rng.normal(0, 5))

    # ---------- Ritim kalıpları (1 ölçü = 4 vuruş) ----------
    def olcu(self, b, akor, kalip, v=80, sonraki=None, tur=0):
        if kalip == "pop":          # D . D U . U D U  (en yaygın pop/akustik tarama)
            for x, y, w, t in ((0, "D", 1.0, None), (1, "D", .85, None), (1.5, "U", .7, "ust"),
                               (2.5, "U", .75, "ust"), (3, "D", .85, None), (3.5, "U", .7, "ust")):
                self.vurus(b + x, akor, y, v * w, teller=t)
        elif kalip == "chuck":      # D . X U . U X U  (2 ve 4'te tok vuruş: Türkçe akustik pop'un yürüyüşü)
            self.vurus(b, akor, "D", v)
            self.chuck(b + 1, v * .9); self.vurus(b + 1.5, akor, "U", v * .65, teller="ust3")
            self.vurus(b + 2.5, akor, "U", v * .75, teller="ust")
            self.chuck(b + 3, v * .9); self.vurus(b + 3.5, akor, "U", v * .65, teller="ust3")
        elif kalip == "chuck8":     # D u X U d U X U  (sekizlik yürüyüş; 2 ve 4'te tok vuruş, aradaki yukarılar hafif)
            self.vurus(b, akor, "D", v)
            self.vurus(b + .5, akor, "U", v * .6, teller="ust3")
            self.chuck(b + 1, v * .9); self.vurus(b + 1.5, akor, "U", v * .72, teller="ust3")
            self.vurus(b + 2, akor, "D", v * .8, teller="ust")
            self.vurus(b + 2.5, akor, "U", v * .78, teller="ust")
            self.chuck(b + 3, v * .9); self.vurus(b + 3.5, akor, "U", v * .72, teller="ust3")
        elif kalip == "yarim":      # yarım zaman: 1'de uzun aşağı, 2.5'ta yukarı, 3'te chuck
            self.vurus(b, akor, "D", v, d=3)
            self.vurus(b + 2.5, akor, "U", v * .6, teller="ust3")
            self.chuck(b + 3, v * .75); self.vurus(b + 3.5, akor, "U", v * .55, teller="ust3")
        elif kalip == "tutus":      # tek vuruş, akor çınlasın (durak öncesi, köprü)
            self.vurus(b, akor, "D", v, d=4, yayilma_ms=28)
        elif kalip == "parmak":     # arpej: bas 1 ve 3'te, parmaklar arada (p i m a m i)
            sira = [(0, 0), (.5, 2), (1, 3), (1.5, 4), (2, 1), (2.5, 3), (3, 4), (3.5, 2)]
            if tur % 2 == 1:        # çift ölçüler 3-3-2 kurulur: her yarım ölçüde aynı kalıp dönmesin (hitlerde eşlik ritmi bu kadar düzenli değil)
                sira = [(0, 0), (.75, 3), (1.5, 4), (2, 1), (2.75, 2), (3.5, 4)] if tur % 4 == 1 else [(0, 0), (.5, 2), (1.5, 4), (2, 1), (2.75, 3), (3.25, 4)]
            for x, s in sira:
                self.tek(b + x, akor, s if s < len(notalar(akor)) else -1, v * (1.0 if x in (0, 2) else .8), d=2.5 if x in (0, 2) else 1.2)
        elif kalip == "blok":       # 3-3-2 akor vuruşları: bas 1'de ve 3'te, üst üç tel birlikte çekilir (tek tek arpej değil)
            def ust(x, w, d=1.0):
                for tel, m in notalar(akor, self.kapo)[-3:]:
                    self._nota(tel, b + x + self.rng.normal(0, self.zj * 0.5), d, m, v * w + self.rng.normal(0, 4))
            self.tek(b, akor, 0, v, d=2.0); ust(0, .85, 0.7)
            ust(.75, .7, 0.7); ust(1.5, .6, 0.45)
            self.tek(b + 2, akor, 1, v * .9, d=1.8)
            if tur % 2 == 0: ust(2.75, .75, 0.7); ust(3.5, .6, 0.45)
            else: ust(2.5, .72, 0.9); ust(3.5, .65, 0.45)
        elif kalip == "travis":     # alternatif bas (başparmak 1-2-3-4), parmaklar sekizlik aralarda
            for x in range(4):
                self.tek(b + x, akor, 0 if x % 2 == 0 else 1, v * .95, d=1.0)
            for x, s in ((.5, -1), (1.5, -2), (2.5, -1), (3.25, -3), (3.5, -2)):
                self.tek(b + x, akor, s, v * .75, d=0.8)
        else:
            raise ValueError(kalip)

    def olaylar(self):
        """uretim.py biçimi: [(vuruş, süre, nota, hız)]"""
        return [(b, max(e - b, 0.02), m, v) for _, b, e, m, v in self.ev]

def chuck_sesi(fs, rng, n_ms=70):
    """Tok vuruşun sesi: tellere avuç ve tırnak çarpması (bant geçiren gürültü) + gövde vuruşu."""
    from scipy.signal import butter, sosfilt
    n = int(n_ms / 1000 * fs); t = np.arange(n) / fs
    nz = sosfilt(butter(2, [700, 5000], "bp", fs=fs, output="sos"), rng.normal(0, 1, n)) * np.exp(-t / 0.012)
    body = np.sin(2 * np.pi * 110 * t + 2 * np.pi * 40 * t * np.exp(-t / 0.01)) * np.exp(-t / 0.03)
    strings = sosfilt(butter(2, [180, 900], "bp", fs=fs, output="sos"), rng.normal(0, 1, n)) * np.exp(-t / 0.02)
    y = 0.6 * nz + 0.5 * body + 0.5 * strings
    return y / np.max(np.abs(y))
