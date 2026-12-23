# Kulüp prodüksiyonu: "Tabii" bir Spotify TR hiti gibi nasıl ses verir?

23 Aralık 2026. Soru: 110–132 BPM'lik Türkçe kulüp-pop hitleri (Hileli, AYRILIYORUZ, Umrumdışı, TRALALA, YIN YANG, Toz Pembe) ve dünyadaki hüzünlü kulüp hitleri ses ve aranjman olarak nasıl kurulu? Davul, bas, eşlik, pompa, denge, genişlik, ses yüksekliği ve enerji değişimleri ne? "Tabii" bölüm bölüm nasıl prodüksiyon edilmeli ki jenerik EDM ya da amatör YouTube beat'i gibi değil, bir Top 50 hiti gibi dursun?

Bu not şu notların üstüne kuruldu. Oradaki ölçümler burada yeniden yapılmadı; düzelen yerler belirtildi.

- [`hype_olcumu.md`](../Yapanlar%20nas%C4%B1l%20yap%C4%B1yor/hype_olcumu.md): BLOK3, Çakal ve Poizi'nin prodüksiyon parmak izi.
- [`dinleme_olcumu.md`](../Yapanlar%20nas%C4%B1l%20yap%C4%B1yor/dinleme_olcumu.md): kanal ölçümleri.
- [`muzigi_yapanlar.md`](../Yapanlar%20nas%C4%B1l%20yap%C4%B1yor/muzigi_yapanlar.md): künyeler (kim prodüksiyon yaptı, kim çaldı).
- [`akis_tempo.md`](../Tek%20%C5%9Fark%C4%B1%20analizi/akis_tempo.md): tempo ve ton.
- [`yapi_tiktok_dj.md`](yapi_tiktok_dj.md): "Tabii"nin 80 ölçülük bölüm haritası. Reçetedeki zamanlar oradan.

Kanıt işaretleri:

- **[Ö]:** bu çalışmada ölçüldü (kod ve çıktı aşağıda).
- **[V]:** sayfa açılıp okundu.
- **[S]:** yalnız arama sonucu özetinden biliniyor.
- **[Ç]:** benim çıkarımım.

## Özet (10 madde)

1. **Ölçüm, doğrusu bilinen taslakta sınandı.** Taslağın gerçek kanallarını yeniden ürettim; karışım bit bit aynı çıktı.
   - BPM hatası ≤ 0,12; vuruş fazı hatası ≤ 0,02 vuruş; pompa −5,0 dB ölçüldü (beklenen −4,0); es 0,1 sn içinde yakalandı.
   - Demucs'tan geçince iki hata çıktı: vuruş fazı yarım vuruş kaydı ve taslağın uzun kick'i bas kanalına, offbeat sub'ı davul kanalına gitti. Bu yüzden kanal dengesi ±5 LU şaşabiliyor. Hitlerin sayıları bu payla okunmalı (§2).
2. **120 BPM ve La minör onaylı.**
   - 4x4 Türkçe hitler 114–125 BPM: AYRILIYORUZ 120, Umrumdışı 116, Hileli 114. Dünya hüzünlü kulüp hitleri 117–127, ortanca 120,2 [Ö].
   - 6 Türkçe çekirdek şarkının 5'i minör. La (Dügah) klarnet ve kanun süslemeleri için doğal karar perdesi [Ç].
3. **Kick 4x4, ama her yerde değil.**
   - Türkçe çekirdekte 4x4 ölçü payı iTunes'un 30 sn'lik kesitlerinde %56, Spotify'ın 15 sn'lik kesitlerinde %19. Dünya önizlemelerinde %62. BLOK3 ve Poizi'de %2 [Ö].
   - Yani kıtada seyrek davul, nakarat ve drop'ta 4x4.
4. **Taslağın davulu hitlerden üç yerde ayrılıyor [Ö]:**

   | | Taslak | Hitler (ortanca) |
   |---|---|---|
   | Kick'in alt bölgesinin 10 dB düşmesi | 314 ms | 87–136 ms |
   | Ara vuruş hat'inin sönümü | 245 ms | 35–44 ms |
   | Hat sayısı (vuruş başına, drop) | 3,9 | 2,1–2,5 |

5. **Bas saf offbeat değil, kayıyor [Ö].**
   - Türkçe hitlerde basın ara vuruş ağırlığı ortanca +1,9 dB, en yüksek AYRILIYORUZ'da +7,7…+8,6. Taslakta +23…+34 dB.
   - Kayma Türkçe hitlerde 10 sn'de 1–2, dünya hitlerinde 0. Temel frekans 50–58 Hz.
6. **Pompa Türkçe 4x4 hitte güçlü, vokalde hiç yok [Ö].**
   - AYRILIYORUZ'un eşliği vuruşta 9–12 dB çukur yapıyor. Türkçe iTunes kesitlerinde ortanca −4,6 dB, dünya önizlemelerinde −0,7.
   - Vokal kanalında pompa −1,6…+0,6 dB, yani yok.
7. **Denge ve genişlik.** Karışıma göre kanal seviyeleri (LU) [Ö]:

   | | Vokal | Davul | Eşlik | Bas |
   |---|---|---|---|---|
   | Türkçe çekirdek | −4 | −6,5 | −8 | −8…−9 |
   | Dünya | −4,4 | −4,7 | −6,8 | −6,6 |

   - Türkçe eşlik geniş: yan/orta ≈ 0 dB. Karışımın tamamında yan/orta Türkçe çekirdekte −6…−8 dB, dünyada −11.
   - Taslak neredeyse mono: yan/orta −18 dB, drop'ta −31.
8. **Çalgı rengi: Türkçe hitte akustik, dünyada klavye [Ö, AST].**
   - 28 Türkçe şarkının eşlik kanalında en güçlü aile: 14'ünde gitar, 6'sında yaylı, 6'sında klavye ya da org.
   - Dünya örneklerinin 6'sından 5'inde klavye ya da synth.
   - AYRILIYORUZ "akordeon/org", TRALALA "gitar + akordeon", Toz Pembe ve Umrumdışı "keman" etiketli. Künyelerdeki İstanbul Strings kaydıyla da uyuşuyor.
   - Taslağın eşliği "Piano 0,18" etiketi alıyor. Karışımda "Pop music" değeri 0,001; Türkçe hitlerde 0,02–0,34.
9. **Spotify önizlemeleri kısılmış; gerçek masterlar çok yüksek.**
   - AYRILIYORUZ'un aynı 16 sn'si iTunes'ta −6,4 LUFS, Spotify önizlemesinde −13,4 LUFS: tam 7,0 dB fark [Ö].
   - Türkçe masterlar (30 sn kesit) −4,9…−7,6 LUFS, tepe−LUFS 5,8–8,4. Dünya hitleri −7,2…−10,4.
   - Taslak −14,0 LUFS, tepe−LUFS 12,6.
   - Öneri: −8…−9 LUFS, gerçek tepe ≤ −2 dBTP (Spotify'ın yüksek masterlar için önerisi).
   - `hype_olcumu.md`'deki "hitler −12,5 LUFS" sayısı kısılmış önizlemenin değeri, master değil [Ç].
10. **Reçete özeti (§6):**
    - **İmza:** Türk klarneti. Girişte tek başına; drop'ta naylon gitarla bir oktav altta ikili. Kırılmada 8 sn'lik serbest solo.
    - **Davul:** kısa ve tıklı house kick, ara vuruşta 60–70 ms'lik yarı açık hat. Yaylılar yalnız grup olarak; solo keman yok.
    - **Esler:** her nakaratın "Bizimkini mi? — Tabii" arasında 1 vuruşluk es, drop 1'den önce 2 vuruşluk es.
    - **Kabin filtresi:** yalnız kulüp yatağına (kick, bas, pad, kalabalık), 900 Hz'den başlar ve 4 ölçüde açılır. Vokale ve imzaya hiç dokunmaz.
    - **Seviyeler:** limitörlü masterda bölümler (giriş ve çıkış dışında) drop'a göre 0 ile −5 dB arasında. Fark yoğunlukta, ses yüksekliğinde değil.

## 1. Yöntem ve sınırlar

**Ses kaynakları**

- **Yerel 28 Spotify önizlemesi** ve Demucs kanalları (`dinle/prev`, `dinle/sep/htdemucs`). Çoğu 15–17 sn, bazıları 29–30 sn.
- **Yeni 10 iTunes önizlemesi** (30 sn, AAC ~270 kbps). Apple'ın açık iTunes Lookup API'siyle (`itunes.apple.com/lookup`) alındı; her dosya kendi boş klasöründe (`scratchpad/dlp_<ad>/`).
  - Türkçe: Hileli, AYRILIYORUZ, Umrumdışı, TRALALA.
  - Dünya:
    - Robyn – Dancing On My Own
    - Fred again.. & The Blessed Madonna – Marea (We've Lost Dancing)
    - John Summit & HAYLA – Where You Are
    - Lost Frequencies & Calum Scott – Where Are You Now
    - Zerb & Sofiya Nzau – Mwaki
    - Adam Port, Stryv & Malachiii – Move
  - Hepsi Demucs htdemucs ile 4 kanala ayrıldı.
- **Taslak:** `sarki3/out/tabii_taslak.wav`, ayrıca Demucs'tan geçirildi.

**Kod**

Kod `scratchpad/sarki3/arastirma_prod/kod/` içinde. Depodaki `olc.py`, `etiket.py` ve `parmak_izi.py`'den uyarlandı; depo kopyalarına dokunulmadı. İndirilen dosyaları okuyan her şey `python3 -I` ile çalıştı.

- `kulup_olc.py`: ana ölçüm.
- `ozet.py`, `kume.py`, `es_say.py`: tablolar.
- `hizala.py`: iki önizlemenin örtüşmesi.
- `etiket.py`, `etiket_ozet.py`: AST çalgı etiketleri.
- `vurus_olc.py`, `kick_bant.py`: yerel tek vuruş örnekleri.
- `taslak_kanal.py`, `dogrula.py`: doğrulama. `taslak_kanal.py`, `taslak.py`nin kopyasına gerçek kanalları ayrı yazan bir ek; `taslak.py`'ye dokunulmadı.

**Ölçüler**

Bütün ızgaralar 16 adımlık (16'lık nota). Davul ölçüleri davul kanalında yapıldı.

- **Tempo ve vuruş:**
  - BPM ve vuruş fazı, bant bant başlangıç akışı üzerinde tarak süzgeciyle bulundu (kick bandı ×3 ağırlıklı).
  - Ölçü başı chroma değişiminden bulundu. Yalnız açık olduğunda kullanıldı (en iyi aday ikinciden 1,5 kat güçlüyse); yoksa davul puanı kullanıldı.
- **Davul bantları:**
  - Kick: 30–130 Hz.
  - Çırpma/trampet: 400–2500 Hz. İlk denemede 1–4,5 kHz idi; taslağın koyu açık hat'ini çırpma sandı ve daraltıldı.
  - Hat: 4,5–11 kHz.
- **Ölçü sınıfları:**
  - **4x4:** dört vuruşun hepsinde kick.
  - **Düz:** 2 ve 4 güçlü, 1 zayıf.
  - **Yarım:** trampet 3'te baskın.
  - **Seyrek:** öbür desenler.
  - **Davulsuz:** davul en yüksek ölçünün 24 dB altında.
  - **(kısık):** davul en yüksek ölçünün 12 dB altında.
- **Çırpma 2-4 (dB):** 2. ve 4. vuruştaki 400–2500 Hz enerjisi ile 1. ve 3. vuruştaki arasındaki fark.
- **Hat ölçüleri:**
  - Hat ara vuruş (dB): "ve" adımları ile vuruş adımları arasındaki fark.
  - Sönüm: 4,5 kHz üstünün tepeden 10 dB düşme süresi.
- **Kick 10 dB:** davul kanalında 30–130 Hz gücünün tepeden 10 dB düşme süresi. `hype_olcumu.md`'deki "23 ms" başka bir yöntemle ölçüldü; sayılar yalnız bu notun içinde karşılaştırılmalı.
- **Bas ölçüleri:**
  - Bas ara vuruş (dB): bas kanalında ara vuruştaki seviye ile vuruştaki seviye arasındaki fark.
  - Doluluk: basın çaldığı zaman payı.
  - Kayma: 10 sn başına perde kayması (`parmak_izi.py` yöntemi).
- **Pompa (dB):** eşlik kanalının vuruştaki düşüşü ile ara vuruştaki düşüşü arasındaki fark. Negatif değer vuruşta çukur demek: ya sidechain ya da ara vuruşa çalınan akor.
- **Denge:** her kanalın K-ağırlıklı LUFS'u, karışıma göre LU olarak. Yan/orta oranı ayrıca.
- **Karışım:** LUFS (pyloudnorm), gerçek tepe (4× aşırı örnekleme), tepe−LUFS.
- **Olaylar:**
  - Ölçü ölçü seviyeler.
  - **Es:** davul+bas, önceki 2 vuruşun tepesinden 18 dB aşağı ve en az 1/16 sürüyor.
  - Filtre süpürmesi: yuvarlanma frekansında 2–8 vuruşta ≥ 1,5 oktav değişim.
- **Çalgı:** AudioSet AST etiketleyicisi (`dinle/model_ast`), eşlik kanalında ve karışımda.

**Sınırlar**

- **Önizleme kesittir; şarkının neresi olduğu bilinmiyor.**
  - AYRILIYORUZ'un Spotify kesiti iTunes kesitinin 11,8–27,8 sn'si (chroma benzerliği 0,98).
  - Öteki üç şarkıda kesitler örtüşmüyor ya da örtüşme bulunamadı.
  - Spotify kesitleri kısa ve kıtaya düşebiliyor; iTunes kesitlerinde nakarat ya da drop daha sık [Ç].
- **Simetrik 4x4'te ölçü başı 2 vuruş kayabilir.** Demucs'ta vuruş fazı yarım vuruş kayabilir (doğrulamada oldu); o zaman ızgara kayar, pompanın işareti döner.
  - Denetim: 4x4 şarkılarda kick'in vuruşta, bas ve hat'in ara vuruşta tutarlı çıkması. AYRILIYORUZ, Umrumdışı ve dört dünya şarkısında tutarlı.
- **Sayım hataları:**
  - Hat sayısı %30–70 fazla çıkıyor.
  - Süpürme bulucusu hitlerde güvenilir değil (taslakta riser'ı yarı büyüklükte buldu, davul süpürmesini kaçırdı). Hitlerde filtre açılımını ölçü seviyelerinden okudum (§3.4).
- **Telif:**
  - Gerçek şarkıların 16'lık desenleri, melodileri ve riffleri yazılmadı; yalnız sınıflar, sayılar ve istatistikler var.
  - §6'daki desenler türün genel kalıpları; bizim yazdığımız.
- **Engeller (aşılmadı):**
  - Medyascope (Hileli haberi): 403.
  - Halk TV (Umrumdışı haberi): 403.
  - NPR'ın Robyn söyleşi dökümü: 503.
  - promobile.ie (sad banger tanımı): 404.
  - Rolling Stone MENA'nın İstanbul sayfası başka adrese yönlendirdi; izlenmedi.
- **İndirme sorunları:**
  - iTunes aramaları bir süre boş döndü (hız sınırı). 6 sn arayla yeniden denendi; bu bir engel aşma değil.
  - AYRILIYORUZ indirmesi yarıda kesildi; aynı klasöre curl ile bir kez yeniden indirildi.

## 2. Doğrulama: ölçüm taslakta ne kadar şaşıyor?

Taslağın doğrusu `taslak.py`'de belli:

- 120 BPM.
- Kick her vuruşta.
- Çırpma 2 ve 4'te.
- Açık hat ara vuruşta.
- Sub ara vuruşta, 0,24 sn.
- Pluck ve pad sidechain'li: 1 − 0,55·e^(−t/0,09).
- Kulüp bus'ında filtre:
  - Girişte LPF 650 Hz, nakaratta 380 Hz.
  - 22,0–23,75 sn arasında 380 Hz'den 18 kHz'e açılıyor.
  - 23,75–24,0 sn arası sessizlik (es).

`taslak_kanal.py` gerçek kanalları ayrı yazdı. Yeniden üretilen karışım orijinalle bit bit aynı (en büyük fark 0,0).

| Ölçü | Doğrusu | Gerçek kanallarla ölçülen | Demucs kanallarıyla ölçülen | Sonuç |
|---|---|---|---|---|
| BPM | 120 | 120,00–120,12 | 119,98–120,08 | hata ≤ 0,12 |
| Vuruş fazı | — | ≤ 0,02 vuruş | −0,48 vuruş | Demucs'ta yarım vuruş kayması riski |
| Kick deseni | her vuruşta | doğru (4x4 0,88–0,94) | ölçü başı zorlansa da yanlış: kick ara vuruşta göründü | Demucs uzun kick'i basa, kısa sub'ı davula koydu |
| Çırpma 2-4 | 2 ve 4'te | +2,5…+4,4 dB | +12,7 dB (faz zorlanınca) | yön doğru, büyüklük güvenilmez (kick ve açık hat örtüyor) |
| Ara vuruş açık hat sönümü | uzun açık hat | 234–245 ms (öbür adımlar 54–68) | 244–250 ms (faz doğruysa) | güvenilir |
| Hat / vuruş (drop) | 3 | 3,94 (+%31) | 4,8–5,1 (+%60–70) | fazla sayıyor |
| Bas ara vuruş | saf offbeat | +23…+34 dB; doluluk 0,47 (doğrusu 0,48) | +0,4 dB; doluluk 0,98 | Demucs'ta yanlış (kanal değişimi) |
| Bas kayma | 0 | 0 | 6–19 / 10 sn | kick'in perde düşüşü bas kanalına sızınca kayma sanılıyor |
| Pompa (eşlik) | ≈ −4,0 dB drop ve girişte, 0 nakaratta | −5,0…−5,2 / −5,1 / −0,4 | −4,8 / −4,6 / −0,7 (faz zorlanınca); serbest fazda +4,6 | ±1 dB; faz yanlışsa işaret döner |
| Es | 23,75 sn, 0,5 vuruş | 23,86 sn, 0,25 vuruş | 23,87 sn, 0,25 vuruş | yeri ±0,1 sn; uzunluk yarım ölçülüyor (sönümlü kesim) |
| Filtre süpürmesi | 22,0–23,75 sn, 5,6 oktav | eşlikte 22,49 sn, 2 vuruş, 2,9 oktav | aynı | yer yaklaşık, büyüklük yarıya iniyor; davuldaki kaçtı |
| Denge (drop) | davul −3,2, bas −8,2, eşlik −4,4 LU | aynı | −7,9 / −3,2 / −5,0 | Demucs'ta ±5 LU |
| Çalgı (AST) | piyano, pluck, pad, klarnet | eşlik: Piano 0,08 | eşlik: Piano 0,18, Flute 0,05, Clarinet 0,03 | ana çalgıyı doğru buluyor |

**Taslak için dersler [Ö]**

1. **Kick bas gibi davranıyor.** Taslağın kick'i (SampleRadar `Kick_03`) tek başına ölçüldüğünde alt bölgesi 482 ms'de 10 dB düşüyor. Enerjisinin tamamı 130 Hz'in altında, 1–5 kHz tıkı yok. Demucs onu bas kanalına koydu.
   - Hitlerde kick'in alt bölgesi ortanca 87–136 ms'de düşüyor (§3).
   - Kısa, tıklı bir kick hem hit gibi durur hem Demucs'la denetlenebilir [Ç].
2. **Uzun filtre davulu siliyor.** Giriş ve nakarat boyunca 16 ölçü, bütün kulüp bus'ında 380–650 Hz alçak geçiren var.
   - Demucs bu bölümde davul kanalını −57…−44 LU buldu: davul tını olarak "yok", bas sanılıyor.
   - Dinleyici için de groove kaybolur [Ç].
3. **Taslak neredeyse mono.** Yan/orta oranı karışımın bütününde −17,9 dB, drop'ta −31, girişte −29. Hitlerde karışımın bütünü −6…−11 dB (§3.2).
4. **Piyano baskın.** AST taslağın eşliğine "Piano 0,18" diyor. Ölçülen 38 kesitin hiçbirinde piyano bu kadar yüksek değil; en yüksek Mwaki, 0,14.
   - Karışımın en üst etiketleri "Piano / Keyboard / Background music"; "Pop music" 0,001.
   - Türkçe hitlerin karışımlarında "Pop music" 0,02–0,34, piyano ≤ 0,003.
5. **Ses seviyesi:** −14,0 LUFS, tepe−LUFS 12,6. Hitlerin masterları çok daha sıkıştırılmış (§3.6).

## 3. Ölçümler [Ö]

### 3.1 Ritim ve bas

"Spotify" satırları yerel 15–30 sn'lik kesitler, "iTunes" satırları 30 sn'lik kesitler. Aynı şarkının iki kesiti çoğu zaman farklı bölümlere düşüyor.

| Şarkı | BPM | 4x4 ölçü | Çırpma 2-4 dB | Hat ara vuruş dB | Hat / vuruş | Ara vuruş hat sönümü ms | Kick 10 dB ms | Bas ara vuruş dB | Bas doluluk | Kayma / 10 sn | Pompa (eşlik) dB |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Hileli (Spotify) | 114 | 0/7 | +9,6 | −15,9 | 1,81 | 25 | 87 | +1,1 | 0,47 | 0,59 | −1,3 |
| Hileli (iTunes) | 114 | 4/13 | +8,1 | −6,7 | 2,34 | 70 | 160 | −0,2 | 0,41 | 1,33 | −6,2 |
| AYRILIYORUZ (Spotify) | 120 | 7/7 | +3,3 | −2,9 | 2,90 | 36 | 122 | +8,6 | 0,79 | 2,49 | −9,1 |
| AYRILIYORUZ (iTunes) | 120 | 13/14 | +3,6 | −1,9 | 2,75 | 35 | 128 | +7,7 | 0,81 | 1,67 | −12,1 |
| Umrumdışı (Spotify) | 116 | 3/8 | +8,0 | +3,6 | 2,81 | 60 | 46 | +1,2 | 0,88 | 1,21 | −0,8 |
| Umrumdışı (iTunes) | 116 | 12/14 | +3,8 | +5,4 | 2,68 | 44 | 145 | +3,9 | 0,59 | 2,34 | −3,0 |
| TRALALA (Spotify) | 125 | 0/7 | +8,7 | −0,3 | 1,74 | 29 | 46 | −0,4 | 0,87 | 0,66 | +0,3 |
| TRALALA (iTunes) | 125 | 2/14 | +2,7 | −0,7 | 2,16 | 32 | 107 | −1,0 | 0,44 | 3,00 | +3,6 |
| YIN YANG (Spotify) | 130 | 0/15 (7 yarım) | −19,1 | +0,3 | 1,14 | 35 | 93 | 0,0 | 0,87 | 1,02 | +0,4 |
| Toz Pembe (Spotify) | 130 | 1/15 | +1,6 | −2,7 | 2,38 | 49 | 151 | +1,5 | 0,53 | 2,04 | −4,8 |
| BLOK3 – Kayıp Kalp | 117 | 0/8 | +6,3 | −4,9 | 1,53 | 17 | 93 | +1,0 | 0,74 | 0 | +0,7 |
| BLOK3 – Kırgınım | 100 | 0/7 | +8,1 | −3,3 | 2,26 | 61 | 64 | +0,3 | 0,35 | 0,52 | +1,2 |
| Poizi – UYUYAMADIN DİMİ? | 129 | 0/7 | −8,3 | −12,2 | 2,28 | 200 | 64 | +0,4 | 0,79 | 0 | −1,2 |
| Poizi – Başımda Belalar | 117 | 1/8 | +12,6 | −8,1 | 3,12 | 32 | 87 | +1,9 | 0,76 | 0,61 | +3,0 |
| Robyn – Dancing On My Own | 117 | 12/14 | +1,0 | −23,8 | 1,89 | 29 | 131 | +3,4 | 0,88 | 0 | −2,5 |
| Fred again.. & The Blessed Madonna – Marea | 123 | 10/14 (kısık) | +2,4 | −8,1 | 1,56 | 52 | 55 | −6,8 | 0,07 | 0 | +6,4 |
| John Summit & HAYLA – Where You Are | 127 | 6/14 | +9,4 | +5,6 | 2,97 | 58 | 41 | +2,2 | 0,32 | 0 | −0,4 |
| Lost Frequencies & Calum Scott – Where Are You Now | 121 | 15/15 | +8,1 | −1,5 | 1,97 | 60 | 215 | +1,5 | 0,66 | 2,67 | −8,2 |
| Zerb & Sofiya Nzau – Mwaki | 119 | 4/14 | +2,2 | +7,4 | 3,45 | 36 | 110 | 0,0 | 0,56 | 0 | −0,3 |
| Adam Port, Stryv, Malachiii – Move | 119 | 5/13 | +1,0 | −0,2 | 4,00 | 29 | 64 | −11,3 | 0,42 | 0,67 | −1,0 |
| **Tabii taslağı (gerçek kanallar, drop)** | 120 | 4/4 | +3,6 | +8,8 | 3,94 | **245** | **314** | **+34,2** | 0,47 | 0 | −5,0 |

**Okuma**

- **AYRILIYORUZ en "house" olan.**
  - İki kesitte de neredeyse bütün ölçüler 4x4.
  - Bas belirgin biçimde ara vuruşta (+7,7…+8,6 dB) ama dolu (0,8): saf offbeat değil, uzun notalar ara vuruşta vurgulanıyor [Ç].
  - Eşlik vuruşta 9–12 dB çukur yapıyor. AST eşliği "akordeon/org" diye etiketliyor; ya sidechain ya da ara vuruşa çalınan org/akordeon akoru. Kulakta ikisi de aynı "nefes alan" etkiyi verir [Ç].
- **Umrumdışı:** 30 sn'lik kesitte 14 ölçünün 12'si 4x4. Hat ara vuruşta vurgulu (+5,4 dB), ama kısa (44 ms). Pompa hafif (−3,0).
- **Hileli:** 4x4 yalnız bir kısımda. Çırpma 2-4'te çok belirgin (+8…+10 dB), hat ara vuruşta değil, pompa sözsüz arada var (−6,2). Bas offbeat değil (−0,2…+1,1).
- **TRALALA:** 4x4 az; hat 16'lıkları görece yoğun. AST karışıma "Afrobeat 0,20" diyor.
- **YIN YANG** yarım zaman (trampet 3'te, +20,9 dB). **Toz Pembe** kesik kesik.
- **Ortak nokta:** ara vuruş hat'i hiçbir hitte uzun değil. Türkçe ortanca 35–40 ms, dünya 44 ms, en uzun 70 ms (Hileli). İstisnalar UYUYAMADIN (200 ms) ve Döndüm (bütün adımlarda 280 ms; uzun bir ride ya da shaker).
- **Taslağın ayrıldığı yerler:**
  - Ara vuruş hat'i 245 ms: hitlerin 4–6 katı.
  - Kick'in alt bölgesi 314 ms.
  - Bas ara vuruş ağırlığı +34 dB: hiçbir hitte yok.
  - Bu üçü birlikte taslağa "makine" ve "arcade" sesi veriyor olabilir [Ç].

### 3.2 Ses, denge ve genişlik

| Şarkı | LUFS | Gerçek tepe dBTP | Tepe−LUFS | Davul LU | Bas LU | Eşlik LU | Vokal LU | Eşlik yan/orta dB | Eşlik ağırlık merkezi Hz |
|---|---|---|---|---|---|---|---|---|---|
| Hileli (Spotify) | −13,4 | −4,9 | 8,6 | −9,6 | −9,2 | −7,4 | −3,4 | +3,8 | 1357 |
| Hileli (iTunes) | −4,9 | +0,8 | 5,8 | −6,5 | −7,7 | −6,8 | −2,7 | +4,7 | 1078 |
| AYRILIYORUZ (Spotify) | −13,4 | −4,2 | 9,2 | −6,4 | −9,2 | −6,8 | −5,6 | −2,0 | 1133 |
| AYRILIYORUZ (iTunes) | −6,5 | +0,7 | 7,3 | −6,8 | −8,9 | −6,8 | −5,2 | −2,8 | 1006 |
| Umrumdışı (Spotify) | −13,8 | −4,8 | 9,0 | −6,6 | −11,0 | −9,7 | −3,9 | −0,3 | 1047 |
| Umrumdışı (iTunes) | −7,6 | +0,8 | 8,4 | −4,8 | −8,1 | −11,3 | −4,2 | −1,3 | 863 |
| TRALALA (Spotify) | −14,0 | −5,4 | 8,6 | −8,5 | −8,4 | −6,3 | −4,0 | +2,7 | 485 |
| TRALALA (iTunes) | −5,7 | +2,0 | 7,7 | −6,5 | −5,5 | −8,8 | −3,8 | +2,0 | 611 |
| YIN YANG (Spotify) | −13,8 | −4,4 | 9,4 | −4,6 | −3,9 | −11,9 | −6,0 | −8,4 | 171 |
| Toz Pembe (Spotify) | −13,7 | −4,5 | 9,2 | −4,6 | −10,8 | −11,6 | −3,7 | −1,1 | 701 |
| BLOK3 – Kayıp Kalp | −12,2 | +1,4 | 13,6 | −1,7 | −11,2 | −8,9 | −5,5 | −2,8 | 739 |
| Poizi – UYUYAMADIN DİMİ? | −13,3 | −4,5 | 8,8 | −6,6 | −13,2 | −11,3 | −2,7 | −3,8 | 765 |
| Robyn – Dancing On My Own | −7,9 | +0,8 | 8,7 | −5,0 | −4,9 | −15,7 | −4,3 | +0,4 | 461 |
| Fred again.. & The Blessed Madonna – Marea | −10,4 | 0,0 | 10,4 | −9,8 | −5,1 | −6,0 | −2,3 | −0,3 | 536 |
| John Summit & HAYLA | −7,2 | +0,5 | 7,6 | −3,9 | −8,7 | −6,6 | −4,5 | −2,1 | 722 |
| Lost Frequencies & Calum Scott | −8,3 | +0,1 | 8,4 | −4,6 | −6,5 | −8,5 | −5,2 | −4,9 | 469 |
| Zerb & Sofiya Nzau | −9,4 | +0,2 | 9,7 | −3,9 | −9,4 | −5,6 | −1,2 | −6,6 | 305 |
| Adam Port, Stryv, Malachiii | −9,7 | −0,7 | 9,0 | −4,7 | −6,6 | −7,0 | −5,3 | −4,1 | 365 |
| **Tabii taslağı** | −14,0 | −1,4 | 12,6 | −3,2 (drop) | −8,2 (drop) | −4,4 (drop) | — | **−25,3 (drop)** | 645 |

**Okuma**

- **Vokal önde.** Türkçe hitte vokal −3,4…−5,6 LU, BLOK3 ile aynı. Davul dünya hitlerinden yaklaşık 2 LU geride (−6,5'e karşı −4,7), bas 2 LU geride.
- **Eşlik geniş.**
  - Hileli ve TRALALA'da eşliğin yan sinyali orta sinyalden güçlü (+2…+4,7 dB): çift taraflı gitar, yaylı ya da geniş pad [Ç].
  - Vokal ortada: Türkçe hitlerde yan/orta −7…−8 dB.
  - Taslağın eşliği drop'ta −25 dB, yani tek bir noktadan çalıyor.
- **Eşlik parlaklığı.** Türkçe hitlerin eşliği daha parlak (ağırlık merkezi ortanca ~900 Hz), dünya örneklerininki daha koyu (~465 Hz). Taslağınki ~600–645 Hz.

### 3.3 Küme ortancaları

Çeyrekler arası aralıklar `kume.py` çıktısında.

| Ölçü | TR çekirdek, iTunes (n=4) | TR çekirdek, Spotify (n=6) | TR öbür 110–132 (n=13) | BLOK3 + Poizi (n=8) | Dünya (n=6) | Taslak |
|---|---|---|---|---|---|---|
| BPM | 118 | 122,5 | 124 | 107,5 | 120,2 | 120 |
| 4x4 ölçü payı | %56 | %19 | %9 | %2 | %62 | drop'ta %100 |
| Çırpma 2-4 dB | +3,7 | +5,7 | −0,2 | +5,8 | +2,3 | +3,6 |
| Hat ara vuruş dB | −1,3 | −1,5 | −0,6 | −5,6 | −0,9 | +8,8 |
| Hat / vuruş (ölçülen; gerçeği ~%30 az) | 2,51 | 2,09 | 1,81 | 2,33 | 2,47 | 3,94 |
| Ara vuruş hat sönümü ms | 39,5 | 35,5 | 52 | 57,5 | 44 | 245 |
| Kick 10 dB ms | 136 | 90 | 81 | 71 | 87 | 314 |
| Bas ara vuruş dB | +1,9 | +1,2 | +0,6 | +0,4 | +0,8 | +34 |
| Bas doluluk | 0,52 | 0,83 | 0,72 | 0,75 | 0,49 | 0,47 |
| Bas kayma / 10 sn | 2,0 | 1,1 | 1,7 | 0,5 | 0,0 | 0 |
| Bas temel frekans Hz | 51,6 | 50,1 | 51,9 | 47,7 | 57,8 | 55 |
| Pompa, eşlik dB | −4,6 | −1,1 | −0,1 | −1,2 | −0,7 | −5,0 |
| Pompa, vokal dB | −1,6 | −0,1 | +0,6 | −0,1 | −0,8 | — |
| Davul / bas / eşlik / vokal LU | −6,5 / −7,9 / −7,8 / −4,0 | −6,5 / −9,2 / −8,6 / −4,0 | −6,6 / −7,6 / −9,4 / −3,9 | −4,2 / −9,6 / −9,3 / −4,1 | −4,7 / −6,6 / −6,8 / −4,4 | −3,2 / −8,2 / −4,4 / — |
| Eşlik yan/orta dB | +0,4 | −0,7 | −1,1 | −3,3 | −3,1 | −25,3 |
| Karışım yan/orta dB | −8,2 | −6,3 | −10,8 | −10,7 | −10,7 | −17,9 (drop −31) |
| LUFS | −6,1 | −13,8 (kısılmış) | −13,0 | −13,0 | −8,9 | −14,0 |
| Tepe−LUFS | 7,5 | 9,1 | 10,0 | 12,6 | 8,9 | 12,6 |

### 3.4 Enerji olayları: ölçü ölçü seviyeler

Seviyeler kesitin ortanca karışım seviyesine göre (K-ağırlıklı dB). Limitörlü masterlarda toplam seviye neredeyse düz kalıyor; bölüm farkını kanallar yapıyor.

**Türkçe çekirdek**

- **Hileli (iTunes kesiti):**
  - İlk 8 ölçüde vokal var. Davul −8…−11, eşlik −15…−19.
  - Son 5 ölçüde vokal yok ya da çok kısık (−9…−46): davul −4,5'e çıkıyor (+5 dB), eşlik −7…−9'a çıkıyor (+8…+10 dB), bas aynı.
  - Toplam ise 1,5–2,5 dB **düşüyor**. Yani sözsüz ara (drop), çalgıyı vokalin boşalttığı yere koyuyor; daha yüksek değil.
  - `yapi_tiktok_dj.md`'deki "0:57–1:12 sözsüz ara" muhtemelen bu [Ç].
- **AYRILIYORUZ (iTunes):** 14 ölçünün hepsi ±0,5 dB içinde, 13'ü 4x4. Düz akan, DJ'e uygun bir groove; bu kesitte drop yok.
- **Umrumdışı (iTunes):**
  - 15. saniyede eşlik −20'den −10'a çıkıyor (+10 dB, bölüm değişimi).
  - Tam o ölçüde davul −4,5'ten −7,6'ya iniyor: tek ölçülük bir geçiş.
  - Sonra 4x4 sürüyor.
- **TRALALA (iTunes):**
  - 2,55. saniyede 1,5 vuruşluk tam es (−19,9 dB).
  - 19–25. saniyelerde 2–3 ölçü boyunca davul ve bas yok (−37…−58), vokal sürüyor; sonra groove dönüyor.
- **YIN YANG (Spotify):** 4,4–19 sn arası 8 ölçü davulsuz (bas ve vokal var), sonra yarım zaman davul dönüyor.
- **PAPİLO:** 4–8 ölçüde bir, bir ölçülük davulsuz boşluk.

**Dünya**

- **Marea:**
  - 12 ölçü boyunca davul kısık (−16…−17) ve bas yok (−56).
  - Sonra 1 ölçü neredeyse yalnız vokal (davul −60, eşlik −29).
  - Drop'ta davul −2,3'e çıkıyor (+14 dB), bas geliyor. Toplam yalnız +1…+3 dB artıyor.
- **John Summit & HAYLA:**
  - 8 ölçü bassız. Bu sürede davul −28'den −11'e yavaş yavaş yükseliyor: filtreli ya da kısık davul açılıyor.
  - Drop'ta davul −0,6; toplam yaklaşık +3,5 dB.
- **Mwaki:**
  - 8 ölçü kısık perküsyon (−18).
  - Sonra 2 ölçü toplamda −10 dB: yalnız eşlik kalıyor.
  - Ardından drop: davul −1,6, bas −6,6.
- **Move:** bas 3 ölçüde −56 → −33 → −26 → −6: bas üzerinde filtre açılımı.
- **Lost Frequencies & Calum Scott:**
  - Bütün kesit 4x4.
  - Eşlik 6 ölçüde −34'ten −8'e çıkıyor (yeni çalgı giriyor).
  - Her 2 ölçüde bir, cümle sonunda 0,25–0,5 vuruşluk kesik var (−9…−11 dB).
- **Robyn:** 2 ölçü davulsuz, bas sürüyor; sonra davul geri geliyor.

**Taslak**

- Gerçek kanallarda giriş −6, nakarat −1…0, drop +4…+6 dB: 12 dB'lik bir yelpaze.
- Masterlı karışımda giriş −4,9, nakarat −0,6…+0,8, drop +2,3…+3,5: drop'a göre giriş −8, nakarat −3.
- Hitlerde bölümler arası fark 1–4 dB. Tek istisna kısa boşluklar: Mwaki'de −10.

### 3.5 Es sayımı

"Es": davul ve bas 0,5–2 vuruş susuyor ve toplam ≤ −6 dB düşüyor (`es_say.py`).

| Şarkı (kesit) | Es | Not |
|---|---|---|
| TRALALA (iTunes, 30 sn) | 3 | biri 1,5 vuruş, −19,9 dB |
| Hileli, AYRILIYORUZ, Umrumdışı (iTunes, 30 sn) | 0 | düz akış |
| Toz Pembe (Spotify, 29 sn) | 7 | kesik kesik aranjman, 0,5–1 vuruş, −6…−9 dB |
| Lost Frequencies (30 sn) | 3 | her 2 ölçüde 0,5 vuruş, −9…−11 dB, düzenli |
| Marea (30 sn) | 5 + 1 | build'deki kesikler −7,5…−8,8; drop'un içinde bir 0,75 vuruşluk −18,7 dB |
| BLOK3 – Sebebi Yar (20 sn) | 4 | 1,25 vuruş, −6…−8 dB |
| Öteki 26 kesit | 0–2 | |

Esler iki biçimde kullanılıyor:

- **Tek ve derin:** bölüm girişinde 1–2 vuruş, −18…−20 dB (TRALALA, Marea).
- **Düzenli ve sığ:** cümle sonu nefesi, 0,5 vuruş, −10 dB (Lost Frequencies).

Kullanıcının sevdiği "doğru yerde es" birincisi [Ç].

### 3.6 Çalgı etiketleri (AST, eşlik kanalı)

| Aile (en güçlü etiket) | 28 Türkçe şarkı | 6 dünya şarkısı |
|---|---|---|
| Gitar (gitar, akustik, strum) | 14 | 0 |
| Yaylı (keman, yaylı grup, çello) | 6: Hileli, Toz Pembe, Çok Güzel Gülüyorsun, Gonca Mualla, Akila, VEDA BUSESİ | 1 (Move, zayıf) |
| Klavye / org / synth | 6: AYRILIYORUZ, Umrumdışı (yaylıyla başa baş), YIN YANG, PIONEER, Gözler (org 0,21), KUSURA BAKMA | 5 |
| Kanun benzeri ("Zither") | 1 (Karaca 0,06); TRALALA, UYUYAMADIN ve Başımda Belalar'da ikinci sırada (0,04–0,06) | 0 |
| Nefesli | 1 (Ali Cabbar, saksafon 0,02; Aklın Hep Bende'de klarnet 0,016) | 0 |

**Çekirdek şarkılarda en güçlü etiketler (iTunes kesitlerinde daha net)**

| Şarkı | Etiketler |
|---|---|
| AYRILIYORUZ | Accordion 0,29, Organ 0,17 |
| TRALALA | Guitar 0,29, Acoustic guitar 0,12, Accordion 0,12 |
| Toz Pembe | Violin 0,14 |
| Umrumdışı | Violin 0,08, Guitar 0,06, String section 0,03 |
| Hileli | Violin 0,03, Guitar 0,03 |

- Hileli'nin genel etiketleri "Insect / Fly" çıkıyor. AST vızıltılı synth'lere böyle diyor; Lost Frequencies'te de aynı [Ç].
- Künye denetimi: `muzigi_yapanlar.md`'ye göre İstanbul Strings AYRILIYORUZ, Umrumdışı ve Toz Pembe'de çalıyor. Bunların ikisinde keman etiketi öne çıkıyor.

**Karışım etiketleri**

- Türkçe çekirdek "Pop music" alıyor (0,02–0,34; en düşük YIN YANG, onda "Electronic music" 0,09 önde).
- Umrumdışı ve TRALALA "Afrobeat / Music of Africa" (0,10–0,20) alıyor; afro-house rengi.
- Dünya örnekleri "Electronic / House / Dance music" alıyor.
- Taslak "Piano / Keyboard / Background music" alıyor; "Pop music" 0,001, piyano 0,057 (hitlerde ≤ 0,014).

### 3.7 Ses yüksekliği: Spotify önizlemesi master değil

- **AYRILIYORUZ:** Spotify kesiti, iTunes kesitinin 11,8–27,8 sn'siyle aynı ses. iTunes'ta bu 16 sn −6,42 LUFS (tepe 0,0 dBFS); Spotify önizlemesinde −13,42 LUFS (tepe −4,5 dBFS).
  - Fark tam 7,0 dB: Spotify önizlemesi normalizasyonla kısılmış [Ö].
  - Şarkının bütününün ~−7 LUFS olduğunu gösteriyor [Ç].
- **Spotify kesitleri normalize görünüyor.** Türkçe çekirdeğin bütün Spotify kesitleri −13,4…−14,0 LUFS'ta, gerçek tepe −4,2…−5,4 dBTP'de. Modern bir masterda bu tepe değeri ancak kısılmayla olur.
  - Bazı kesitler kısılmamış: Saygımdan −7,3, Döndüm −8,3.
- **Master değerleri (iTunes kesitleri):**
  - Türkçe: −4,9 (Hileli), −6,5, −7,6, −5,7 LUFS. Tepe−LUFS 5,8–8,4. Gerçek tepe +0,7…+2,0 dBTP (AAC çözümünde taşma).
  - Dünya: −7,2…−10,4 LUFS, tepe−LUFS 7,6–10,4.
  - Türkçe hitler dünya örneklerinden 1,5–3 dB daha yüksek basılmış.
- **Önceki notlara düzeltme:** `hype_olcumu.md`'deki "mix −12,5 LUFS (−13,4…−10,2), tepe−LUFS 11,5" Spotify önizlemelerinden ölçüldü. Bu, kısılmış dinleme seviyesini gösterir, masterı göstermez [Ç].

## 4. Web kaynakları

### 4.1 Türkçe hitleri kim, nasıl yaptı?

- **Hileli:**
  - [Yenibakış](https://www.yenibakishaber.com/manifest-ajda-pekkan-hileli-sarkisini-kim-yazdi-manifest-hileli-sarki-sozleri) [V]:
    - "söz ve müziği Ateş Atilla imzası taşıyor"
    - "Şarkının prodüktörlüğünü Nushadow üstlenirken"
    - "mix ve mastering çalışmaları Utku Ünsal tarafından gerçekleştirildi"
  - [Türkiye Today](https://www.turkiyetoday.com/culture/turkish-superstar-ajda-pekkan-joins-girl-group-manifest-for-hileli-crossover-3219614) [V] prodüktör adı vermiyor.
  - [Euronews](https://tr.euronews.com/2026/09/08/spotify-turkiyede-2026-yazinin-en-cok-dinlenen-sarkisi-hileli) [V]: 2026 yazının Spotify Türkiye'de en çok dinlenen şarkısı.
  - Nushadow'la prodüksiyon söyleşisi bulamadım. Medyascope haberi 403.
- **manifest:** [Milliyet Pazar](https://www.milliyet.com.tr/pazar/manifestin-toz-pembe-dunyasina-daldik-7633494) [V].
  - Yavuz Hakan Tok: "Manifest öncelikle hafif, uçucu, rahatlatıcı ve eğlendirici şarkılarıyla kocaman bir boşluğu doldurdu."
  - Mehmet Tez grubu "yeni nesil girlband'lerin Türkiye versiyonu" olarak anlatıyor.
  - Prodüksiyon ayrıntısı yok.
- **Umrumdışı:** [Gazete Birlik, 12 Aralık 2026](https://www.gazetebirlik.com/magazin/86-milyonluk-sarkiya-telif-soku-mabel-matize-sorusturma/1128162) [V]: "Altyapının kendisine ait olduğunu öne süren aranjör Bahti Sutekin'in suç duyurusu üzerine savcılık soruşturma başlattı."
  - Bu hitte "altyapı" ayrı bir emek ve hak olarak görülüyor. Bizim için ders: altyapıdaki her sesin ve desenin kaynağı ve lisansı yazılı olmalı (`muzik/LISANSLAR.md` bunu zaten yapıyor) [Ç].
- **Zeki Arkun (AYRILIYORUZ ve VEDA BUSESİ'nin sanatçısı; Toz Pembe'nin ortak prodüktörü):** [Hürriyet Pazar söyleşisi](https://www.hurriyet.com.tr/kelebek/hurriyet-pazar/z-kusagi-olarak-cok-hisliyiz-43164665) [S]: gitar, rock, klasik ve flamenko geçmişi var.
  - Teknik prodüksiyon söyleşisi bulamadım.
  - Elber Tutkus (TRALALA, Toz Pembe) için de bulamadım.
- **Sonuç:** Türkçe hitlerin prodüktörleri tekniklerini anlatmıyor. Bu yüzden §3'teki ölçüm tek elimizdeki veri.

### 4.2 Hüzünlü dans (sad banger) nasıl kuruluyor?

- **Robyn, "Dancing On My Own":** [Grammy.com](https://grammy.com/news/robyn-dancing-on-my-own-impact-legacy) [V].
  - Şarkının "now-iconic juddering synths"ından söz ediyor. Temposunu yürüme hızına bağlıyor.
  - "Crying at the discotheque" geleneğine yerleştiriyor.
  - Ortak yazar Patrik Berger'e göre "I Will Survive" tarzı güçlenme hikâyesinden bilerek kaçındılar. Akorlar, altyapı ve ezgi çabuk geldi, sözler haftalar sürdü.
  - Ayrıca bkz. [Far Out](https://faroutmagazine.co.uk/dancing-on-my-own-decoding-robyns-masterpiece-it-kept-getting-better/).
  - Ölçümde: 117 BPM, 14 ölçünün 12'si 4x4, eşlik −15,7 LU (çok geride), bas ve davul öne çıkıyor (§3.2).
- **Sad banger tanımı** (BBC'den Mark Savage, arama özetinden) [S]: "a song whose instrumental sets you up for good times, only to sucker punch your heart with lyrics…". Kaynak sayfa (promobile.ie) 404.
  - "Tabii"nin sözü buna tam uyuyor: groove pistte, hikâye kabinde [Ç].
- **Fred again..** ([MusicRadar, prodüksiyon hileleri](https://www.musicradar.com/artists/the-best-feeling-is-when-you-play-back-the-thing-youve-made-that-day-and-you-actually-feel-good-about-it-thats-the-drug-im-chasing-every-day-unlocking-the-production-tricks-that-fred-again-swears-by)) [V]:
  - "side chain compression is a key aspect of Fred's sound"
  - Pompa yankı dönüşünde de var.
  - Cümle sonlarında uzun (≈10 sn) yankı gönderileri otomasyonla açılıyor.
  - Vokal cümleleri "deconstructed, processed and rearranged", formant kaydırma, bulunmuş sesler.
- **Fred again.. tarzı parça** ([MusicRadar](https://www.musicradar.com/news/make-a-fred-again-style-track-free-samples)) [V]:
  - Ortam fonu, "simple four-to-the-floor kick", sidechain'li shaker ve tef, swing'li 16'lıklar.
  - Sidechain'li 808 benzeri bas.
  - Basit 4 ölçülük piyano; piyanonun bas notalarını izleyen 16'lık pluck.
  - Kesik vokal; riser, downer ve gürültü de sidechain'li.
- **Melodik house** ([EDMProd](https://www.edmprod.com/how-to-make-melodic-house/)) [V]:
  - 124 BPM, 16 ölçülük bölümler.
  - Kick'e tık katmanı; sidechain kick'in kısa bir kopyasından.
  - Bas uzun notalar ve kick vuruşlarında değişiyor.
  - 16 ölçü tutulan bir Am7 pad, LFO'lu filtre.
  - 3/16 gecikmeli arp; kapalı hat her ara vuruşta, çırpma 2 ve 4'te.
  - Arama özetlerinden [S]:
    - Sidechain 4:1, 0,3 ms atak, 90 ms bırakma, 4–6 dB kazanç düşüşü.
    - Breakdown boyunca filtre 200 Hz'den 20 kHz'e.
    - "Üçlüyü bir oktav yukarı al, beşliyi çıkar" (geniş akor dizilişi).
- **Breakdown ve drop** ([Attack Magazine](https://www.attackmagazine.com/technique/the-breakdown/what-is-the-recipe-for-an-effective-breakdown/)) [V]:
  - Hayden James "Good Life": "Everything else cuts out two beats early in the 24th bar"; "the riser ends with a faller".
  - HI-LO "Kronos": "The only drum element left when the breakdown starts is the clap"; basın "lows have been cut"; drop'a kadar "cutting all low frequencies of every part".
- **Afro house** (TRALALA ve Umrumdışı'nın AST rengi):
  - [Native Instruments](https://www.native-instruments.com/blogs/blog/afro-house-production-101) [V]: 110–125 BPM, tercihen 118–122; tek akorlu groove ve genişletilmiş akorlar; pad'e 142 Hz yüksek geçiren.
  - [Attack Magazine](https://www.attackmagazine.com/technique/beat-dissected/deep-afro-house/) [V]: 122–125 BPM, swing %80–85; cembe, konga, bongo; sub olarak ara vuruşta derin bir synth vuruşu.

### 4.3 Türk renk çalgıları ucuz durmadan nasıl girer?

- **Mahmut Orhan** ([SceneNoise](https://scenenoise.com/Features/Artist-Spotlight-From-Bursa-to-Ultra-This-Is-Mahmut-Orhan)) [V]:
  - "I've used traditional Turkish sounds and instruments in my work, particularly the Saz"
  - "I like bringing traditional cultural influences I've picked up into my modern electronic style."
- **Hüsnü Şenlendirici:** house ya da DJ iş birliği bulamadım ([Wikipedia](https://en.wikipedia.org/wiki/H%C3%BCsn%C3%BC_%C5%9Eenlendirici) ve arama sonuçları) [S]. En yakınları lounge derlemeleri (EMI Arabia 2006 ve 2008).
  - Yani "kulüp groove'u üstünde Türk klarneti" hazır bir kalıp değil. Hem risk hem ayırt edicilik [Ç].
- **Ölçümden:** Türkçe hitlerde renk çalgısı katman olarak giriyor, ön planda değil.
  - "Kanun benzeri" etiket ikinci sırada kalıyor (0,04–0,06), klarnet etiketi zayıf (0,016).
  - Türkçe hitlerdeki keman yaylı grup (İstanbul Strings), solo değil.
  - Bu, kullanıcının "tek başına önde keman ucuz" yargısıyla uyuşuyor [Ç].
- **Lisanslı örnek arayışı (bağlama, kanun, ney):** CC0 tek nota paketi bulamadım.
  - Freesound'daki bağlama kayıtları CC BY 4.0 (xserra, [115227](https://freesound.org/s/115227); tam performans, tek nota değil) ya da CC BY-NC 3.0 (gopalkoduri, [195084](https://freesound.org/people/gopalkoduri/sounds/195084); ticari kullanım yasak) [S].
  - Ücretli kütüphaneler (Decent Samples, Loopmasters) bu notun kapsamı dışında.

### 4.4 DJ teknikleri

- **Filtreler** ([MusicRadar](https://www.musicradar.com/news/eq-and-filter-tricks-for-djs)) [V]:
  - Alçak geçiren filtre "a great way to generate tension"; filtreyi "gradually open up … slowly revealing the tune".
  - Bas değiştirme: "cut the low end in Track A at the moment when the bassline on Track B appears".
- **Echo out** ([Digital DJ Tips](https://www.digitaldjtips.com/stop-using-echo-out/)) [V]:
  - "The echo out is one of the first DJ tricks everyone learns: kill the track, echo it, then drop something new over the top."
  - Eleştirisi: "works, but it's also a dead end".
  - Bir kez, hikâyenin sonunda kullanılırsa anlamlı, her geçişte kullanılırsa klişe [Ç].
- **Echo ayarları** ([Digital DJ Tips](https://www.digitaldjtips.com/how-to-use-echo-when-djing/)) [V]: "A one-beat echo repeats every beat and a 1/4-beat echo repeats four times every beat."

### 4.5 Ses yüksekliği kuralları

[Spotify for Artists](https://support.spotify.com/us/artists/article/loudness-normalization/) [V]:

- "We adjust tracks to -14 dB LUFS".
- Seviyeler: Loud −11, Normal −14, Quiet −19.
- Gerçek tepe −1 dB'nin altında kalmalı. Master −14 LUFS'tan yüksekse −2 dB'nin altında.
- Yüksek bir master −14'e kısılır; ses yüksekliği kazanılmaz, ama yoğunluk ve "hit" dokusu kalır [Ç].

## 5. 120 BPM ve La minör: karar

**120 BPM: onaylı.**

- 4x4 kullanan Türkçe hitler 114–125 BPM arasında: Hileli 114, Umrumdışı 116, AYRILIYORUZ 120, TRALALA 125. Ölçülen BPM'ler `akis_tempo.md` ile ±0,1 içinde.
- Dünya hüzünlü kulüp örnekleri 117–127, ortanca 120,2.
- Afro house'un tercih bandı 118–122 (NI); melodik house 124 (EDMProd).
- 120, `yapi_tiktok_dj.md`'deki 80 ölçü = 2:40 haritasıyla da tutuyor.
- 116–118 (Umrumdışı, Robyn) daha "yürüyüş hızı" hüzünlü olurdu. 124–125 daha kulüp olurdu. Ama 120'den ayrılmak için ölçülmüş bir neden yok [Ç].

**La minör: onaylı.**

- Türkçe çekirdeğin 6 şarkısından 5'i minör: Fa, Mi, Si, La♯, La♯ minör; Toz Pembe Re majör (`akis_tempo.md`).
- Prodüksiyon açısından La'nın iki artısı var [Ç]:
  - **Türk müziği uyumu:** La (Dügah) Uşşak ve Hüseyni'nin karar perdesi. Klarnet ve kanun süslemeleri bu bölgede deyimsel.
  - **Hicaz rengi:** nakaratta zaten olan Sol♯ (Mi majör akoru) Mi üstünde Hicaz rengi veriyor. Klarnetin glissandosu buraya doğal oturur.
- Ton seçimi ezgi ve vokal notlarının işi. Prodüksiyon La minörü zorlamıyor; ton değişirse bu reçete olduğu gibi aktarılır.

## 6. "Tabii" reçetesi

### 6.1 Genel ayarlar

**Zaman**

- 120 BPM: 1 vuruş = 0,5 sn, 1 ölçü = 2 sn, 16'lık adım = 125 ms.
- Swing: 16'lıklarda %54–56. Yalnız shaker ve perküsyonda; kick ve çırpma düz.

**Seviye hedefleri**

- Kısa süreli LUFS, drop = 0 dB.
- Master: −8…−9 LUFS bütünleşik, gerçek tepe ≤ −2 dBTP, nakaratta tepe−LUFS ~8.

**Kanal dengesi**

Karışıma göre, Türkçe çekirdek ortancalarından:

| | Vokal | Davul | Eşlik + imza | Bas |
|---|---|---|---|---|
| Nakaratta | −4 LU | −6,5 | −8 | −8,5 |
| Drop'ta (vokal yok) | — | −4,5 | −5 | −7 |

**Genişlik**

- Kick, bas, vokal ve çırpmanın gövdesi ortada.
- Eşlik geniş: yan/orta ≈ 0 dB. Gitar iki kez çalınıp sola ve sağa açılır; yaylı grup geniş, pad stereo.
- Karışımın bütünü yan/orta −7 dB civarında olmalı.

**Pompa**

- Pad, yaylı, eşlik ve yankı dönüşlerinde, drop ve nakarat 2'den sonra −4…−6 dB.
- Vokal altında −1…−2 dB.
- Vokalde hiç.
- Ayar: 4:1, atak ~0,3 ms, bırakma ~90 ms, kick'in kısa bir kopyasından tetiklenir.

### 6.2 Ses paleti: yerel kaynaklar ve eksikler

| Rol | Önerilen yerel kaynak | Lisans | Not |
|---|---|---|---|
| Kick | `sesler.kick()`, ikinci sönüm 0,035 sn yerine **0,08–0,12 sn**, süre 0,4–0,5 sn | bizim | Ölçtüm: 30–130 Hz 81–122 ms'de 10 dB düşüyor (hitler 87–136). Bugünkü hali 41 ms. Taslaktaki `Kick_03` tek başına 482 ms: değiştirin. SampleRadar kick'lerinin hepsi 174–830 ms (808 tipi) ve tık %0 |
| Çırpma | SampleRadar `Clap_01` ya da `Clap_03` (−20 dB'e 37–46 ms, ağırlık merkezi 1,7–2,5 kHz) + FreePats World Percussion el çırpma (nota 59) | SampleRadar telifsiz, yeniden dağıtılamaz / CC0 | İki katman, ±15 pan |
| Kapalı hat | `ClosedHat_01` ya da `02` (25 ms) | SampleRadar | |
| Ara vuruş hat'i | `OpenHat_01` (−10 dB'e 59 ms), 70 ms'de kesilmiş; ya da `sesler.hat(acik=True)` kısaltılmış | SampleRadar / bizim | 245 ms'lik açık hat yok |
| Shaker, tef | FreePats World Percussion (shaker ve tef nota 55–57, el çırpma 59; `LISANSLAR.md`) | CC0 | Afro house rengi için konga gerekirse önce SF2'nin içeriğine bakılmalı |
| Bas | `sesler.b808` dalga tablosu, ya da sinüs + hafif üçgen; üstte −12 dB FreePats FingerBassYR | bizim / CC0 | Kökler Fa1–Mi2 arası (44–82 Hz). Mi'yi Mi2'de, Re'yi Re2'de çalınca ortanca ~52–55 Hz: hitlerle aynı [Ç] |
| Ana eşlik | FreePats Spanish Classical Guitar (naylon), ikinci kayıt yerine iki farklı çalış; isteğe bağlı EGuitarFSBS clean | CC0 | AST: Türkçe eşliğin en sık ailesi gitar |
| Yaylı grup | VSCO-2 CE: `ViolinEnsSusVib`, `ViolaEnsSusVib`, `CelloEnsSusVib`; son nakaratta `SViolinPizz` | CC0 | Grup halinde; solo keman yok |
| Pad | FreePats SynthPadBowed ya da SweepPad | CC0 | HPF ~140 Hz (NI'nın afro house önerisi) |
| Klavye (destek) | jRhodes3d ya da UprightPianoKW | müzikte CC0 / CC0 | Taslakta baskın; destek rolüne inmeli |
| İmza | Iowa MIS Si♭ klarnet (ff, mf, pp) + `klarnet_bol.py`, `klarnet_cal.py`, `klarnet_turk.py`; yedek: FreePats Clarinet SF2 | serbest ("kısıt olmadan") / CC0 | Utanmasam'daki klarnet solosunun araçları hazır |
| Zil, darbe | VSCO-2 GM-StylePerc `cymbal-crash1`, `suscymb1` | CC0 | Kısık; her 8 ölçüde değil |
| Riser, faller | `sesler.riser`, `sesler.dusus` | bizim | −18 dB, filtreyle birlikte |
| Akordeon (isteğe bağlı) | FluidR3 GM program 21 | MIT | AYRILIYORUZ'un rengi. GM akordeon ucuz durabilir [Ç]; yalnız arka katman, −15 LU altı |
| **Kalabalık** | **yok** | — | En iyisi kendi kaydı: 6–10 kişi, bir odada uğultu ve son nakaratta "Bizimkini mi?" korosu. Ya da Freesound'da yalnız CC0 filtreli kayıt; her dosyanın lisans sayfası okunmalı |
| **Bağlama, kanun, ney** | **gerçek örnek yok** | — | `sesler.saz()` sentezi var. Bulunan Freesound kayıtları CC BY ya da CC BY-NC. Gerçek renk gerekirse bir çalgıcı kaydetmeli; bu reçete onlarsız da tamam |

### 6.3 Bölüm bölüm

Harita [`yapi_tiktok_dj.md`](yapi_tiktok_dj.md)'den (80 ölçü). Ölçü numaraları şarkının başından.

**Desen gösterimi:** her satır bir ölçü, 16 adım ("1 e ve a 2 e ve a…").

- **X:** tam vuruş.
- **x:** yumuşak (−6…−10 dB).
- **o:** yarı açık hat, 60–70 ms.
- **.:** sus.

**Giriş (0:00–0:08, ö1–4).** Çalgılar teker teker girer.

- **Sıra:**
  - **ö1:** imza ezgisi klarnette tek başına, yakın ve kuru (kısa oda yankısı). Altında oda tonu ve çok kısık kalabalık uğultusu (−30 dB, LPF 500 Hz).
  - **ö2:** naylon gitar ostinatosu girer, imzanın altında.
  - **ö3:** "kabinin camının arkasından" kulüp: kick ve çırpma, LPF 700 Hz, −14 dB.
  - **ö4:** bas (LPF 300 Hz) ve pad girer. Son vuruşta ters zil nakarata kabarır. Girişin sonunda es yok; ilk es nakaratın ilk ölçüsünde.
- **Davul (ö3–4, filtreli):**
  ```
  kick   X...X...X...X...
  çırpma ....X.......X...
  hat    ..x...x...x...x.
  ```
- **Bas:** ö4'te akorun kökü, bütün nota.
- **Armoni:** naylon gitar, ortak tepe notalı diziliş (Am(add9) → Fmaj7 → Dm9 → E7sus4; tepede Si ya da Mi sabit kalır, alt notalar değişir) [Ç].
- **İmza:**
  - 2 ölçülük cümle, ö3–4'te tekrar.
  - Klarnetin orta bölgesi (duyulan La4–Mi5).
  - Ezginin kendisi ezgi notunun işi. Burada yalnız çalış biçimi var: legato, cümle başında küçük bir aşağıdan kayma, cümle sonunda kısa vibrato.
- **Seviye:** ö1–2 −10…−8 dB, ö3–4 −6…−5 dB [Ç].
- **Kaynak:** Iowa klarnet, FreePats naylon gitar, World Percussion. Kalabalık eksik.

**Nakarat 1 (0:08–0:24, ö5–12).** "Kabinin içi."

- **Genel:** vokal kuru ve önde, filtresiz. Gitar ve yumuşak Rhodes da kabinde, filtresiz.
- **Kulüp yatağı** (kick, bas, pad, kalabalık):
  - Ayrı bir bus'ta, LPF 900 Hz (taslaktaki 380 değil).
  - ö9–12'de 900 Hz'den 6 kHz'e üstel açılır. Bu 4 ölçülük açılım, MusicRadar'ın "slowly revealing the tune"ı.
- **Davul (kulüp yatağında):**
  ```
  ö5     kick   X...X...X.......   çırpma ....X...........   hat ..x...x...x.....
  ö6–11  kick   X...X...X...X...   çırpma ....X.......X...   hat ..x...x...x...x.
  ö12    kick   X...X...........   çırpma ....X...........   hat ..x...x.........
  ```
- **Es 1 (ö5, 4. vuruş, adım 12–15, 0,5 sn):**
  - "Bizimkini mi?" 2,75. vuruşta biter. Davul, bas ve pad 4. vuruşta susar.
  - "Ta-" 3,5'te tek başına söylenir; "-bii" ö6'nın ilk vuruşuna bütün grupla düşer.
  - Vokalin ve gitarın yankı kuyruğu kalabilir (−15…−20 dB).
  - TRALALA'daki 1,5 vuruşluk −20 dB'lik es bunun ölçülmüş örneği.
- **Es 2 (ö12, 3–4. vuruş, 1 sn):**
  - "Geçerim"in son hecesi 30. vuruşta biter. Ardından Attack'taki "two beats early" kesintisi.
  - Bu iki vuruşta yalnız vokalin son kelimesinin yarım vuruşluk yankısı kalır: 3–4 tekrar, geri besleme ~%45, HPF 400 Hz. Çıkıştaki echo-out dışında şarkıdaki tek "DJ echo"su bu.
  - Riser ö11–12'de filtreyle birlikte yükselir; es başlarken bir faller'la biter.
- **Bas:** akor kökleri, ölçü başına bir (Am F Dm E F G E Am; taslaktaki dizi korunur). Uzun notalar, sekizlik değil.
- **İmza:** klarnet yalnız satır aralarında 1–2 notalık cevap verir: N2'den sonra 14–16,5. vuruş, N3'ten sonra 21–22,5. vuruş.
- **Seviye:** ö5–8 −3…−2 dB, ö9–12 −2 → −1 dB, es −20 dB.

**Drop 1 (0:24–0:32, ö13–16).** Filtre tam açık; kulüp tam ses.

- **Davul:**
  ```
  kick   X...X...X...X...
  çırpma ....X.......X...
  hat    ..o...o...o...o.     (yarı açık, 60–70 ms; 245 ms değil)
  shaker ...x...x...x...x     (16'lık "a", çok kısık, swing)
  ```
  - Vuruş başına 2 hat ve shaker olayı. Hitlerde ölçülen 2,1–2,5; fazla sayım düşülünce ~1,6–1,9 [Ç].
- **Bas:**
  - Sekizlik, ara vuruşu vurgulu: ara vuruş vuruştan +6…+8 dB. AYRILIYORUZ'un ölçülen değeri, saf offbeat değil.
  - Kick'le sidechain, −6 dB.
  - 2 ölçüde bir, cümle sonunda yarım vuruşluk bir kayma: Türkçe hitlerde 10 sn'de ~2 kayma.
- **Armoni:**
  - Naylon gitar yarı susturulmuş 16'lık ostinato.
  - Yaylı grubu uzun akorlarda, geniş. Pompa −4…−6 dB.
  - Pad Am7 tutulur.
- **İmza:**
  - Klarnet girişteki imza ezgisini çalar. Naylon gitar onu bir oktav altta ikiler: kanca "klarnet + gitar" olur, "önde tek klarnet" değil.
  - 3/16 gecikme (yankı dönüşü sidechain'li).
  - ö16'nın sonunda yarım vuruşluk nefes: davul ve bas susar, −10 dB (Lost Frequencies'teki cümle sonu kesiği).
- **FX:** drop girişinde darbe yok; kick, bas ve kısık bir asma zil yeter.
- **Seviye:** 0 dB, referans.
  - Davul nakarattakinden +4…+6 dB, eşlik ve imza +8…+10 dB (vokalin boşalttığı yer). Toplam nakaratla yaklaşık aynı; Hileli'de sözsüz arada −2.

**Kıta 1 (0:32–0:48, ö17–24).** Enerji iner; "kabin" ayrıntıları.

- **Davul:**
  ```
  ö17–20  kick   ................   snap ....X.......X...   shaker ..x...x...x...x.
  ö21–24  kick   X.......X.......   snap ....X.......X...   shaker ..x...x...x...x.
  ```
- **Bas:** yarım ve bütün notalar, LPF 250 Hz. Doluluk ~0,8.
- **Armoni:** naylon gitar ostinatosu tek başına, çok kısık Rhodes. Yaylı yok.
- **İmza:** yok; vokalin alanı. İstenirse ö24 sonunda 2 notalık klarnet cevabı.
- **FX:**
  - Kulüp yatağı (uzak kick ve kalabalık) yeniden LPF 1,2 kHz'e kapanır: "kabin camı".
  - Yalnız kulüp yatağı. Vokal, gitar ve snap filtresiz.
- **Seviye:** ö17–20 −5…−4 dB, ö21–24 −3 dB.

**Ön nakarat 1 (0:48–0:56, ö25–28).**

- **Davul:**
  ```
  ö25–28  kick   X...X...X...X...   çırpma ....X.......X...   hat ..x...x...x...x.
  ö27–28  + shaker 16'lık  .x.x.x.x.x.x.x.x
  ```
- **Bas:** ö25–27 sekizlik, ara vuruşu vurgulu. ö28'in son 2 vuruşunda susar; kick sürer.
- **Armoni:** yaylı grubu pp'den mf'ye crescendo, naylon gitar.
- **FX:**
  - Son 2 vuruşta ters zil.
  - Trampet rulosu ve beyaz gürültü yok (jenerik EDM işareti).
  - Es yok; es bir ölçü sonra, nakaratın içinde.
- **Seviye:** −2 → −1 dB.

**Nakarat 2 (0:56–1:12, ö29–36).** DJ şarkıyı "çalıyor": filtre yok, tam groove.

- **Davul:** drop 1 deseni.
- **Es:** ö29'un 4. vuruşu, ama yalnız davul ve bas susar; gitar ve pad sürer. Nakarat 1'den hafif bir çeşitleme [Ç].
- **Bas:** drop'taki sekizlik desen, sidechain'li.
- **Armoni:** naylon gitar, yaylı grubu (geniş), Rhodes. Pompa −2…−3 dB, vokal altında hafif.
- **İmza:** klarnet satır aralarında (N2 ve N4 sonları).
- **FX:** ö36'nın 4. vuruşunda kulüp yatağı bir vuruşluğuna LPF 500 Hz'e iner ve drop 2'nin ilk vuruşunda açılır. Es yerine "DJ filtresi" çeşitlemesi; aynı numara iki kez kullanılmaz.
- **Seviye:** −1…0 dB.

**Drop 2 (1:12–1:28, ö37–44, 8 ölçü).**

- **Davul:** ö37–40 drop 1. ö41–44'te shaker'a 16'lık "e" de eklenir (vuruş başına 3 olay).
- **İmza:**
  - ö37–40 imza A.
  - ö41–44 imza B: cevap ya da çeşitleme. Üstünde şarkının kendi vokal kaydından kesilmiş, perdesi oynatılmış "Tabii" chop'u, 2 vuruşta bir. Fred again.. yöntemi; gerçek vokal, sentez değil.
- **Nefes:** ö40'ın sonunda yarım vuruş nefes. ö44'ün son vuruşunda kick ve bas susar (kıtaya iniş).
- **Seviye:** 0 dB.

**Kıta 2 (1:28–1:44, ö45–52).** "Pistin ortasına geçtiniz": kıta 1'den sıcak.

- **Davul:**
  ```
  kick   X...X...X...X...     (−3 dB, filtresiz)
  snap   ....X.......X...
  hat    ..x...x...x...x.
  ```
- **Bas:** uzun notalar ve ara vuruşta kısık sekizlik.
- **Armoni:** gitar, kısık pad.
- **İmza:** yok.
- **Seviye:** −3…−2 dB.

**Ön nakarat 2 (1:44–1:52, ö53–56).** "Sıradakini hazırladım / Elim gitmedi."

- **Kulaklık sızıntısı:**
  - ö53–55: sol kanalda (pan %70 L) mono, 300 Hz–3 kHz bant geçiren, −20 dB.
  - Bizim yazdığımız başka bir groove: farklı bir kick ve hat, istenirse 124 BPM. Kulaklıktan sızan sıradaki parça gibi.
  - "Elim gitmedi"de kesilir; ana şarkı sürer.
  - Hiç miksin içine girmez ve hiç yükselmez [Ç].
- **Davul:** ön nakarat 1 gibi. ö56'nın son 2 vuruşunda kick susar (kırılmaya geçiş).
- **Seviye:** −2 dB; sızıntı bunun 20 dB altında.

**Kırılma (1:52–2:00, ö57–60).** Kabine geri dönüş; klarnet solosu burada.

- **Davul:**
  ```
  ö57–60  kick ................   çırpma ....X.......X...  (LPF 2 kHz)   hat yok
  ```
  - Kalan tek davul çırpma (HI-LO "Kronos").
- **Bas:** HPF ile alt bölgesi kesik (Attack); yalnız gövdesi kalır.
- **Armoni:** pad Am uzun, yaylı grubu pp. Kulüp yatağı LPF 700 Hz'e kapanır.
- **İmza:**
  - Klarnet serbest bir solo: Hüsnü Şenlendirici tavrında süslemeler, glissando, 2–3 cümle, 8 sn.
  - Şarkının tek klarnet solosu ve klarnetin tek başına önde olduğu tek yer.
- **FX:** ö60'ın 3–4. vuruşunda her şey susar (es). Riser bir faller'la biter.
- **Seviye:** −5…−4 dB; es −20 dB.

**Son nakarat (2:00–2:32, ö61–76, 16 ölçü).**

- **ö61–68:** nakarat 2 gibi; yeni satırlar ("İkinci nakarat geçti / Ben hâlâ çalıyorum").
- **ö69–76: ikinci tur.**
  - Yaylılar bir oktav yukarı, pizzicato katmanı.
  - Gerçek arka vokal topluluğu "Bizimkini mi?" söyler. 4–6 ses, üst üste kayıt. Umrumdışı'nın künyesinde 4 arka vokalist var.
  - Klarnet karşı ezgi çalar.
  - Shaker "e" ve "a" (vuruş başına 3).
  - ö73–76'da 2 ölçüde bir ara vuruş hat'i biraz daha açık (90–100 ms).
- **Es:** ö61 ve ö69'da "Tabii" esi tam (her şey susar), nakarat 1'deki gibi. Şarkının imza anı.
- **Seviye:** 0…+0,5 dB. Fark yoğunlukta; limitör ses yüksekliğini sabit tutar.

**Çıkış (2:32–2:40, ö77–80) ve "Tabii."**

- **ö77–78:** son satırın son vuruşu 1 vuruşluk döngüde tekrar eder (DJ loop).
- **ö77'den itibaren:** HPF 30 Hz'den 800 Hz'e çıkar. Bas çekilir (MusicRadar'ın "cut the low end"i).
- **ö79:** echo-out: yarım vuruş, geri besleme ~%60. Ses 2 ölçüde −20 dB'e iner.
- **ö80'in sonunda:** sert durma, 1 vuruş tam sessizlik.
- **~2:41:** kuru, yakın, yankısız konuşulan "Tabii.".
- **Seviye:** −3 → −20 dB; "Tabii." −10…−12 dB [Ç].

**Seviye özeti (kısa süreli LUFS, drop = 0)** [Ç; ölçülen bölüm farkları 1–4 dB]

| Giriş | Nakarat 1 | Drop 1 | Kıta 1 | Ön nakarat 1 | Nakarat 2 | Drop 2 | Kıta 2 | Ön nakarat 2 | Kırılma | Son nakarat | Çıkış |
|---|---|---|---|---|---|---|---|---|---|---|---|
| −10 → −5 | −3 → −1 | 0 | −5 → −3 | −2 → −1 | −1…0 | 0 | −3…−2 | −2 | −5…−4 | 0…+0,5 | −3 → −20 |

### 6.4 İmza çalgısı: neden klarnet (ve gitar)?

1. **Kullanıcı istedi.** Önceki şarkıdaki "Hüsnü Şenlendirici misali" klarnet solosunu sevdi.
2. **Türkçe hitlerin kimliği akustik çalgı rengi.** AST'de 28 Türkçe şarkının 20'sinde eşliğin en güçlü ailesi gitar ya da yaylı; dünya örneklerinde klavye ve synth.
   - Klarnet kamışlı bir nefesli. AYRILIYORUZ'un "akordeon/org" rengine akraba [Ç].
3. **Drop'ta boş alanı doldurur.** Vokal çıkınca 1–3 kHz boşalıyor (Hileli'nin sözsüz arasında eşlik +9 dB). Klarnetin orta bölgesi tam orası [Ç].
4. **La minörde deyimsel.** Uşşak/Hüseyni süslemeleri ve Mi'deki Hicaz rengi (§5).
5. **Malzeme yerelde hazır.** Iowa klarnet örnekleri ve Türk klarnet tavrı araçları (`klarnet_turk.py`) Utanmasam'da denendi.
6. **Gitar ikilemesi.** Naylon gitar kancayı "modern pop" tarafına çeker ve klarnetin tek başına önde kalmasını engeller. "Tek başına önde keman, ucuz" uyarısının klarnet karşılığı [Ç].

**Risk:** fazla süsleme ve 9/8 ya da darbuka eklenirse "düğün" rengine kayar [Ç]. Önlemler:

- Groove 4x4 house kalır.
- 2 ölçüde en fazla bir glissando.
- Solo yalnız kırılmada.
- Drop'ta ezgi sade, süsleme cümle sonlarında.

### 6.5 DJ hikâyesi, numarasız

| Araç | Nerede | Nasıl | Numaraya dönmemesi için |
|---|---|---|---|
| Kabin filtresi (boğuk kulüp) | giriş ö3–4, nakarat 1, kıta 1, kırılma | yalnız kulüp yatağı bus'ında LPF 700–1200 Hz; 4 ölçüde açılır | Vokale, imzaya ve gitara hiç uygulanmaz. Bir seferde en çok 4–8 ölçü kapalı kalır (taslakta 16 ölçü 380 Hz davulu sildi, §2) |
| Echo | "geçerim"den sonraki 2 vuruşluk es; çıkış | yarım vuruş, 3–4 tekrar | İki kez, ikisi de anlamlı yerde. Her geçişte değil |
| Kulaklık sızıntısı | ön nakarat 2 | sol, mono, bant geçiren, −20 dB, bizim yazdığımız groove | Hiç yükselmez, "Elim gitmedi"de kesilir |
| Kalabalık | giriş (−30 dB uğultu), son nakarat (gerçek koro) | kendi kaydımız | Drop'ta tezahürat ya da alkış örneği yok |
| Kabin monitörü | kırılma | kulüp yatağı kapanır, klarnet yakın ve kuru | — |
| Loop + echo-out + sert durma | çıkış | §6.3 | Konuşulan "Tabii." kuru ve tek |

### 6.6 Kaçınılacaklar (ölçüm ve kullanıcı geri bildirimi)

- **Uzun ve tıksız kick.** Taslaktaki SampleRadar `Kick_03`: alt bölgesi tek başına 482 ms, taslakta 314 ms'de düşüyor; hitlerde 87–136 ms.
- **Ara vuruşta uzun açık hat.** Taslakta 245 ms, hitlerde 40–44 ms.
- **Saf offbeat sinüs sub.** Taslakta ara vuruş ağırlığı +34 dB, hitlerde en çok +8,6.
- **Mono karışım.** Taslakta yan/orta drop'ta −31 dB, hitlerde karışımın bütünü −6…−11.
- **Piyano baskın eşlik.** AST "Piano 0,18"; hiçbir Türkçe hitte piyano baskın değil.
- **Bütün bus'a uzun, koyu filtre.** 380 Hz, 16 ölçü.
- **Bütün çalgıların aynı anda girmesi** (kullanıcı reddetti). Girişte ölçü ölçü sıra (§6.3).
- **Önde solo keman** (kullanıcı: "ucuz"). Yaylılar yalnız grup.
- **"Arcade" sesi** [Ç]: kare dalga ya da parlak sinüs pluck lead, kuru ve mono synth'ler, kuantize ve hızı hep aynı vuruşlar. Çare: akustik örnek, insanlaştırma (±5–10 ms, hız ±10%), stereo ikileme.
- **"Game of Thrones dizi girişi"** [Ç]: minör yaylı ostinatosu, taiko ya da epik davul, bakır vurgular, 3/4 ya da 6/8 his. Yaylılar uzun akorda kalmalı, ostinatoyu gitar yapmalı.
- **Jenerik EDM işaretleri** [Ç]:
  - Hızlanan trampet rulosu.
  - Her 8 ölçüde beyaz gürültü riser + crash.
  - Supersaw lead.
  - Drop'ta "impact" darbesi.
- **−14 LUFS'ta, tepe−LUFS 12,6'yla bırakılmış master.** Hitler −5…−10 LUFS, tepe−LUFS 6–10.

### 6.7 Master

- **Hedef:**
  - −8…−9 LUFS bütünleşik. Türkçe çekirdek −4,9…−7,6, dünya −7,2…−10,4; arada ve güvenli tarafta [Ç].
  - Gerçek tepe ≤ −2 dBTP (Spotify'ın −14'ten yüksek masterlar için önerisi).
  - Nakaratta tepe−LUFS ~8.
- **Kısa süreli yelpaze:** bütün şarkı boyunca 4–6 dB. Hitlerin 30 sn'lik kesitlerde ölçülen aralığı 1,1–2,1 (Türkçe), 1,5–10,7 (dünya).
- **Spotify bunu −14'e kısacak.** Kazanç ses yüksekliği değil, sıkı ve yoğun "hit dokusu" [Ç].

## 7. Açık kalanlar

- **Önizleme kesitleri bölüm etiketsiz.**
  - Nakarat ve kıta ayrımı yalnız AYRILIYORUZ'da kesin; Hileli'de ise sözsüz ara olarak kuvvetli tahmin [Ç].
  - Tam şarkı ses dosyası olmadan intro ve outro ölçülemedi. Girişin seviye hedefi bu yüzden [Ç].
- **Demucs riski:** kick ve bas karışıklığı hitlerde de bazı satırları bozmuş olabilir. Örneğin kick 10 dB değerinin Spotify ve iTunes kesitleri arasında 46–160 ms oynaması.
- **Sonraki adım (ana oturum):** yeni taslak bu reçeteyle yapıldığında aynı `kulup_olc.py` ile ölçülmeli. Hedefler:
  - Kick 10 dB 80–130 ms.
  - Ara vuruş hat'i < 80 ms.
  - Bas ara vuruş +4…+8 dB.
  - Eşlik yan/orta ≈ 0 dB.
  - AST karışım etiketinde "Pop music" ya da "Dance music" ilk 3'te.
- **Kalabalık kaydı ve gerçek bağlama/kanun örneği eksik.** Lisansı açık bir kaynak bulunmadı.
