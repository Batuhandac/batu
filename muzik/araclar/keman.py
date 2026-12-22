# 22 Aralık: "kemanı gerçek biri çalsın; elektronik ortamda ne kadar gerçeğe yakın yapabiliyosan".
# Gerçek kemancının yaptıklarını notaya ekleyen çalıcı. Ses kaynağı Iowa Üniversitesi MIS keman kayıtları (yankısız oda,
# her yarım ses, her telde, pp ve mf; iowa_bol.py ile notalara bölünür). Kayıtlar vibratosuz çalınmış; vibratoyu, notadan
# notaya geçişi ve yay basıncını burada biz veririz. Ölçüler Philharmonia'nın vibratolu keman notalarından (gerçek kemancı):
#   vibrato 5,0-5,8 Hz; normal çalışta ±12-15 cent, ifadeli uzun notada ±25-30 cent; derinlik notanın ilk 0,4-0,6 sn'sinde artar.
# Yaptıkları:
# - Tel seçimi: cümle tek telde kalır (kemancılar ifadeli cümleyi bir telde çalar). Açık telden kaçar (açık telde vibrato olmaz).
# - Bağlı geçiş (legato): önceki nota sesini kesmeden yeni perdeye kayar (35-90 ms, aralık büyüdükçe uzun); yeni nota kendi
#   örneğinin yay girişini atlayıp sürmekte olan kısmından, aynı perdede çapraz geçişle girer. Büyük çıkışlarda bazen belirgin kayma.
# - Yay değiştirme: aynı nota tekrarında ve kuvvetli zamanda yeni yay: kısa çukur ve örneğin kendi yay girişi.
# - Vibrato: gecikmeli başlar, notada derinleşir, hızı yavaşça oynar, cümle boyunca evresi süreklidir; ses gövdesinden gelen
#   küçük genlik oynaması da vardır. Kısa notada yok denecek kadar az.
# - Yay basıncı: uzun notada hafif kabarma; güçlü çalışta parlaklık artar (aynı kaydı süzgeçle; iki katmanı üst üste koymak
#   faz çakışması yapardı).
# - Çok çalış (overdub): Türk pop kayıtlarında yaylı grubu çoğu zaman tek kemancının üst üste kaydıdır. grup() her çalışı kendi
#   zamanlaması, akordu, vibratosu ve teliyle ayrı çalar, stereoya dağıtır.
import os, re, glob, json, numpy as np, soundfile as sf
from scipy.signal import resample_poly, butter, sosfilt, sosfiltfilt

AD = {"c": 0, "c#": 1, "d": 2, "d#": 3, "e": 4, "f": 5, "f#": 6, "g": 7, "g#": 8, "a": 9, "a#": 10, "b": 11}
ACIK = {"sulG": 55, "sulD": 62, "sulA": 69, "sulE": 76}
TELLER = ["sulG", "sulD", "sulA", "sulE"]

class Keman:
    def __init__(self, klasor, fs):
        self.fs = fs; self.o = {}
        sap = json.load(open(os.path.join(klasor, "sapma.json"))) if os.path.exists(os.path.join(klasor, "sapma.json")) else {}
        for f in sorted(glob.glob(os.path.join(klasor, "IowaVn_*.wav"))):
            r = re.match(r"IowaVn_(sul[GDAE])_([a-g]#?)(\d)_(pp|mf)\.wav", os.path.basename(f))
            if not r: continue
            m = 12 * (int(r.group(3)) + 1) + AD[r.group(2)]
            y, fs_ = sf.read(f, always_2d=True); y = y.mean(axis=1)
            if fs_ != fs: y = resample_poly(y, fs, fs_)
            y = self._duzle(y)
            self.o[(r.group(1), m, r.group(4))] = (y, 100 * m + sap.get(os.path.basename(f), 0.0))
        self.kapsam = {t: sorted({m for (tt, m, d) in self.o if tt == t}) for t in TELLER}

    def _duzle(self, y):
        """Örneğin kendi yay zarfını (kabarıp sönme) büyük ölçüde düzler; dinamiği çalıcı verir. Girişin ilk 0,12 sn'si olduğu gibi."""
        fs = self.fs; k = int(0.15 * fs)
        e = np.sqrt(np.convolve(y ** 2, np.ones(k) / k, "same")) + 1e-6
        i0 = int(np.argmax(e > e.max() * 0.3)); ref = np.median(e[i0:i0 + int(1.5 * fs)])
        g = (ref / e) ** 0.75; g[:i0 + int(0.12 * fs)] = 1.0
        g = np.clip(g, 0.25, 4.0); g = np.convolve(g, np.ones(k) / k, "same"); g[:i0 + int(0.12 * fs)] = 1.0
        y = y * g; y = y[max(0, i0 - int(0.015 * fs)):]
        return y / (np.max(np.abs(y[:int(2.0 * fs)])) + 1e-9) * 0.7

    def tel_sec(self, notalar, koyu=False):
        """Cümlenin tüm notalarını kapsayan tel; açık tel notası olmasın. koyu: bir alt tel (daha sıcak, daha yoğun)."""
        uy = [t for t in TELLER if all(m in self.kapsam[t] and m != ACIK[t] for m in notalar)]
        if not uy:                                                   # tek tel yetmez: notaya göre (en yüksek uygun tel)
            return None
        return uy[0] if koyu else uy[-1]

    def _not_tel(self, m, koyu):
        uy = [t for t in TELLER if m in self.kapsam[t] and m != ACIK[t]] or [t for t in TELLER if m in self.kapsam[t]]
        if not uy: uy = [min(TELLER, key=lambda t: min(abs(x - m) for x in self.kapsam[t]))]
        return uy[0] if koyu and len(uy) > 1 else uy[-1]

    def _ornek(self, tel, m, din):
        for d in (din, "mf" if din == "pp" else "pp"):
            if (tel, m, d) in self.o: return self.o[(tel, m, d)]
        ks = [k for k in self.o if k[0] == tel] or list(self.o)
        k = min(ks, key=lambda k: (abs(k[1] - m), k[2] != din)); return self.o[k]

    def cal(self, olaylar, n, smp, spb, seed=1, koyu=False, vib=1.0, gecikme=0.0, akort=0.0, parlak=0.0, birak=0.45):
        """olaylar: [(vuruş, süre, midi, hız)]. Tek kemancının bir çalışı (mono, n örnek)."""
        fs = self.fs; rng = np.random.default_rng(seed); y = np.zeros(n)
        ev = sorted(olaylar)
        # cümlelere böl (bağlı notalar)
        cumleler, c = [], []
        for e in ev:
            if c and abs(c[-1][0] + c[-1][1] - e[0]) > 0.05: cumleler.append(c); c = []
            c.append(e)
        if c: cumleler.append(c)
        sos_lp = butter(2, 2500, "lp", fs=fs, output="sos")
        for cm in cumleler:
            tel = self.tel_sec([m for _, _, m, _ in cm], koyu)
            T = [(smp(b) + int((gecikme + rng.normal(0, 0.008)) * fs), smp(b + d), m, v) for b, d, m, v in cm]
            T = [(max(0, a), max(a + int(0.05 * fs), e), m, v) for a, e, m, v in T]
            a0, eN = T[0][0], T[-1][1] + int(birak * fs) + int(0.1 * fs)
            if a0 >= n: continue
            L = min(n, eN + int(0.3 * fs)) - a0; t = np.arange(L) / fs
            # --- perde eğrisi (cent): notalar arası kayma
            P = np.full(L, 100.0 * T[0][2])
            gec = []                                                  # (geçiş başlangıcı, bitişi) örnek, yay değişimi mi
            for k in range(1, len(T)):
                d_ = abs(T[k][2] - T[k - 1][2]); g = (0.035 + 0.006 * d_) * rng.uniform(0.8, 1.25)
                if T[k][2] - T[k - 1][2] >= 4 and rng.random() < 0.5: g = rng.uniform(0.09, 0.14)   # ifadeli kayma
                yay = T[k][2] == T[k - 1][2] or (cm[k][0] % 1.0 < 0.01 and k >= 2 and rng.random() < 0.6)
                if T[k][2] == T[k - 1][2]: g = 0.0
                i = T[k][0] - a0; h = int(g * fs)
                P[i + h // 2:] = 100.0 * T[k][2]
                if h > 1:
                    s = np.sin(np.linspace(0, np.pi / 2, h)) ** 2
                    P[i - h // 2:i - h // 2 + h] = 100.0 * T[k - 1][2] + (T[k][2] - T[k - 1][2]) * 100.0 * s
                gec.append((i - h // 2, i - h // 2 + max(h, int(0.025 * fs)), yay))
            # --- vibrato: hız yavaş oynar, derinlik notada gecikmeli artar, evre sürekli
            hz = rng.uniform(5.2, 5.8) + np.cumsum(rng.normal(0, 0.002, L)); hz = np.clip(hz, 4.8, 6.3)
            faz = 2 * np.pi * np.cumsum(hz) / fs + rng.uniform(0, 2 * np.pi)
            D = np.zeros(L)
            for k, (a, e, m, v) in enumerate(T):
                i, j = a - a0, min(L, e - a0 + int(birak * fs)); sure = (e - a) / fs
                tepe = (13.0 if sure < 0.8 else 20.0) * vib * rng.uniform(0.85, 1.15) * (0.4 if sure < 0.25 else 1.0)
                tt = np.arange(j - i) / fs; D[i:j] = np.maximum(D[i:j], 4.0 + (tepe - 4.0) * (1 - np.exp(-np.maximum(tt - 0.09, 0) / 0.22)))
            for g0, g1, _ in gec: D[max(0, g0):g1] *= 0.6
            D = np.convolve(D, np.ones(int(0.04 * fs)) / int(0.04 * fs), "same")
            surukle = np.cumsum(rng.normal(0, 0.03, L)); surukle -= np.linspace(surukle[0], surukle[-1], L) * 0   # yavaş akort oynaması
            surukle = np.clip(surukle, -4, 4)
            Ptop = P + D * np.sin(faz) + akort + surukle
            # --- genlik: ifade (uzun notada kabarma), yay değişiminde çukur, son notada bırakış
            A = np.zeros(L)
            for k, (a, e, m, v) in enumerate(T):
                i, j = a - a0, e - a0; sure = (j - i) / fs; tt = np.arange(j - i) / fs
                g = 0.45 + 0.55 * v / 127
                kab = 1.0 + (0.18 if sure > 0.6 else 0.06) * np.sin(np.pi * np.clip(tt / max(sure, 1e-3), 0, 1)) ** 1.5
                A[i:j] = g * kab
            r = int(birak * fs); son = T[-1][1] - a0
            A[son:son + r] = A[son - 1] * np.exp(-np.arange(min(r, L - son)) / (birak / 4 * fs))[:len(A[son:son + r])]
            for g0, g1, yay in gec:
                if yay:
                    w = int(0.06 * fs); c0 = max(0, (g0 + g1) // 2 - w // 3)
                    A[c0:c0 + w] *= 1 - 0.45 * np.sin(np.linspace(0, np.pi, len(A[c0:c0 + w])))
            A = np.convolve(A, np.ones(int(0.012 * fs)) / int(0.012 * fs), "same")
            A *= 1 + 0.05 * vib * np.sin(faz + 1.1) * (D / 20.0)          # gövdeden gelen genlik oynaması
            # --- notaları örnekten oku: perde eğrisine göre değişken hızla; geçişte eşit güçte çapraz
            ses = np.zeros(L)
            for k, (a, e, m, v) in enumerate(T):
                din = "mf" if v >= 70 else "pp"; tl = tel or self._not_tel(m, koyu)
                x, kok = self._ornek(tl, m, din)
                bagli_once = k > 0; yay = bagli_once and gec[k - 1][2]
                i0 = (gec[k - 1][0] if bagli_once else a - a0); i0 = max(0, i0)
                i1 = gec[k][1] if k + 1 < len(T) else L
                bas = 0 if (not bagli_once or yay) else int(rng.uniform(0.25, 0.4) * fs)   # bağlıda yay girişi atlanır
                oran = 2 ** ((Ptop[i0:i1] - kok) / 1200.0)
                konum = bas + np.concatenate([[0.0], np.cumsum(oran[:-1])])
                konum = np.minimum(konum, len(x) - 2)
                q = np.floor(konum).astype(int); fr = konum - q
                z = x[q] * (1 - fr) + x[q + 1] * fr
                w = np.ones(len(z))
                if bagli_once:
                    h = max(2, gec[k - 1][1] - gec[k - 1][0]); h = min(h, len(w))
                    w[:h] = np.sin(np.linspace(0, np.pi / 2, h)) ** 2 if not yay else np.linspace(0, 1, h) ** 0.5
                else:
                    h = int(0.004 * fs); w[:h] = np.linspace(0, 1, h)
                if k + 1 < len(T):
                    h = max(2, gec[k][1] - gec[k][0]); h = min(h, len(w))
                    w[-h:] *= np.cos(np.linspace(0, np.pi / 2, h)) ** 2 if not gec[k][2] else np.linspace(1, 0, h) ** 0.5
                ses[i0:i0 + len(z)] += z * w
            # --- parlaklık: güçlü yerde açık, yumuşak yerde kapalı (tek kayıt, süzgeç karışımı)
            br = np.clip(0.55 + parlak + 0.45 * (A / (A.max() + 1e-9) - 0.5), 0.2, 1.0)
            lp = sosfiltfilt(sos_lp, ses)
            out = (br * ses + (1 - br) * lp) * A
            j = min(n, a0 + L); y[a0:j] += out[:j - a0]
        return y

    def grup(self, olaylar, n, smp, spb, kisi=4, seed=10, yayilim=0.7, vib=1.0, birak=0.45):
        """Tek kemancının 'kisi' kez üst üste kaydı: her çalış kendi zamanı, akordu, vibratosu ve teliyle; stereo."""
        rng = np.random.default_rng(seed); L = np.zeros(n); R = np.zeros(n)
        konum = np.linspace(-yayilim, yayilim, kisi) if kisi > 1 else [0.0]
        for i in range(kisi):
            x = self.cal(olaylar, n, smp, spb, seed=seed + 17 * i, koyu=(i % 2 == 1), vib=vib * rng.uniform(0.85, 1.1),
                         gecikme=rng.normal(0, 0.006), akort=rng.normal(0, 4.0), parlak=rng.uniform(-0.1, 0.05), birak=birak)
            x *= 10 ** (rng.uniform(-1.0, 1.0) / 20); p = (konum[i] + 1) / 2
            L += x * np.cos(p * np.pi / 2); R += x * np.sin(p * np.pi / 2)
        return np.stack([L, R]) / np.sqrt(kisi)
