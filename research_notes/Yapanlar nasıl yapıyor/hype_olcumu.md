# Hype ölçümü: BLOK3, Çakal ve Poizi'nin prodüksiyon parmak izi (18 Aralık)

**Neden:** Kullanıcı gitar merkezli düzeni dinledi ve şöyle dedi: "fena değil ama istediğimiz hype bu değil; hitlerde bazı bölümler biraz daha hızlı, bazıları daha yavaş; bizde tek gitar var, prodüksiyonlu bir iş lazım; hedef BLOK3, Çakal, Poizi." Ardından "gitar olmak zorunda değil, örneklere bak" dedi. Bu not, örneklerin neyle yapıldığını ölçer. Sonuçlar `muzik/araclar/hype.py`'nin düzenine girdi.

**Malzeme:** 19 şarkının 15-30 saniyelik önizlemesi (Spotify önizlemesi, çoğunlukla nakarat). Hepsi Demucs ile davul, bas, vokal ve eşlik kanallarına ayrıldı. Ses dosyaları ve kanallar depoya konmadı; burada yalnız toplu ölçüm var.
- BLOK3 (11): Sebebi Yar, Kırgınım, Kayıp Kalp, Çok Güzel Gülüyorsun, KUSURA BAKMA, Değiştiremezsin Yazılmışsa, napıyosun mesela (iki kopya), SEVMEYİ DENEMEDİN, aklına ben gelicem, git
- Çakal (6): Diyardan Diyara, İmdat, Lütfen, Aşk Olsun, DOYAMADIM, Gözler
- Poizi (2): UYUYAMADIN DİMİ?, Başımda Belalar

**Önizlemeler kısa.** Bölüm geçişleri (yarım zaman, drop, beat değişimi) 30 saniyede ölçülemiyor. Kullanıcının "bazı bölümler hızlı, bazıları yavaş" gözlemi bu yüzden düzene kulak ve daha önceki araştırmayla girdi (`Tek şarkı analizi/akis_tempo.md`: Çakal'ın "hızlı yarım zaman"ı, Poizi'nin 129'da yarım zamanı). Ölçüm o geçişi doğrulamıyor.

## 1. Davul ve 808 (araç: hype/parmak_izi.py, kanallar üzerinde)

| Ölçü | Ortanca | Çeyrekler | Not |
|---|---|---|---|
| Hi-hat atağı, vuruş başına | 2,11 | 1,61–2,23 | Poizi "Başımda Belalar" 3,23, Çakal "DOYAMADIM" 3,40 (on altılık yürüyüş) |
| Hi-hat aralığı: sekizlik payı | 0,54 | 0,29–0,73 | Ana yürüyüş sekizlik |
| on altılık payı | 0,18 | 0,08–0,32 | |
| triole payı | 0,03 | 0,00–0,08 | Çakal "Diyardan Diyara" 0,38, "İmdat" 0,36: triole Çakal'ın rengi |
| rulo (otuz ikilik ve sıkı) payı | 0,02 | 0,01–0,05 | Rulo az ve yerinde |
| Bas kanalında 60 Hz altı payı | 0,50 | 0,21–0,74 | |
| 808 kayması, 10 saniyede | 0,48 | 0,00–0,63 | Kayma süs, sürekli değil |
| Davul enerjisinin 4 sn'lik oynaklığı | 0,9 dB | 0,7–1,3 | Önizleme içinde davul hep dolu. İstisna: Kırgınım'da davul tamamen susuyor (en düşük pencere -42,9 dB) |

## 2. Eşlik (vokal ve davul dışı kanal)

| Ölçü | Ortanca | Çeyrekler |
|---|---|---|
| Parlaklık (spektral ağırlık merkezi) | 1419 Hz | 1193–1711 |
| Atak, saniyede | 3,5 | 2,5–4,1 |

**Çalgı etiketi** (AudioSet üzerinde eğitilmiş AST modeli, `muzik/araclar/dinle/etiket.py`). Olasılıklar düşük, yani karışık ve işlenmiş sesler. Yine de yön belli:
- **BLOK3:** gitar ana renk (Sebebi Yar, SEVMEYİ DENEMEDİN, git; git'te "flamenco" etiketi var). Yanında yaylı ve viyolonsel (Kırgınım, Çok Güzel Gülüyorsun), kanun/saz benzeri telli ("zither": napıyosun mesela), akordeon (Değiştiremezsin Yazılmışsa).
- **Poizi:** gitar ve çekilen telli, pizzicato.
- **Çakal:** gitar az. Org/synth tuşlu (İmdat, Gözler), akordeon (Lütfen), nefesli ve org (DOYAMADIM), pizzicato ve yaylı (Diyardan Diyara).
- Ortak nokta: **hiçbirinde tek çalgı yok.** Gitar olsa da yanında en az bir sürekli katman (yaylı, pad, org) ve bir ritmik telli var.

## 3. Hype düzenine nasıl girdi (`muzik/araclar/hype.py`)

> Bu bölüm ilk sürümü anlatır (18 Aralık, birinci tur). Üçüncü turda davul sesleri, 808, denge ve çalgı listesi değişti; güncel hali §5'te.

- **Hız hissi** tempo değil davul kalıbıyla değişiyor (tempo 94 sabit, söz zamanlaması bozulmasın):
  - kıta 1 yarım zaman (trampet 3'te)
  - nakarat düz (BLOK3 kalıbı: kick 0 ve 10. adım, trampet 2 ve 4)
  - kıta 2 drill (triole hi-hat, Çakal rengi)
  - köprü davulsuz
- **Çalgılar:** naylon gitar (iki ayrı çalış, iki yanda), saz/kanun benzeri sentez telli (tremololu), supersaw pad, pizzicato, yaylı, son nakaratta koro, kıta 2'de zil ostinatosu, köprüde piyano, nakarat sonrasında klarnetle Hicaz cevabı.
- **İmza:** telefon sesleri. Açılışta titreşim, "yazıp yazıp" altında klavye, nakarattan önce ekrana dokunma, sonda çalan telefon (425 Hz, telekom standardı). Hepsi sentez; hiçbir uygulamanın sesi değil.
- **Davul ölçüsü kendi kanallarımızda:**

| | hi-hat / vuruş | sekizlik | on altılık | triole | 808 kayması / 10 sn | eşlik parlaklığı |
|---|---|---|---|---|---|---|
| Referans ortancası | 2,11 | 0,54 | 0,18 | 0,03 | 0,48 | 1419 Hz |
| Kıta 1 (yarım zaman) | 1,78 | 0,44 | 0,22 | 0,02 | 0,5 | 870 Hz |
| Nakarat 1 (düz) | 1,81 | 0,46 | 0,16 | 0,04 | 0,0 | 1081 Hz |
| Kıta 2 (drill) | 2,07 | 0,17 | 0,05 | 0,42 | 0,5 | 1073 Hz |
| Son nakarat | 1,66 | 0,41 | 0,20 | 0,06 | 0,0 | 1439 Hz |

- **İlk denemede 808 kayması 10 saniyede 3,9 çıktı** (referans 0,5). Sebep: her 808 notasının başındaki uzun perde düşüşü kayma gibi ölçülüyordu. Düşüş kısaltıldı, kayma bölüm sonlarına indi.
- **Eşlik atağı nakaratta 1,6 ölçüldü** (referans 3,5). Sebep ölçümün kendisi: nakarat başındaki darbe sesi atak bulucunun eşiğini yükseltiyor. Darbesiz ölçülünce 2,8 (bantta).

## 4. Vokal yankısı (18 Aralık, ikinci tur)

Kullanıcı "reverb çok fazla; dediğim sanatçılarda bu kadar yok" dedi. Aynı 19 önizlemenin Demucs ile ayrılmış vokal kanalında ölçüldü (araç: yanki/yanki2.py, depo dışında):

- **Ölçü:** sert bir cümle sonundan (60 ms içinde 10 dB'den fazla düşüş, ardından 300 ms yeni ses yok) 80–250 ms sonraki seviye, kesilişten önceki seviyeye göre (dB). Yankı ne kadar uzun ve yüksekse sayı sıfıra o kadar yaklaşır.
- **Hitler:** şarkı ortancalarının ortancası −18,7 dB; çeyrekler −20,6 … −16,4.
- **Rehberimiz (Demucs ile, aynı ölçü):** gitar düzeni −16,6, hype düzeni −16,2. Hitlerin ıslak ucunda.
- **Kalibrasyon (rehber vokal, Demucs'suz, kuru ölçü):** kuru −101,9. Plaka 2,0 sn, 13 LU altında −20,6; 16 LU'da −23,7. Plaka 1,4 sn, 13 LU'da −22,8; 16 LU'da −25,8. Plaka 1,0 sn, 13 LU'da −26,7. Demucs ayrımı aynı karışımda kuyruğu 4–5 dB büyük gösteriyor; hit sayıları ancak Demucs'lu ölçüyle karşılaştırılabilir.
- **Kullanıcının telefon kaydı:** odanın kendi yankısı tek başına hitlerin kuyruğundan ıslak. Kompresör bunu büyütüyor. Eski işlemde (Freeverb, kuru sesin 8 LU altı) kuyruk hitlerin çok üstündeydi. Kayda ait sayılar depo dışında.
- **Asıl kaynak sürekli gecikmeydi.** Aşama aşama ölçülünce dörtlük gecikme (24 LU altı) önceki hecelerin ekosunu cümle sonu boşluğuna taşıyordu; plakanın payı ondan küçüktü.
- **Seçilen ayar** (`studyo.yanki`, `vokal_isle.py` varsayılanı):
  - plaka 1,4 sn, 15 LU altı
  - sürekli gecikme yok
  - satır sonu atışları 18 LU altı (eskiden 12)
  - cümle sonlarında oda kuyruğu kesici 10 dB (`studyo.kuyruk_kes`; yalnız perdesiz ve alçak yerde, nefese dokunmaz)
- **Sonuç:** Demucs'lu ölçüde hitlerin çeyrek aralığının kuru ucuna düştü. Daha kuru bir deneme (atış 22, kesici 14 dB) aralığın dışında kaldı, o yüzden seçilmedi. `hype.py` rehberinin yankısı da aynı ayara çekildi. Rehber önizlemeleri yeniden üretilmedi, eski yankıyla duruyor.

## 5. Kanal dengesi, vuruş boyu, bas perdesi (18 Aralık, üçüncü tur)

Kullanıcı sordu: "Daha iyi bir beat olur mu? Ek bir alet lazım mı, bir şey çıkarılmalı mı? İlk 50 için ne gerekiyorsa." Altyapı (yalnız çalgılar, vokalsiz) Gemini'ye dinletildi. Her eleştirisi aynı 19 önizlemenin kanallarında ölçülerek sınandı; doğru çıkanlar düzeltildi. Araçlar depo dışında: kanal dengesi için `denge.py`, tek tek vuruşlar için `vurus.py`.

### Ölçüler

- **Denge:** Demucs kanallarının yüksekliği (K-ağırlıklı, LU), vokalsiz toplama göre.
- **Vuruş boyu:** vuruşun tepesinden 10 dB (T10) ve 20 dB (T20) düşmesine kadar geçen süre, ms.
- **Pay:** kanalın enerjisinin frekans bantlarına dağılımı (0–1).

### Hitler, eski düzen, yeni düzen

Bizim sütunlar bitmiş karışımın Demucs ile ayrılmış kanallarından; hitlerle aynı yoldan ölçüldü.

| Ölçü | Hitler: ortanca (çeyrekler) | Eski (kıta 1 / nakarat 1) | Yeni (kıta 1 / nakarat 1 / son nakarat) |
|---|---|---|---|
| Davul, vokalsiz toplama göre (LU) | −1,8 (−2,5 … −0,7) | −4,1 / −4,6 | −1,2 / −2,0 / −2,7 |
| Bas, vokalsiz toplama göre | −6,0 (−8,0 … −4,0) | −5,4 / −4,4 | −5,9 / −5,8 / −6,1 |
| Öbür çalgılar, vokalsiz toplama göre | −7,8 (−9,4 … −6,8) | −4,2 / −6,6 | −6,3 / −6,8 / −5,0 |
| Bas − davul | −4,2 (−6,6 … −2,2) | −1,3 / +0,2 | −4,6 / −3,8 / −3,5 |
| Davul kanalında 90 Hz altı pay | 0,69 (0,53–0,71) | 0,85 / 0,80 | 0,70 / 0,67 / 0,66 |
| Davul kanalında 90–250 Hz pay | 0,26 (0,19–0,34) | 0,11 / 0,12 | 0,25 / 0,27 / 0,27 |
| Kick, alt bant T10 (ms) | 23 (18–44) | 103 / 134 | 19 / 19 / 19 |
| Kick, alt bant T20 (ms) | 82 (55–98) | 243 / 276 | 95 / 113 / 104 |
| Kick'in 60–120 Hz payı | 0,17 (0,11–0,49) | 0,00 / 0,01 | 0,28 / 0,28 / 0,27 |
| Trampet/çırpma, 1–5 kHz T10 (ms) | 6,6 (4–10) | 2,4 / 149 | 3,6 / 6,7 / 6,3 |
| Trampet/çırpma, 1–5 kHz T20 (ms) | 34 (14–70) | 8,7 / 277 | 4,4 / 42 / 34 |
| Trampet tepesi − kick tepesi (dB) | +0,7 (+0,3 … +1,5) | +2,5 / +3,9 | +0,2 / −0,7 / −0,5 |
| Hi-hat tepesi − trampet tepesi (dB) | −14,3 (−16,3 … −11,8) | −3,8 / −5,9 | −12,9 / −13,3 / −13,0 |
| Hi-hat T10 (ms) | 44 (24–56) | 16 / 15 | 36 / 34 / 35 |
| Bas kanalında 60–120 Hz payı | 0,42 (0,20–0,58) | 0,42 / 0,03 | 0,72 / 0,47 / 0,43 |
| Kick anında kick − bas, alt bant (dB) | +19 (+11 … +23) | +6,6 / +4,0 | +16 / +17 / +17 |
| Öbür çalgılar, yan/orta (dB) | −2,2 (−5,0 … −0,5) | +3,6 / +1,4 | −1,1 / −0,1 / −3,0 |
| Öbür çalgılar kick'le pompalanıyor mu (dB) | 0,1 (−1,4 … +0,6) | −2,3 / −1,4 | 0,0 / −1,5 / −0,2 |
| Davul tepe/ortalama (dB) | 17,3 (15,3–17,8) | 13,9 / 14,8 | 20,9 / 18,8 / 19,1 |

Okuması:

- **Kick uzundu ve yalnız alt bastaydı.** Hitlerde kick 20–40 ms'de 10 dB düşüyor ve enerjisinin bir kısmı 60–120 Hz'te; küçük hoparlörde duyulan kısım orası. Bizimki 100 ms'den uzun sürüyor, 60 Hz üstünde hiç yoktu.
- **Trampet ve el çırpma kuyrukluydu.** Hitlerde vuruş 5–10 ms'de 10 dB düşüyor (kuru, kısa); bizimki 150 ms.
- **Hi-hat fazla yüksek ve fazla kısaydı.** Hitlerde trampetin 14 dB altında ve 44 ms; bizde 4–6 dB altında ve 16 ms.
- **808 nakaratta duyulmuyordu.** Nakarat kökleri 60 Hz'in altına düşüyordu (60–120 Hz payı 0,03; hitlerde 0,42). Telefon hoparlörü o bölgeyi vermez.
- **Davul geride, öbür çalgılar öndeydi.** Davul vokalsiz toplamın 4–5 LU altındaydı (hitlerde 1,8).
- **Öbür çalgılar fazla genişti** (yan sinyal ortadan yüksek).

### Ölçümün kendisinden çıkan dersler

- **Geniş bantlı RMS yanıltıyor.** Vokal ile altyapı RMS olarak eşit görünürken K-ağırlıklı ölçüde vokal 2–4 LU öndeydi: altyapının enerjisi kulağın az duyduğu alt bastaydı. Denge artık K-ağırlıklı ölçülüyor.
- **Kick'i LUFS ile yükseltmek işe yaramadı.** Kanallar kayan noktalı yazılınca görüldü: kick ana çıkıştan önce +13 dBFS tepe yapıyor, limitleyici her vuruşu eziyor, davul yükselmiyor, öbür çalgılar her kick'te 5–8 dB çöküyordu (pompalama). Çözüm:
  - Davul seviyesi tepe değerine göre ayarlanıyor (`hype.py` içinde `TEPE`).
  - Kick yumuşak kırpılıyor.
  - Ana çıkıştaki kompresör kalktı.
  - Limitleyici yerine 4 kat örneklemeli yumuşak kırpıcı var.
- **Kanal dosyaları 16 bit yazılınca kırpılıyordu;** kayan noktaya çevrildi (`KANAL=1`).
- **Demucs ile gerçek kanal arasındaki fark** (davul − öbür çalgılar: gerçek +10, ayrılmış −0,4) ayrımdan değil limitleyiciden geliyordu.

### Gemini'nin eleştirileri ve ölçümün dediği

| Eleştiri | Ölçüm | Yapılan |
|---|---|---|
| Kick boğuk, vurmuyor | Doğru (boyu hitlerin 4–5 katı; 60–120 Hz'te yok) | Kick baştan sentezlendi |
| Trampet/çırpma ince ve geride | Doğru (davul 4–5 LU geride; kuyruk uzun) | İkisi de baştan; seviye tepeye göre |
| Hi-hat donuk ve mekanik | Desteklenmedi (vuruşlar arası fark hit bandında). Asıl fark: fazla kısa ve fazla yüksek | Uzatıldı, 8 dB kısıldı |
| 808 küçük hoparlörde yok | Doğru, sebep perde: nakarat kökleri 60 Hz altında | Kökler bir pencere yukarı (MIDI 31–42) |
| Kick ile 808 çakışıyor | Destekleniyor (kick anında kick − bas +4…+7; hitlerde +19) | 808 kick'te daha derin ve daha uzun kısılıyor; notalar kısaldı |
| Nakarat sonrasında "plastik arpej" vokali kalabalıklaştırıyor | Saz tremolosunun "Ah"ı ikilemesi | Kaldırıldı |
| İmza bir riff yok | Ölçülemedi: hitlerde de baskın tek sesli üst ezgi çıkmıyor (pay ≈ 0) | Yargı. Kendi kancamızdan bir riff yazıldı; karar kullanıcının kulağında |
| Kıta 2'nin drill'i yarım | Yargı | Drill çıktı; BLOK3'ün yoğun kalıbına yakın "sek" kalıbı geldi |
| Nakarat kıtadan büyük değil | Altyapıda nakarat − kıta +3,3 LU oldu | Kıtalarda kick, 808 ve pad kısıldı |

### Düzenin yeni hali (`hype.py`, `sesler.py`, `gitar.py`)

- **Eklenen:** imza riff. Nakaratın kancasından türedi (Re Re Do Si♭ Do Re; 3-3-2 ritmi; her ölçüde bir basamak iner). Naylon gitar ile saz benzeri sentez birlikte çalar. Yeri: iki nakarat sonrası ve kapanış. Kıta 2'de zil aynı motifi iki kez hatırlatır.
- **Çıkarılan:**
  - klarnet cevabı
  - koro
  - "Ah"ın altındaki saz tremolosu
  - kıta 2'deki zil arpeji
  - ilk nakarattaki pizzicato
  - drill kalıbı
- **Değişen:**
  - kick, trampet, el çırpma ve hi-hat sesleri
  - 808'in perdesi ve nota boyu
  - kick'e bağlı kısma
  - kıta gitarı (3-3-2 "blok" çalışı)
  - çalgıların genişliği ve EQ'su
  - bölüm seviyeleri
  - ana çıkış
- **Kıta 2 kalıbı ("sek"):** kick 1'de, 1'in son on altılığında ve 3-ve'de; trampet 2 ve 4'te; arada hayalet rim; sekizlik hi-hat; dört ölçüde bir rulo.

### Bantta olmayanlar

- **Davul tepe/ortalama 19–21 dB** (hitlerde en çok 17,8). Davul hitlerdekinden az sıkıştırılmış.
- **Kick T20 nakaratta 104–113 ms** (hitlerin üst çeyreği 98).
- **Trampet tepesi kick'in 0,5–0,7 dB altında** (hitlerde 0,3–1,5 dB üstünde).
- **Karışımın genişliği −12,7 dB** (hit bandının alt ucu −12,3).
- **Vokal bilerek hitlerden önde:** kullanıcının "altyapı baskın" notu yüzünden vokal, hitlerin üst çeyreğinin 1,5–2,5 LU üstünde bırakıldı.

Sınır aynı: sesler sentez ya da ücretsiz örnek. Sayılar hit bandına girdi, ama bu bir prodüktörün gerçek ses kütüphanesiyle yapacağı işin yerine geçmez. Rehber önizlemeleri (`onizleme/hype_*`) yeniden üretilmedi; eski düzeni çalıyorlar.

## 6. Vokalin genişliği, ıslık, davul duruşları, kick'e bağlı eşlik (18 Aralık, dördüncü tur)

Kullanıcı: "Fena fena iyi. Daha iyisi nasıl olur bir bak, ama doğru yoldayız." Aynı 19 önizleme bu kez §5'te bakılmayan yönlerden ölçüldü (araç depo dışında: `ikinci.py`). Sonra altyapı ikinci kez Gemini'ye dinletildi (yalnız çalgılar; kullanıcının sesi gönderilmedi) ve eleştiriler yine ölçümle sınandı.

### Yeni ölçüler: hitlerde ne çıktı

Ortanca (çeyrekler); vokal ve davul satırları Demucs kanallarında.

| Ölçü | Hitler |
|---|---|
| Karışımın yüksekliği (LUFS) | −12,5 (−13,4 … −10,2) |
| Tepe − LUFS (dB) | 11,5 (9,9–12,2) |
| Karışımın yan/orta oranı (dB) | −12,1 (−13,6 … −10,0) |
| Yan enerjinin kimden geldiği (pay) | eşlik 0,51 (0,29–0,61); vokal 0,36 (0,25–0,50); davul 0,08 |
| Vokal kanalının yan/orta oranı (dB) | −12,1 (−13,2 … −10,2) |
| Vokal kanalında sol-sağ ilintisi | 0,88 (0,83–0,91) |
| Vokalin sustuğu yer (≥ 0,35 sn), 30 sn'de | 0 (0–0,7) |
| Vokalin 0,4 sn'lik seviyesinin oynaklığı (dB) | 2,4 (1,6–2,8) |
| Vokal tepe/ortalama (dB) | 14,9 (13,8–15,4) |
| Vokal bant payları | 250 Hz altı 0,12 (0,08–0,27); 250–1000 0,59; 1–3 kHz 0,13; 3–6 kHz 0,02 (0,01–0,04); 6–10 kHz 0,02; 10 kHz üstü 0,01 |
| Davulun en az bir vuruş sustuğu yer, 30 sn'de | 2,0 (1,6–3,1) |

Okuması:
- **Vokal tek noktada değil.** Yan enerjinin üçte biri vokalden geliyor; ilinti 1'in belirgin altında. Yani hit vokali iki yana yayılmış (çift kayıt ya da stereo efekt; hangisi olduğu bu ölçümden çıkmaz).
- **Vokal hiç susmuyor ve seviyesi çok az oynuyor.** 30 saniyelik önizlemede 0,35 saniyeden uzun boşluk yok.
- **"Ş/s" bölgesi (3–6 kHz) vokalin enerjisinin yalnızca yüzde 2'si.**
- **Davul susup geri giriyor:** 30 saniyede iki üç kez, en az bir vuruş.

### Bizde ne çıktı, ne yapıldı

Kullanıcının kaydına ait sayılar depoya yazılmıyor; aşağıda yalnız yön ve sonuç var.

| Bulgu | Yapılan | Sonuç |
|---|---|---|
| Vokal hitlerdekinden dar (tek kanal) | Bitmiş sesten iki yana çift ses: `vokal_isle.py --cift_nakarat`, `--cift_kita` | Nakaratta hit bandında; kıtada bilerek daha dar |
| Nakaratta 3–6 kHz payı bandın çok üstünde; fazlalık "ş/ç/s" anlarında | Islık kesici: `studyo.sibilant`, `--islik` | Bantta |
| Kıtada (alçaktan söylenen yer) 250 Hz altı pay bandın üstünde | Kıta satırlarında alt raf: `--kita_alt` | Bantta |
| Vokalin seviyesi oynak, tepe/ortalama yüksek | Vokal veriyolunda 4:1 kompresör + yumuşak kırpma: `studyo.sikistir`, `--sik` | Nakaratta bantta; kıtada hâlâ üstünde |
| 6 kHz üstü eksik (telefon kaydı) | Üst raf: `--hava` | Banda yaklaştı |
| Nakaratta davul hiç susmuyor (0; hitlerde 2,0) | Nakaratların 4. ve 8. ölçüsünün son vuruşunda davul ve 808 susar (`hype.py` içinde `SUS`; `SUS=0` kapatır) | 2,9 |
| Davul tepe/ortalama 19–21 dB | Davul veriyolunda yumuşak kırpma (`DAVUL_KIRP`, 3 dB); kick kuyruğu 42 → 35 ms | 18,2–18,9 (bandın üst ucu 17,8) |
| Eşlik kick'ten hemen sonra 1–4 dB yüksek (hitlerde 0,06) | Gitar kick'e bağlı kısılıyor (uzun zarf); pizzicato kick'in bastığı sekizliklerde susuyor | −0,7 … +0,8 |
| İlk nakaratta eşliğin 250 Hz altı payı 0,50 (hitlerde 0,24; 0,16–0,39) | Nakaratta ve nakarat sonrasında gitarın 250 Hz altı 6 dB kısıldı (808'e bırakıldı) | 0,37 |

Karışımın bölüm bölüm hali (kıta 1 / nakarat 1 / son nakarat):

| Ölçü | Hitler | Üçüncü tur | Dördüncü tur |
|---|---|---|---|
| Yükseklik (LUFS) | −12,5 (−13,4 … −10,2) | −12,6 / −11,2 / −11,3 | −13,4 / −11,5 / −11,6 |
| Tepe − LUFS | 11,5 (9,9–12,2) | 12,9 / 11,4 / 11,3 | 12,4 / 11,0 / 11,5 |
| Yan/orta (dB) | −12,1 (−13,6 … −10,0) | −13,4 / −12,8 / −12,0 | −11,9 / −12,1 / −11,2 |
| Davulun sustuğu yer, 30 sn'de | 2,0 (1,6–3,1) | 2,9 / 0 / 1,5 | 4,4 / 2,9 / 2,9 |
| Davul, vokalsiz toplama göre (LU) | −1,84 (−2,47 … −0,72) | −1,2 / −2,0 / −2,7 | −0,7 / −0,9 / −1,6 |
| Davul tepe/ortalama (dB) | 17,3 (15,3–17,8) | 20,9 / 18,8 / 19,1 | 18,9 / 18,2 / 18,2 |
| Kick T20 (ms) | 82 (55–98) | 95 / 113 / 104 | 65 / 66 / 65 |
| Trampet − kick tepe (dB) | +0,67 (0,32–1,49) | +0,2 / −0,7 / −0,5 | −0,1 / +0,7 / +0,2 |
| Eşlik, kick'ten sonra (dB) | 0,06 (−1,44 … 0,60) | 0,0 / −1,5 / −0,2 | −0,7 / +0,8 / +0,3 |
| Eşlikte 250 Hz altı pay | 0,24 (0,16–0,39) | 0,12 / 0,39 / 0,09 | 0,22 / 0,37 / 0,13 |
| Hi-hat güçlü − zayıf (dB) | 6,5 (4,5–8,9) | 8,9 / 12,1 / 7,2 | 7,2 / 10,9 / 10,7 |
| Vokal − geri kalan (LU) | −1,78 (−2,68 … −0,08) | +2,5 / +1,6 / +1,4 | +2,0 / +1,5 / +0,7 |

`karisim_olc.py` (30–60 sn penceresi): 10 ölçünün 9'u bantta. Dışarıda kalan 90–300 Hz payı (0,33; bant en çok 0,30). Üçüncü turda dışarıda olan 2–6 kHz payı (0,06 → 0,04) ve yan/orta (−12,7 → −12,0) içeri girdi.

### Ölçümün kendisinden çıkan dersler

- **Sınırlayıcı ölçümü de değiştiriyordu.** Üçüncü turun ana çıkışında 80 ms bırakmalı bir sınırlayıcı kalmıştı (`vokal_isle.py`). Her kick'te bütün karışımı kısıyordu: ayrılmış davul 1,2–1,5 dB düşük, eşliğin kick sonrası sıçraması 0 ölçülüyordu. Yerine yumuşak kırpıcı gelince (`studyo.kirp`) ikisi de ortaya çıktı (davul toplamın +1,2 dB üstünde, sıçrama +1,6 … +2,9). Gerçek kanallarda denge iki sürümde aynıydı. Sonuç: davul toplam 3 dB geri alındı (`TEPE`), eşlik kick'e bağlandı.
- **Sıçramanın kaynağı gerçek kanallardan bulundu** (`KANAL=1`): gitar +3 dB (tel kick'le aynı anda çekiliyor), son nakaratta pizzicato +12 dB (kısa nota kick'le aynı sekizlikte).
- **"Davul makinesi" etiketi (AST) bir şey ayırt etmedi.** Hitlerin ayrılmış davul kanalı 0,06 (0,03–0,10), bizimki 0,28–0,40. Ama hitlerde bütün davul etiketleri düşük ("Drum kit" 0,02; bizde 0,08) ve gerçek el çırpması katmanı gerçek kanalda etiketi değiştirmedi (0,78 → 0,78).
- **Önizlemeler çoğunlukla nakarat.** Kıta ölçülerimizi onlarla kıyaslamak zayıf; kıtada bant dışı kalan satırlar bu yüzden daha az ağırlık taşıyor.
- **Boşluk sayısı bir hatayı yakaladı.** Gerçek el çırpması katmanı davul susturma listesinde yoktu; kıta 2'nin davulsuz soru satırında tek başına çırpıyordu. Kıta 2'de "davulun sustuğu yer" 5,9 çıkınca (beklenen 1,5) fark edildi.
- **Konuşma tanıma (faster-whisper) iki karışımda aynı sayıda kelimeyi tanıdı;** yeni zincir anlaşılırlığı ne bozdu ne ölçülür biçimde artırdı.

### Gemini'nin ikinci tur eleştirileri ve ölçümün dediği

| Eleştiri | Ölçüm | Yapılan |
|---|---|---|
| El çırpma ucuz, gövdesiz | Desteklenmedi (bant payları ve vuruş boyu hit bandında). Etiket ölçüsü de ayırt etmedi | Yargı: gerçek el çırpması kaydı (FreePats, CC0) alttan eklendi; `ELCIRP=0` kapatır |
| Hi-hat mekanik; perde ve sağ-sol hareketi yok | Desteklenmedi (rulolar zaten perdede yükseliyor; hitlerin davulu dar) | Yok |
| İlk duruş işliyor, ikincisi (iki vuruş) akışı bozuyor | Yargı | İkinci duruş bir vuruşa indi |
| 808'de 300–700 Hz harmonik yok | Desteklenmedi (hitlerin bas kanalında da 300 Hz üstü ≈ 0) | Yok |
| Kick ile 808 çakışıyor | Bantta (+11 … +13; hitlerde +19, çeyrekler 10,7–23,2) | Yok |
| Bendir/darbuka gibi organik vurmalı eksik | Desteklenmedi: hitlerin davul kanalında el vurmalısı etiketi çıkmıyor | Eklenmedi |
| Riff'in ezgisi akılda kalıyor, sesi MIDI gibi | Ölçülemedi | Yargı: saz katmanına kaydırma, çarpma ve titreme eklendi (`sesler.saz`) |
| 250–450 Hz kalabalık | Kısmen: ilk nakaratta eşliğin altı fazlaydı | Gitarın altı nakaratta kısıldı; pad'e 380 Hz çentiği |
| Altyapı dar | Desteklenmedi: eşlik kanalı hit bandında. Darlık tek kanallı vokalden geliyordu | Vokale çift ses |
| Son nakarat öncekilerden büyük değil; kıta 2 tekdüze | Yargı. Kıta 2'nin 5.–6. ölçüsü zaten davulsuz (soru satırı) | Yeni katman eklenmedi |

### Bantta olmayanlar (dördüncü turun sonunda)

- **Hi-hat güçlü − zayıf farkı nakaratta 10,7–10,9 dB** (hitlerde en çok 8,9). Zayıf vuruşları güçlendirmek kıtayı düzeltti, nakaratı değiştirmedi; sebep bulunamadı.
- **Davul tepe/ortalama 18,2–18,9 dB** (hitlerde en çok 17,8). Üçüncü turdaki 19–21'den indi, banda girmedi.
- **Son nakaratta eşlik toplamın −5,6 LU'sunda** (bant −9,4 … −6,8) ve 250 Hz altı payı 0,13 (bant 0,16–0,39): son nakarat bilerek kalabalık, katmanların çoğu orta bölgede.
- **Eşliğin 4 kHz üstü payı 0,01–0,02** (hitlerde 0,00–0,01).
- **Karışımda 90–300 Hz payı 0,33** (bant en çok 0,30). Fazlalık altyapıdan değil vokal kanalından geliyor; daha fazla kısmak sesi inceltir, bırakıldı.
- **Kıtalarda vokalin oynaklığı ve tepe/ortalaması** bandın üstünde; kıtada vokal bilerek dar.
- **Vokal yine bilerek önde:** geri kalanın 0,7–2,0 LU üstünde (hitlerin üst çeyreği −0,1).

İki yana açılan ses şu an tek kaydın kopyasından üretiliyor; kullanıcıdan nakaratın iki ayrı kaydı istendi. La minör rehber önizlemesi yeni altyapıyla yeniden üretildi ama depoya girmiyor; depodaki `onizleme/hype_*` dosyaları hâlâ ilk hype düzenini çalıyor.
