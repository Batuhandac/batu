"""Aynı bölümün birden çok tekrarından satır satır en iyisini seçer ve vokal_isle.py komutlarını yazar.

Stüdyodaki "comp": şarkı bölüm bölüm, her bölüm dört beş kez söylenir; her satırın en iyi tekrarı ana ses olur,
öbür tekrarlar nakaratta iki yana çift ses olur. Aynı nakarat üç yere kopyalanmaz: tekrarlar yeterince iyiyse her
nakarata başka tekrar gider.

Kullanım:
  1. Her kayıt dosyası için (tek tekrar da olur, arka arkaya beş tekrar da):
     python3 kayit_sec.py tara <kayit> <sarki_klasoru> --satirlar 8-13 --ad B1 --cikti <depo_disi>/B1.json [--ton 2]
     --satirlar: kayıtta söylenen satırların sırası (zamanlama_orijinal.json'daki sıra, 0'dan; '8-13' ilk nakarat ve
     "Ah… / Bi' utanmasam"). Kayda ne zaman basıldığı ve kaç tekrar olduğu önemli değil: tekrarları kendi bulur.
  2. python3 kayit_sec.py sec <sarki_klasoru> <tara.json ...> --kes <depo_disi klasör> [--ek "<vokal_isle akort argümanları>"]
     Satır satır sıralama tablosu, <kes>/plan.json ve <kes>/komutlar.sh (tekrarları keser, her biri için --lead_kaydet).
  3. bash <kes>/komutlar.sh   (kesilen parça başına 15-40 sn), sonra ana çalıştırma:
     python3 vokal_isle.py <ana kayıt> <sarki_klasoru> ... $(cat <kes>/ana_arg.txt)
     ana_arg.txt: --nefes, --kuyruk, her satır grubu için --yama, nakarat için --cift_gercek.
  Aynı ezgi ve ritimdeki satırların (nakarat üç yerde, açılışta iki satırı) bütün tekrarları tek havuzdur: bir yerin kendi
  kaydı havuzun en iyisine --fark puan içindeyse yerinde kalır (--yerinde ek puanıyla: bölümün havası bozulmasın);
  değilse o yere havuzdan, başka yerde kullanılmamış en iyi tekrar gelir (tabloda "(#satır)" diye görünür). Böylece
  bir nakarattaki anlaşılmayan satırın yerine öbür nakarattaki net söyleniş geçer. O yerde ana ses olmayan en iyi iki
  tekrar çift ses olur. Parça parça, başka dosyalardan gelen kayıtlar da aynı plana girer (her tara.json bir dosya).
Deneme (19 Aralık 3): kullanıcının tam şarkı kaydındaki üç nakarat ve açılış "tekrar" sayıldı; 4 tekrar bulundu, 18 satır
planlandı, 25 lead yazıldı. Çıkan karışımda konuşma tanıma bütün satırları sırasıyla okudu; vokalin genişliği gerçek çift
sesle hit bandında kaldı (yan/orta -12,3 ve -12,1 dB; yapay çift sesle -11,9 ve -12,1; hitlerde -13,2 … -10,2).

Önce söz denetimi: konuşma tanıma (faster-whisper, kuruluysa) her satırda duyduğu kelimeleri yazılı sözle karşılaştırır.
Benzerliği 0,75'in altında kalan satır "başka söz" sayılır ve aday olmaz (yanlış satır, tekrar arası konuşma, yanlış bulunmuş
tekrar). Bu olmadan araç başka bir bölümü de nakarat sanıp puanlıyordu (ilk denemede 7 "tekrar"ın 3'ü yanlıştı).
Puan (0-100), ağırlıklar ölçüm değil benim seçimim; sonradan düzeltilemeyen şey ağır, düzeltilebilen hafif:
  hece 20   yazılı hecelerin kaçı gerçekten söylenmiş (yutulan hece düzeltilemez)
  söz 15    konuşma tanımanın duyduğu söz ile yazılı sözün benzerliği (anlaşılırlık); 0,75 = 0 puan, 0,95 = tam puan.
            Tanıma yazı diliyle yazdığı için ("arayacağım") söz iki yazımla da karşılaştırılır ("arıycam"). Uzun dosyada
            tanıma bir bölümü hiç yazmazsa o satırın penceresi tek başına yeniden dinletilir.
  canlı 20  söylenen perde aralığı / yazılı aralık (tek notada söylenen satır "sönük" duyuluyor)
  zaman 10  satırın ızgaraya uzaklığı (250 ms'de sıfır)
  son 10    son hecenin seviyesi satıra göre (6 dB'ye kadar düşüş serbest, 18 dB'de sıfır)
  ilk 10    ilk hecenin seviyesi satıra göre (3 dB'ye kadar serbest, 12 dB'de sıfır)
  perde 10  notaların ±50 cent içindeki payı (akort düzeltir; o yüzden hafif)
  temiz 5   kırpma yok ve satır öncesi gürültü satırın en az 30 dB altında
İlk iki tekrarın puanı 5'ten yakınsa araç seçmez, "kulak" diye işaretler: ikisini dinleyip karar verilir. Gülerek ya da
konuşur gibi söylenen tekrarı araç ayırt edemez; o satırlarda seçim her zaman kulakla.
Oktav: perde puanı oktavdan bağımsız olduğundan bir oktav kalın söylenmiş tekrar da yüksek puan alabilir. tara her satırın
oktavını yazar; sec çoğunluktan farklı oktavdaki dosyayı ayırır ve bunu yazar (--oktav_serbest ile alınır).
Kayıt ve çıktıları depo dışında kalmalı (depo herkese açık).
"""
import argparse, json, os, subprocess, sys
import numpy as np

FS, FP, HOP = 44100, 5.0, 0.01
AGIRLIK = {"hece": 20, "soz": 15, "canli": 20, "zaman": 10, "son": 10, "ilk": 10, "perde": 10, "temiz": 5}
SOZ_ESIK = 0.75   # denemede doğru satırlar 0,85-0,96, başka satırlar 0,06-0,66 (yarısı aynı olan satır dahil)


_MODEL = {}


def duz(t): return "".join(c for c in t.replace("I", "ı").replace("İ", "i").lower() if c.isalpha())


RESMI = (("arıycam", "arayacağım"), ("dicem", "diyeceğim"), ("gelicem", "geleceğim"), ("sevicem", "seveceğim"), ("bakıcam", "bakacağım"),
         ("hiçbi'", "hiçbir"), ("bi'", "bir"), ("ordan", "oradan"))


def benzer(yazili, duyulan):
    """Yazılı söz ile tanımanın duyduğu söz, 0-1. Tanıma yazı diliyle yazar ("arayacağım"); söz ağızdan çıktığı gibi ("arıycam").
    İkisi de denenir: yoksa doğru söylenmiş "arıycam" satırı 0,86'da kalıyor, yanlış duyulan 0,76 ile arası açılmıyordu."""
    from difflib import SequenceMatcher
    r = yazili.lower()
    for k, v in RESMI: r = r.replace(k, v)
    return max(SequenceMatcher(None, duz(t), duz(duyulan or "")).ratio() for t in (yazili, r))


def soz_puan(soz): return float(np.clip((soz - SOZ_ESIK) / 0.2, 0, 1))        # eşikte 0, 0,95'te tam: anlaşılmayan söz düzeltilemez


def yeniden_puan(o, yazili):
    """tara çıktısındaki satırı güncel söz ölçüsüyle yeniden puanla (eski tara dosyaları da kullanılabilsin)."""
    if len(duz(yazili)) < 4 or not o.get("duyulan"): return o["puan"]
    soz = benzer(yazili, o["duyulan"])
    if soz < SOZ_ESIK: return 0.0
    parca = dict(o["parca"]); parca["soz"] = soz_puan(soz)
    return round(sum(AGIRLIK[k] * v for k, v in parca.items()), 1)


def kelimeler(x, model):
    """Kayıttaki kelimeler ve zamanları: [(kelime, bas, son)]. faster-whisper yoksa None (söz denetimi atlanır)."""
    try: from faster_whisper import WhisperModel
    except ImportError: return None
    from scipy.signal import resample_poly
    m = _MODEL.get(model) or _MODEL.setdefault(model, WhisperModel(model, device="cpu", compute_type="int8", cpu_threads=4))
    segs, _ = m.transcribe(resample_poly(x, 160, 441).astype(np.float32), language="tr", word_timestamps=True, vad_filter=False,
                           beam_size=3, condition_on_previous_text=False)
    return [(w.word.strip(), w.start, w.end) for s in segs for w in (s.words or [])]


def araliklar(s):
    out = []
    for p in filter(None, (t.strip() for t in s.split(","))):
        a, _, b = p.partition("-"); out += list(range(int(a), int(b or a) + 1))
    return out


def satir_bilgi(Z, i):
    l = Z["satirlar"][i]
    ns = [(m, a, b, si) for si, sy in enumerate(l["syl"]) for m, a, b in sy["n"]]
    return {"i": i, "sec": l["sec"], "key": l["key"], "text": l["text"], "ns": ns, "bas": ns[0][1], "son": ns[-1][2],
            "hece": len(l["syl"])}


def tara(A):
    import pyworld as pw
    from scipy.signal import resample_poly, find_peaks
    Z = json.load(open(A.zamanlama or os.path.join(A.sarki, "zamanlama_orijinal.json"), encoding="utf-8"))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", A.kayit, "-ac", "1", "-ar", str(FS), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    x0 = np.frombuffer(raw, dtype=np.float32).astype(np.float64)
    tepe = float(np.max(np.abs(x0)) + 1e-9); x = x0 / tepe * 0.9
    f0, _ = pw.harvest(resample_poly(x, 160, 441), 16000, f0_floor=65, f0_ceil=900, frame_period=FP)
    st = np.where(f0 > 0, 12 * np.log2(np.maximum(f0, 1) / 440) + 69, np.nan)
    k = int(round(HOP * 1000 / FP)); su = st[::k]; vu = ~np.isnan(su); nu = len(su)
    h = int(HOP * FS); ne = len(x) // h
    en = (x[:ne * h] ** 2).reshape(ne, h).mean(1)
    zarf = 10 * np.log10(np.convolve(en, np.ones(6) / 6, "same") + 1e-12)            # 60 ms, dB
    zarf = np.pad(zarf, (0, max(0, nu - ne)), constant_values=-120)[:nu]
    kirp = (np.abs(x0[:ne * h]).reshape(ne, h) >= 0.985).sum(1) if tepe >= 0.985 else np.zeros(ne, int)
    kirp = np.pad(kirp, (0, max(0, nu - ne)))[:nu]

    W = kelimeler(x, A.asr) if A.asr else None
    if W is None: print("söz denetimi yok (faster-whisper kurulu değil ya da --asr '' verildi): yanlış bulunan tekrarlar ayıklanmaz")
    L = [satir_bilgi(Z, i) for i in araliklar(A.satirlar)]
    t0, t1 = L[0]["bas"] - 0.3, L[-1]["son"] + 0.3
    nt = int((t1 - t0) / HOP); se = np.full(nt, np.nan)
    for l in L:
        for m, a, b, _ in l["ns"]: se[int((a - t0) / HOP):int((b - t0) / HOP)] = m + A.ton
    nota = ~np.isnan(se)

    def puan(r, j0=0, j1=nt, ceza=0.5):
        """Şablonun j çerçevesi kaydın r + j çerçevesine düşer. Perde sınıfı uyumu (oktavdan bağımsız) - boşta ses."""
        j = np.arange(max(j0, -r, 0), min(j1, nu - r, nt))
        if len(j) < 10: return -1e9
        v = vu[r + j]; ik = v & nota[j]
        pc = 0.5 + 0.5 * np.cos(2 * np.pi * (su[r + j][ik] - se[j][ik]) / 12)
        return float(pc.sum() - ceza * np.sum(v & ~nota[j]))

    if A.kayma is not None:                                                       # kayıt sayfası yeri bildirdi: tekrar arama, tek tekrar
        rs = np.array([int(round((t0 - A.kayma) / HOP))]); tp = [0]
    else:
        rs = np.arange(-nt // 3, nu - nt // 3, 2)
        sc = np.array([puan(int(r)) for r in rs])
        tp, _ = find_peaks(sc, distance=max(1, int(0.6 * nt / 2)), height=(A.esik if W is not None else 0.75) * sc.max())
    tekrarlar = []
    for p in tp:
        r = int(rs[p]) if A.kayma is not None else max(range(int(rs[p]) - 30, int(rs[p]) + 31), key=puan)
        T = {"sira": len(tekrarlar) + 1, "kayit_bas": round(r * HOP, 2), "kayma": round(t0 - r * HOP, 3), "uyum": round(puan(r), 1),
             "satir": {}}
        for l in L:
            j0, j1 = int((l["bas"] - 0.2 - t0) / HOP), int((l["son"] + 0.2 - t0) / HOP)
            bd, bs = 0, puan(r, j0, j1, 0.8)
            for d in range(-40, 41, 2):                                               # satırın kendi kayması (vokal_isle ile aynı kural)
                s = puan(r + d, j0, j1, 0.8)
                if s > bs + 3: bd, bs = d, s
            cer = lambda t: int(round((t - t0) / HOP)) + r + bd                       # şarkı zamanı -> kayıt çerçevesi
            a, b = max(cer(l["bas"]), 0), min(cer(l["son"]), nu)
            if b - a < 10: continue
            sesli = vu[a:b]; lv = zarf[a:b]
            duzey = float(np.median(lv[sesli])) if sesli.sum() > 5 else float(np.median(lv))
            hece = {}
            for m, na, nb, si in l["ns"]:
                i0, i1 = max(cer(na), 0), min(cer(nb), nu)
                hece.setdefault(si, []).append((m, i0, i1))
            soylenen, dev, okt = 0, [], []
            for si, ns in hece.items():
                v = sum(int(vu[i0:i1].sum()) for _, i0, i1 in ns); n = sum(i1 - i0 for _, i0, i1 in ns)
                e = max((zarf[i0:i1].max() if i1 > i0 else -120) for _, i0, i1 in ns)
                if n and (v >= 3 or e > duzey - 12): soylenen += 1                    # perdeli ya da duyulur (ünsüz ağırlıklı kısa hece)
                for m, i0, i1 in ns:
                    seg = su[i0:i1]; seg = seg[~np.isnan(seg)]
                    if len(seg) >= 3:
                        dev.append(100 * (((np.median(seg) - m - A.ton) + 6) % 12 - 6))
                        okt.append(np.median(seg) - m - A.ton)                         # oktav dahil fark (yarım ses)
            ilk = hece[0]; sonn = l["ns"][-1]
            ilk_db = max(zarf[i0:i1].max() for _, i0, i1 in ilk if i1 > i0) - duzey if any(i1 > i0 for _, i0, i1 in ilk) else -30
            s1 = min(cer(sonn[2]), nu); s0 = max(s1 - 20, cer(sonn[1]))
            son_db = float(np.median(zarf[s0:s1]) - duzey) if s1 > s0 else -30
            sp = su[a:b][sesli]
            soy = float(np.percentile(sp, 90) - np.percentile(sp, 10)) if len(sp) > 10 else 0.0
            ms = [m for m, *_ in l["ns"]]; yaz = float(np.percentile(ms, 90) - np.percentile(ms, 10)) or 1.0
            g0 = max(a - 50, 0); gur = float(np.percentile(zarf[g0:a], 10)) if a - g0 > 10 else -120.0
            soz, duyulan = 1.0, None
            if W is not None:
                from difflib import SequenceMatcher
                duyulan = " ".join(w for w, wa, wb in W if a * HOP - 0.25 <= (wa + wb) / 2 <= b * HOP + 0.25)
                soz = benzer(l["text"], duyulan)
                if soz < SOZ_ESIK and len(duz(l["text"])) >= 4:                       # uzun kayıtta tanıma bir bölümü boş geçebiliyor: o satırı tek başına dinlet
                    i0 = max(int((a * HOP - 0.8) * FS), 0); d2 = " ".join(w for w, _, _ in kelimeler(x[i0:int((b * HOP + 0.8) * FS)], A.asr))
                    s2 = max((benzer(l["text"], " ".join(d2.split()[u:v])), " ".join(d2.split()[u:v]))
                             for u in range(3) for v in range(max(len(d2.split()) - 2, u + 1), len(d2.split()) + 1)) if d2.split() else (0.0, "")
                    if s2[0] > soz: soz, duyulan = s2
                if len(duz(l["text"])) < 4:                                           # "Ah…": tanıma nidayı yazmaz; önceki satır tutuyorsa geçerli
                    onceki = [v for v in T["satir"].values()][-1:]; soz = 1.0 if not onceki or onceki[0]["soz"] >= SOZ_ESIK else 0.0
            o = {"soz": round(soz, 2), "duyulan": duyulan, "hece": soylenen / l["hece"], "zaman_ms": bd * 10, "ilk_db": round(float(ilk_db), 1), "son_db": round(son_db, 1),
                 "aralik_st": round(soy, 1), "yazili_st": round(yaz, 1), "perde_ok": float(np.mean(np.abs(dev) <= 50)) if dev else 0.0,
                 "perde_ort": round(float(np.median(np.abs(dev))), 0) if dev else None, "snr_db": round(duzey - gur, 1),
                 "kirpma": int(kirp[a:b].sum()), "duzey_db": round(duzey, 1),
                 "oktav": int(round(float(np.median(okt)) / 12)) if okt else None}
            parca = {"hece": o["hece"], "soz": soz_puan(soz), "canli": min(1.0, soy / (0.8 * yaz)), "zaman": max(0.0, 1 - abs(bd * 10) / 250),
                     "son": float(np.clip(1 - (-son_db - 6) / 12, 0, 1)), "ilk": float(np.clip(1 - (-ilk_db - 3) / 9, 0, 1)),
                     "perde": o["perde_ok"], "temiz": float(o["kirpma"] == 0 and o["snr_db"] >= 30)}
            o["puan"] = round(sum(AGIRLIK[k] * v for k, v in parca.items()), 1) if soz >= SOZ_ESIK else 0.0
            o["parca"] = {k: round(v, 2) for k, v in parca.items()}
            T["satir"][str(l["i"])] = o
        gecen = [o for o in T["satir"].values() if o["soz"] >= SOZ_ESIK and o["duyulan"]]
        if gecen: T["sira"] = len(tekrarlar) + 1; tekrarlar.append(T)                 # hiçbir satırı tutmayan tepe tekrar değildir
    out = {"ad": A.ad, "dosya": os.path.abspath(A.kayit), "ton": A.ton, "sure": round(len(x) / FS, 1), "satirlar": [l["i"] for l in L],
           "sablon": [round(t0, 3), round(t1, 3)], "tekrarlar": tekrarlar}
    json.dump(out, open(A.cikti, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{A.ad}: {len(tekrarlar)} tekrar bulundu ({out['sure']} sn kayıt)")
    for T in tekrarlar:
        print(f"  {T['sira']}. tekrar, kaydın {T['kayit_bas']:.1f}. saniyesi: " +
              " ".join(f"#{i}:sessiz" if i in sessiz_satirlar(T) else f"#{i}:{o['puan']:.0f}" if o["soz"] >= SOZ_ESIK else f"#{i}:başka söz"
                       for i, o in T["satir"].items()))


def es_satirlar(Z, i, tol=0.03):
    """i satırıyla aynı ezgi ve ritimde olan bütün satırlar (aynı kod, nota aralıkları ±tol sn): tekrar oraya da konabilir."""
    a = satir_bilgi(Z, i); out = []
    for j in range(len(Z["satirlar"])):
        b = satir_bilgi(Z, j)
        if b["key"] != a["key"] or len(b["ns"]) != len(a["ns"]): continue
        if all(abs((x[1] - a["bas"]) - (y[1] - b["bas"])) <= tol and x[0] == y[0] for x, y in zip(a["ns"], b["ns"])): out.append(j)
    return out


SESSIZ_DB = 20.0
KISIK_DB = 8.0          # bundan fazla kısık satır puan kaybeder (sec)
def sessiz_satirlar(T):
    """Tekrarın ortanca satır düzeyinden SESSIZ_DB'den fazla kısık satırlar: orada söylenmemiş. Hece ve perde puanı
    satırın kendi düzeyine göre ölçüldüğünden boş satır da yüksek puan alabiliyor; "Ah…" gibi kısa nidalarda söz
    denetimi de yok (19 Aralık 5: söylenmemiş iki "Ah…" 70 ve 78 puanla seçilmişti)."""
    d = [o["duzey_db"] for o in T["satir"].values() if o.get("duzey_db") is not None and o.get("soz", 1.0) >= SOZ_ESIK]
    if len(d) < 3: return set()
    alt = float(np.median(d)) - SESSIZ_DB
    return {i for i, o in T["satir"].items() if o.get("duzey_db") is not None and o["duzey_db"] < alt}


def sec(A):
    Z = json.load(open(A.zamanlama or os.path.join(A.sarki, "zamanlama_orijinal.json"), encoding="utf-8"))
    aday = {}                                                                         # söylenen satır -> [(puan, dosya adı, tekrar, J, T, o)]
    for yol in A.tara:
        J = json.load(open(yol, encoding="utf-8"))
        for T in J["tekrarlar"]:
            for i in sessiz_satirlar(T):                                              # puanı yüksek ama orada ses yok: aday değil
                print(f"{J['ad']} {T['sira']}. tekrar #{i}: söylenmemiş (düzey {T['satir'][i]['duzey_db']:.0f} dB), aday değil")
            dz = [o["duzey_db"] for o in T["satir"].values() if o.get("duzey_db") is not None]
            ort_dz = float(np.median(dz)) if len(dz) >= 3 else None
            for i, o in T["satir"].items():
                if i in sessiz_satirlar(T): continue
                p = yeniden_puan(o, Z["satirlar"][int(i)]["text"])
                # 20 Aralık: kısık söylenmiş satır (tekrarın ortancasından KISIK_DB'den fazla alçak) yamada o kadar yükseltilir,
                # gürültüsü ve sızıntı kalıntısı da onunla yükselir. Perde ve hece puanı düzeyden bağımsız olduğu için
                # gürültü düzeyindeki bir "Ah…" 98 puanla seçilmişti (yama +19 dB). Fark başına 2 puan düşülür.
                if p and ort_dz is not None and o.get("duzey_db") is not None and o["duzey_db"] < ort_dz - KISIK_DB:
                    p = round(p - 2.0 * (ort_dz - KISIK_DB - o["duzey_db"]), 1)
                if p > 0 or (len(duz(Z["satirlar"][int(i)]["text"])) < 4 and o.get("soz", 1.0) >= SOZ_ESIK):
                    aday.setdefault(int(i), []).append((p or o["puan"], J["ad"], T["sira"], J, T, o))
    # Oktav denetimi: perde puanı oktavdan bağımsız, bu yüzden bir oktav kalın söylenmiş tekrar da yüksek puan alır ve
    # satır satır karışınca ses oktav atlar (19 Aralık 5: tam şarkının ilk turu öbür ikisinden bir oktav alçaktı).
    # Her dosyanın oktavı satırlarının ortancası; çoğunluk oktavından farklı dosya ana sese ve çift sese girmez.
    dosya_okt = {}
    for yol in A.tara:
        J = json.load(open(yol, encoding="utf-8"))
        ok = [o["oktav"] for T in J["tekrarlar"] for o in T["satir"].values() if o.get("oktav") is not None and o["soz"] >= SOZ_ESIK]
        if ok: dosya_okt[J["ad"]] = int(np.median(ok))
    bilinmez = sorted({json.load(open(y, encoding="utf-8"))["ad"] for y in A.tara} - set(dosya_okt))
    if bilinmez and dosya_okt:                                                        # eski tara çıktısında oktav yok: denetlenemez
        print(f"UYARI: {', '.join(bilinmez)} için oktav bilgisi yok (eski tara çıktısı); oktav denetimi bu dosyaları "
              f"karşılaştıramıyor. Oktavı farklı kayıtlar karışabilir: tara'yı yeniden çalıştır (19 Aralık 5)")
    if len(set(dosya_okt.values())) > 1 and not A.oktav_serbest:
        sayi = {}
        for ad, k in dosya_okt.items():
            sayi[k] = sayi.get(k, 0) + sum(1 for v in aday.values() for x in v if x[1] == ad)
        cogun = max(sayi, key=sayi.get)
        disari = {ad for ad, k in dosya_okt.items() if k != cogun}
        for ad in sorted(disari):
            print(f"{ad}: öbürlerinden {abs(dosya_okt[ad] - cogun)} oktav {'alçak' if dosya_okt[ad] < cogun else 'yüksek'} söylenmiş; "
                  f"ana sese ve çift sese alınmadı (karıştırmak için --oktav_serbest)")
        aday = {i: [x for x in v if x[1] not in disari] for i, v in aday.items()}
        aday = {i: v for i, v in aday.items() if v}
    os.makedirs(A.kes, exist_ok=True)
    plan, kesim, tablo, kullanilan = {}, {}, [], {}
    bas = lambda i: satir_bilgi(Z, i)["bas"]
    havuzlar, secim = {}, {}
    for j in range(len(Z["satirlar"])):
        es = es_satirlar(Z, j)
        # havuz: aynı ezgi ve ritimdeki bütün yerlerin tekrarları; o yerin kendi kaydına --yerinde puan (bölümün havası kalsın)
        h = sorted(((p + (A.yerinde if i == j else 0), ad, s, J, T, o, i) for i in es if i in aday for p, ad, s, J, T, o in aday[i]),
                   key=lambda t: -t[0])
        if h: havuzlar[j] = (min(es), h)
    kimlik = lambda t: (t[1], t[2], t[6])
    for j, (g, h) in havuzlar.items():                                                # 1. tur: kendi kaydı yeterince iyiyse yerinde kalır
        kendi = [t for t in h if t[6] == j and t[0] >= h[0][0] - A.fark]
        if kendi: secim[j] = kendi[0]; kullanilan.setdefault(g, set()).add(kimlik(kendi[0]))
    for j, (g, h) in havuzlar.items():                                                # 2. tur: kalan yerlere havuzun en iyisi; aynı tekrar iki yere gitmesin
        if j in secim: continue
        kul = kullanilan.setdefault(g, set()); iyi = [t for t in h if t[0] >= h[0][0] - A.fark]
        secim[j] = next((t for t in iyi if kimlik(t) not in kul), iyi[0]); kul.add(kimlik(secim[j]))
    if A.gecis:                                                                       # 3. tur: bölüm içinde kayıt değişmesin
        # 20 Aralık: satır satır en iyisi bölüm içinde dört satırda üç kayda atlıyordu (oda, mikrofon, tını değişir; kullanıcı
        # "ayrık bi ürün istemiyorum" demişti). Komşu satırın kaydından, en çok --gecis puan düşük bir tekrar varsa o alınır.
        sec_ad = lambda j: Z["satirlar"][j]["sec"]
        for _ in range(2):
            for j in sorted(secim):
                g, h = havuzlar[j]; ad0 = secim[j][1]
                kom = [secim[k][1] for k in (j - 1, j + 1) if k in secim and sec_ad(k) == sec_ad(j)]
                if not kom or ad0 in kom: continue
                kul = kullanilan.setdefault(g, set())
                for ad in kom:
                    t = next((t for t in h if t[1] == ad and t[0] >= secim[j][0] - A.gecis and kimlik(t) not in kul), None)
                    if t:
                        kul.discard(kimlik(secim[j])); secim[j] = t; kul.add(kimlik(t)); break
    for j in sorted(secim):
        h, ana = havuzlar[j][1], secim[j]
        cift = [t for t in h if kimlik(t) != kimlik(ana)][:2]
        kulak = len(h) > 1 and h[0][0] - h[1][0] < 5
        tablo.append((j, Z["satirlar"][j]["text"], [(f"{t[1]}/{t[2]}" + (f"(#{t[6]})" if t[6] != j else ""), t[0]) for t in h], kulak,
                      f"{ana[1]}/{ana[2]}" + (f"(#{ana[6]})" if ana[6] != j else "")))
        plan[str(j)] = {"kaynak": ana[6], "text": Z["satirlar"][j]["text"], "ana": [ana[1], ana[2], round(ana[0], 1)],
                        "cift": [[t[1], t[2], round(t[0], 1), t[6]] for t in cift], "kulak": kulak,
                        "kaydir": round(bas(j) - bas(ana[6]), 2)}                      # 10 ms: aynı yere giden satırlar tek grupta
        for t in [ana] + cift: kesim[(t[1], t[2])] = (t[3], t[4])
    eksik = [i for i in range(len(Z["satirlar"])) if str(i) not in plan]
    print("| # | Satır | Tekrarlar (puan, iyiden kötüye) | Karar |\n|---|---|---|---|")
    for i, text, c, kulak, ana in tablo:
        print(f"| {i} | {text} | " + ", ".join(f"{a} {p:.0f}" for a, p in c) + f" | {ana}{' (kulak: ilk ikisi yakın)' if kulak else ''} |")
    if eksik: print("\nSöylenmemiş satırlar: " + ", ".join(f"#{i} {Z['satirlar'][i]['text']}" for i in eksik))
    # komutlar: kes, her (tekrar, hedef kayması, rol) için bir --lead_kaydet, sonra ana çalıştırmanın --yama / --cift_gercek'i
    K = ["#!/bin/bash", "# kayit_sec.py yazdı. Kayıtlar ve çıktılar depo dışında kalır.", "set -e", f"K={os.path.abspath(A.kes)}",
         f"cd {os.path.dirname(os.path.abspath(__file__))}"]
    for (ad, s), (J, T) in sorted(kesim.items()):
        c0 = max(T["kayit_bas"] - 1.0, 0.0); sure = J["sablon"][1] - J["sablon"][0] + 2.5
        K.append(f"ffmpeg -v error -y -ss {c0:.2f} -t {sure:.2f} -i '{J['dosya']}' -ac 1 -ar {FS} $K/{ad}_{s}.wav")
    grup = {}                                                                         # (ad, tekrar, kaydırma, rol) -> hedef satırlar
    for j, p in plan.items():
        grup.setdefault((p["ana"][0], p["ana"][1], p["kaydir"], "ana"), []).append(int(j))
        for n, c in enumerate(p["cift"]):
            if Z["satirlar"][int(j)]["sec"] in ("Nakarat", "Son nakarat", "Nakarat sonrası"):
                grup.setdefault((c[0], c[1], round(bas(int(j)) - bas(c[3]), 2), f"cift{n}"), []).append(int(j))
    yama, ciftler = [], {"cift0": [], "cift1": []}
    for (ad, s, kaydir, rol), hedef in sorted(grup.items()):
        J, T = kesim[(ad, s)]; c0 = max(T["kayit_bas"] - 1.0, 0.0)
        kayma = T["kayma"] + kaydir + c0; ek = f"{ad}_{s}_{kaydir:+.2f}_{rol}".replace("+", "p").replace("-", "m").replace(".", "_")
        sat = ",".join(f"#{j}" for j in sorted(hedef))
        K.append(f"python3 vokal_isle.py $K/{ad}_{s}.wav {A.sarki} --tmp $K --ornekler $K --ton {J['ton']} --kayma {kayma:.3f} "
                 f"--sadece '{sat}' --lead_kaydet $K/lead_{ek}.wav --yalniz_lead --nefes {A.nefes} --kuyruk {A.kuyruk} {A.ek}"
                 + (" --zaman" if rol != "ana" else ""))
        if rol == "ana": yama.append(f"--yama $K/lead_{ek}.wav={sat}")
        else: ciftler[rol].append(f"$K/lead_{ek}.wav")
    K.append("# çift ses dosyalarını yan başına tek dosyada topla")
    for rol, ys in ciftler.items():
        if ys: K.append(f"python3 -c \"import soundfile as sf,sys,numpy as np; d=[sf.read(p,always_2d=True)[0] for p in sys.argv[2:]]; "
                        f"n=max(len(x) for x in d); sf.write(sys.argv[1], sum(np.pad(x,((0,n-len(x)),(0,0))) for x in d), {FS})\" "
                        f"$K/{rol}.wav " + " ".join(ys))
    cg = ",".join(f"$K/{r}.wav" for r, ys in ciftler.items() if ys)
    K.append("# ana çalıştırma: vokal_isle.py <kayit> <sarki> ... $(cat $K/ana_arg.txt)")
    K.append("echo \"" + f"--nefes {A.nefes} --kuyruk {A.kuyruk} " + " ".join(yama) + (f" --cift_gercek {cg}" if cg else "") + "\" > $K/ana_arg.txt")
    open(os.path.join(A.kes, "komutlar.sh"), "w", encoding="utf-8").write("\n".join(K) + "\n")
    json.dump({"plan": plan, "eksik": eksik}, open(os.path.join(A.kes, "plan.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"\n{len(plan)} satır planlandı, {len(kesim)} tekrar kullanılıyor -> {A.kes}/komutlar.sh")


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sub = ap.add_subparsers(dest="komut", required=True)
t = sub.add_parser("tara"); t.add_argument("kayit"); t.add_argument("sarki")
t.add_argument("--satirlar", required=True); t.add_argument("--ad", required=True); t.add_argument("--cikti", required=True)
t.add_argument("--ton", type=int, default=2); t.add_argument("--zamanlama", default=None)
t.add_argument("--asr", default="deepdml/faster-whisper-large-v3-turbo-ct2", help="söz denetimi modeli; '' kapatır")
t.add_argument("--kayma", type=float, default=None, help="kaydın 0. saniyesi şarkının kaçıncı saniyesi (kayıt sayfasının WAV yorumundaki t, şarkı "
               "klasörünün zamanında). Verilirse tekrar aranmaz: kayıt tek tekrar sayılır. 22 Aralık: bölüm kayıtlarında (iki ölçü önce başlayan, "
               "tek tur) arama 'Ah…' gibi tek notalı satırları kaydın her yerinde buluyor, kıtayı hiç bulamıyordu")
t.add_argument("--esik", type=float, default=0.5, help="en iyi tekrarın uyumunun bu katından düşük tepeler tekrar sayılmaz")
s = sub.add_parser("sec"); s.add_argument("sarki"); s.add_argument("tara", nargs="+")
s.add_argument("--kes", required=True, help="kesilen tekrarların ve lead dosyalarının yazılacağı depo dışı klasör")
s.add_argument("--zamanlama", default=None)
s.add_argument("--nefes", type=float, default=0.45, help="satır öncesi nefes payı, sn (vokal_isle.py --nefes)")
s.add_argument("--yerinde", type=float, default=3.0, help="bir yerin kendi kaydına verilen ek puan: nakarat 3'ün kaydı nakarat 3'te kalsın, "
               "ama aynı ezgideki başka yerin tekrarı bundan daha iyiyse (ör. sözü daha net) o gelsin")
s.add_argument("--kuyruk", type=float, default=0.9, help="satır sonundan sonra alınan pay, sn (vokal_isle.py --kuyruk): uzatılan son hece kesilmesin")
s.add_argument("--oktav_serbest", action="store_true", help="başka oktavda söylenmiş dosyaları da kullan (bilerek oktav çift sesi için)")
s.add_argument("--gecis", type=float, default=0.0, help="bölüm içinde komşu satırın kaydından en çok bu kadar puan düşük tekrar varsa "
               "onu al (kayıt, oda ve tını satır satır değişmesin; 0: kapalı, 6 öneri)")
s.add_argument("--fark", type=float, default=10.0, help="en iyiden en çok bu kadar puan düşük tekrar başka nakarata ana ses olabilir")
s.add_argument("--ek", default="", help="her --lead_kaydet çalıştırmasına eklenecek akort argümanları (ör. \"--ust 180 --esik 30 --kalan 10 --sertlik_nakarat 1.0 --son_serbest 1\")")
A = ap.parse_args()
(tara if A.komut == "tara" else sec)(A)
