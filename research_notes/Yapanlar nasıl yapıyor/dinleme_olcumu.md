# Dinleme ölçümü: hitler nasıl duyuluyor

17 Aralık 2026. Söz kâğıdına değil, sesin kendisine bakıldı: davul nerede vuruyor, hangi kanal ne kadar önde, söz ne hızla ve hangi uzunlukta notalarla söyleniyor.

## 1. Yöntem

- **Kesitler.** 81 ayrı şarkının herkese açık 30 saniyelik önizleme kesiti: Spotify Türkiye günlük listesinden 59, referans dört isimden (Emir Can İğrek, Zeynep Bastık, Çakal, BLOK3) 25; üçü iki kümede birden. Bir şarkı iki kümede iki ayrı kayıtla geçiyordu, biri atıldı. Önizlemeler çoğunlukla nakarat çevresinden kesilmiş.
- **Kanallara ayırma.** Her kesit `demucs htdemucs` ile dört kanala ayrıldı: davul, bas, vokal, öteki çalgılar.
- **Ölçme.** [`muzik/araclar/dinle/olc.py`](../../muzik/araclar/dinle/olc.py). Tempo ızgarası davul kanalından; davul vuruşları on altılık adımlara (ölçüde 16 adım; 0 = 1. vuruş, 4 = 2. vuruş, 8 = 3., 12 = 4.) oturtuldu; kick, trampet ve hi-hat frekans bandına göre ayrıldı. Vokalde perde izi (pYIN) notalara bölündü, hece sayısı enerji tepelerinden sayıldı.
- **Çalgı etiketi.** "Öteki çalgılar" kanalı AudioSet üzerinde eğitilmiş bir etiketleyiciden (AST) geçirildi: [`etiket.py`](../../muzik/araclar/dinle/etiket.py).
- **Bizim kayıt aynı yoldan geçti.** Utanmasam'ın rehber vokalli miksinden üç kesit (iki nakarat, bir kıta) aynı betikle ölçüldü.
- İndirilen kesitler, ayrılmış kanallar ve yazıya dökülen sözler depoda yok; yalnız toplu sayılar var.

Kümeler: **hepsi** 81 · **bizim tempo** (85–105 BPM) 38 · **referans dört isim** 25. Sayılar ortanca (alt çeyrek–üst çeyrek).

## 2. Cetvel ne kadar doğru: kendi notamızla sınama

Utanmasam'ın notasını biz yazdık, yani doğru cevabı biliyoruz. Aynı betik bizim kayda tutulunca:

| Ölçü | Gerçek (notadan) | Betiğin ölçtüğü | Karar |
|---|---|---|---|
| Hece hızı (v4 nakarat, söylenen sürede) | 2,01 /sn | 2,05–2,09 | güvenilir |
| Ortanca nota süresi (v4) | 0,50 vuruş | 0,55 | güvenilir |
| Uzun nota payı, adım/atlama karışımı | | yakın | güvenilir |
| Bir ölçülük ritim tekrarı | | kabaca doğru | yön olarak güvenilir |
| Notanın vuruşa oturduğu yer (vuruşta / arada sekizlik / on altılık) | 0,49 / 0,40 / 0,11 | 0,35–0,41 / 0,21 / 0,37–0,44 | **güvenilmez** |
| İki ölçülük ritim tekrarı | 0,84 | 0,30 | **güvenilmez** |
| "Aynı nota" payı (bağlı söylenen yapay seste) | %18 | %3–8 | **güvenilmez** (tekrarlanan notaları birleştiriyor) |
| Kick'ten iki adım sonra gelen trampet | var | sayılmıyor | **güvenilmez** (kick'in kuyruğu trampeti kick'e benzetiyor) |
| Eski miksimizde kick sayısı | 1,0 /vuruş | 2,8 | **güvenilmez** (808 bas kick sanılıyor) |

Hece hızı gerçek seslerde ikinci bir yolla da sınandı: 40 hitin vokal kanalı konuşma tanıyıcıdan (faster-whisper) geçirildi, tanınan kelimelerin hecesi sayıldı. Küme ortancası aynı çıktı (2,76'ya karşı betiğin 2,79'u); tek tek şarkılarda fark ortanca 0,36 hece/sn, korelasyon 0,58. Yani hece hızı küme düzeyinde güvenilir, tek şarkı için kaba. Kalan 41 şarkıyı beklemeden tanıyıcıyı durdurdum.

Sonuç: aşağıda yalnız güvenilir çıkan ölçülerden karar çıkarıldı. "Söz vuruşun neresine oturuyor" sorusuna bu cetvel cevap veremiyor; o yüzden o konuda bir iddia yok.

## 3. Davul

### 3.1 Trampet nerede

| Küme | Düz (trampet 2. ve 4. vuruşta) | Yarı zaman (trampet 3. vuruşta) | Belirsiz ya da davulsuz |
|---|---|---|---|
| Hepsi (81) | 54 | 13 | 14 |
| Bizim tempo (38) | **31** | 2 | 5 |
| Referans dört isim (25) | 18 | 3 | 4 |

Utanmasam v4 yarı zamandı: trampet yalnız 3. vuruşta. Bizim tempodaki 38 hitin 2'si böyle.

### 3.2 Bizim tempodaki düz davullu şarkılarda adım doluluğu

Bir adım, şarkının ölçülerinin %40'ından fazlasında doluysa "dolu" sayıldı.

| | Adım (şarkıların yüzde kaçında dolu) |
|---|---|
| Kick | 0: %100 · 10 (3'ün "ve"si): %53–59 · 2, 3, 6, 8: her biri %19–28 |
| Trampet | 4: %84–86 · 12: %97 |
| Hi-hat | 0: %88–90 · 10: %56–62 · 8: %41–47 · 6: %44–45 · 2: %34 · 14: %28–31 |

Hi-hat seyrek: vuruş başına 1,3 (0,9–1,7). Hızlı on altılık hi-hat dizisi neredeyse yok (payı %2). v4'te hi-hat her on altılıkta vuruyordu.

Vuruş başına sayılar (hepsi / bizim tempo): kick 1,00 (0,71–1,36) / 1,07 · trampet 0,72 / 0,87 (0,62–1,16) · hi-hat 1,16 (0,80–1,60) / 1,30.

### 3.3 Şarkı şarkı (bizim tempo, 38 şarkı)

Dolu adımlar. Trampet sütununda 4 ve 12 dışındakiler çoğunlukla vurmalı çalgı ya da gitar vuruşu.

| Sanatçı | Şarkı | BPM | Tip | Kick | Trampet |
|---|---|---|---|---|---|
| Ahiyan | Kralın Kızı | 89 | düz | 0,2,15 | 0,2,4,12 |
| Ahiyan | Rüya Gibiydin | 87 | düz | 0,7,8,15 | 4,12 |
| Ati242 | Maraton | 100 | düz | 0,10 | 4,12 |
| Ati242 | TAMPONTAMPONA | 100 | düz | 0,3,6,10 | 4,12 |
| AURA | 2036 | 93 | belirsiz, her vuruşta kick | 0,4,8,12,14 | 6,11,14 |
| BEGE | Medcezir | 91 | belirsiz, her vuruşta kick | 0,4,8,12 | 3,6,11,14 |
| BEGE | Yeniden | 87 | belirsiz | 0 | 7,12 |
| BLOK3 | aklina ben gelicem | 100 | düz | 0,2,6,9 | 4,12 |
| BLOK3 | Değiştiremezsin Yazılmışsa | 100 | düz | 0,3,9,10,14 | 4,12 |
| BLOK3 | git | 86 | düz | 0,9,10,13 | 4,12 |
| BLOK3 | KUSURA BAKMA | 100 | düz | 0,10 | 4,8,12 |
| BLOK3 | Kırgınım | 100 | düz | 0,10 | 12 |
| BLOK3 | napıyosun mesela ? | 92 | düz | 0,10 | 4,12 |
| BLOK3 | Sebebi Yar | 94 | düz | 0,10 | 4,12 |
| BLOK3 | SEVMEYI DENEMEDIN | 100 | düz | 0,10 | 4,12 |
| Burcu Güneş | Aşkın Beni Baştan Yazar - A.B.B.Y. | 100 | düz, her vuruşta kick | 0,4,8,12 | 0,2,3,4,6,8,10,11,12,14 |
| Candan Erçetin | Gamsız Hayat | 90 | düz | 0,3,15 | 0,3,4,6,8,11,12,14 |
| Dedublüman | Acı Bal - Dedub Sessions II | 95 | düz | 0,3,10 | 4,9,12 |
| Ebru Gündeş | Beyaz | 87 | düz | 0,6,14 | 4,8,10,12 |
| Emir Can İğrek | Beyaz Skandalim | 90 | düz | 0,3,6,11 | 4,9,12 |
| Emir Can İğrek | Can Dostum | 94 | belirsiz, her vuruşta kick | (davul yok, gitar vuruşu) | |
| Emir Can İğrek | Kor | 93 | düz | 0,2,7,9,10 | 4,6,8,12,14 |
| Emir Can İğrek | Nalan | 91 | düz | 0,6,8 | 0,3,4,6,8,11,12,14 |
| Eypio | Sana Rağmen | 101 | yarı zaman | 0 | 8,12 |
| Eypio | Şahidim | 86 | belirsiz | 0,6,10 | 3,9 |
| manifest | Daha İyi | 98 | düz | 0 | 4,12 |
| Murat Boz | Gün Ağardı | 100 | düz | 0,6,8 | 3,12 |
| Samet Kardeşler | Bu Aşk | 96 | düz | 0,3,6 | 4,12 |
| Wegh | Geri Ver | 85 | yarı zaman | 0,6,12 | 2,10 |
| Yalın | Son Aşkım - Remastered | 88 | düz | 0,6,10 | 3,12 |
| Zeynep Bastık | Birakman Dogru Mu | 90 | düz | 0,9,10,13,15 | 4,7,12 |
| Zeynep Bastık | Dargin | 86 | düz | 0,3,6,10,15 | 4,9,12 |
| Zeynep Bastık | Her Mevsim Yazim | 93 | düz | 0,2,5,8,10,13 | 1,4,9,12 |
| Zeynep Bastık | Her Mevsim Yazim Akustik | 90 | düz | 0,5,8,13 | 3,4,11,12 |
| Zeynep Bastık | Kor Sevdam | 90 | düz | 0,2,8 | 6,12 |
| Zeynep Bastık | Lan | 102 | düz | 0,8 | 2,6,12 |
| Zeynep Bastık | Uslanmiyor Bu | 86 | düz | 0,3,7,10 | 4,12 |
| Çakal | Imdat | 89 | düz | 0,2,5,8,13 | 2,4,7,9 |

Kick'i yalnız 1. vuruşta ve 3'ün "ve"sinde (adım 0 ve 10) olan altı şarkı var: BLOK3'ün beşi (Sebebi Yar, KUSURA BAKMA, Kırgınım, SEVMEYI DENEMEDIN, napıyosun mesela ?) ve Ati242'nin Maraton'u. Dördünde trampet tam 2 ve 4'te. Utanmasam v5'in davulu bu kalıp. Kalıp bir ritim, kimsenin kaydı değil; ses örnekleri bizim.

## 4. Kanal dengesi

Her kanalın gürlüğü, bütün miksin gürlüğüne göre (dB; sıfıra yakın = önde).

| Kanal | Hepsi | Bizim tempo |
|---|---|---|
| Davul | −5,1 (−7,0 … −4,1) | −4,7 (−6,5 … −4,1) |
| Bas | −6,4 (−8,7 … −4,7) | −7,65 (−8,7 … −5,6) |
| Vokal | −5,8 (−6,9 … −4,3) | −5,25 (−7,3 … −4,1) |
| Öteki çalgılar (gitar, tuşlu, yaylı) | −12,8 (−14,9 … −10,6) | −12,1 (−13,9 … −10,2) |

Davul ve vokal önde, eşlik çalgıları hepsinden 7 dB kadar geride. Eşlik çalgılarında saniyede 3,5 (2,6–4,1) atak var: seyrek çalınıyor.

## 5. Söyleyiş

| Ölçü | Hepsi | Bizim tempo |
|---|---|---|
| Hece hızı (söylenen sürede) | 2,96 /sn (2,54–3,29) | 2,91 (2,54–3,25) |
| Vuruş başına hece | 1,71 (1,43–2,03) | 1,85 (1,57–2,14) |
| Ortanca nota süresi | 0,29 vuruş (0,24–0,37) | 0,27 (0,23–0,30) |
| Bir vuruştan uzun notaların payı | %4 (2–8) | %4 (2–6) |
| Uzun notaların süredeki payı | %17 (6–26) | %13 (5–18) |
| Ezgi adımları: aynı nota / komşu nota / atlama / büyük atlama | %15 / %64 / %20 / %7 | %15 / %65 / %20 / %6 |
| Hece başına nota | 1,20 (1,00–1,44) | 1,27 (1,05–1,47) |
| Çarpma (kısa süs notası), 10 saniyede | 2,0 (1,1–3,4) | 2,2 (1,2–3,4) |
| Nota içinde perde oynaması | 15 cent (14–17) | 17 (15–19) |
| Bağlı geçiş payı | %44 (36–57) | %45 (37–53) |
| Bir ölçünün ritminin sonrakinde tekrarı | 0,43 (0,33–0,51) | 0,43 (0,32–0,51) |
| Vokalin kesiti kaplaması | %92 | %89 |
| Cümle arası boşluk | 0,58 vuruş (0,46–0,82) | 0,55 |

Okunuşu:

- Nota kısa: ortanca nota çeyrek vuruş kadar. Uzun tutulan nota az ve seyrek.
- Ezgi merdiven gibi: beş hareketin dördü ya aynı notada kalıyor ya komşu notaya gidiyor.
- Hece başına 1,2–1,3 nota: her dört beş hecede bir hece iki notaya yayılıyor. Süs var ama dozunda (10 saniyede iki çarpma).
- Vokal neredeyse hiç susmuyor; cümle arası boşluk yarım vuruş.

### 5.1 Nakaratta hece yoğunluğu (söz zamanlamasından)

Bu ölçü sesten değil, önceki turda toplanan satır zamanlarından (47 hit; `../Tek şarkı analizi/akis_tempo.md`):

| | Hece /sn | Vuruş başına | İki ölçüde hece |
|---|---|---|---|
| Nakaratlar, hepsi (47) | 2,54 | 1,49 | 11,9 (9,7–16,0) |
| Nakaratlar, bizim tempo (19) | 2,33 (2,14–2,80) | 1,54 (1,34–1,80) | **12,3 (10,7–14,4)** |
| Kıtalar (17) | 2,52 (1,70–3,73) | | |

Utanmasam v4 nakaratı iki ölçüde 8 hece söylüyordu.

### 5.2 Satır sonları: tutuluyor ama düz tutulmuyor (19 Aralık)

Soru: "Sizin ordan geçemeeem" gibi çıkan kelimelerde yanlış olan ne; hitler satır sonu hecesini nasıl söylüyor?

**Yöntem.** 66 önizlemenin ayrıştırılmış vokali; kelime zamanları Whisper'dan, hece sınırları MMS zorunlu hizalamasından (`muzik/araclar/hece_hizala.py`): 1.508 kelime, 3.495 hece. Ardından en az 0,2 sn boşluk gelen çok heceli kelimelerin son hecesi "satır sonu" sayıldı: 229 tane. Hecenin sonu, seviyenin hecenin tepesinden 15 dB düştüğü an. Perde Praat'tan (10 ms). Araç, zamanları bilinen rehber seste sınandı: hece başlangıcı hatası ortanca 14 ms (%91'i 60 ms içinde), süre ilintisi 0,93; uzun notanın sonunu yaklaşık 0,1 sn erken okuyor (bütün kayıtlarda aynı ölçüt kullanıldı).

Vurgu sınıfı yalnız güvenli kurallarla: **U** = son hecesi vurgusuz olduğu kesin kelimeler (-yor'lu fiiller, yeterlik olumsuzu, -medi, "gibi, diye, ama, hâlâ, yine…"), **S** = geri kalan (Türkçede varsayılan: son hece vurgulu), iyelik mi kişi eki mi belli olmayanlar ayrı tutuldu.

| Ölçü (duraklamadan önceki son hece) | Son hece vurgulu (131) | Son hece vurgusuz (30) |
|---|---|---|
| Süre | 0,46 sn (0,33–0,70) | 0,43 sn (0,37–0,56) |
| Süre, vuruş | 0,90 (0,57–1,46) | 0,91 (0,65–1,22) |
| ÷ şarkının ortanca hecesi | 1,76 (1,29–2,65) | 1,56 (1,23–2,24) |
| ÷ kelimenin vurgulu hecesi | – | 1,99 (1,47–2,77) |
| Kelimenin en uzun hecesi son hece | %76 | %77 |
| Seviye: hecenin ikinci yarısı − ilk yarısı | −3,4 dB (−5,2 … −1,7) | −3,7 dB (−5,4 … −2,4) |
| Hece içinde perde aralığı | 2,3 yarım ses (1,4–3,9) | 2,0 (1,3–3,3) |
| Tepe seviyesi, vurgulu heceye göre | – | +0,1 dB (−0,8 … +1,2) |
| Perde, vurgulu heceye göre | – | −0,9 yarım ses (−2,1 … −0,2) |

Kelime cümlenin içindeyse (ardında boşluk yok) son hece 0,20–0,22 sn; yani uzama duraklamadan geliyor, vurgudan değil.

Son hecenin perde biçimi (perdesi okunabilen 219 son; eşik 0,7 yarım ses):

| Biçim | Hepsi | 0,45 sn'den uzun tutulanlar (122) | BLOK3 / Çakal / Poizi (28) |
|---|---|---|---|
| Sonda düşüş | %39 | %34 | %54 |
| Titreşim ya da süs | %20 | %25 | %11 |
| Heceye üstten ya da alttan giriş | %18 | %23 | %14 |
| Sonda çıkış | %12 | %13 | %7 |
| Düz (tek perde) | %11 | **%4** | %14 |

Düşüşün büyüklüğü 1,9 yarım ses (1,3–2,9): gamın bir basamağı.

Okunuşu:

- **Son heceyi tutmak hata değil.** Hitlerde duraklamadan önceki hece, vurgulu olsun olmasın, şarkının ortanca hecesinin 1,6–1,8 katı; vurgusuzsa kelimenin vurgulu hecesinin iki katı. `denetim.py`'nin vurgu denetiminde satır sonu hecesini muaf tutması bu yüzden doğru.
- **Yanlış olan düz tutmak.** Uzun tutulan sonların %4'ü tek perdede kalıyor; gerisi düşüyor, titriyor ya da kayarak giriliyor, ve ses sönüyor.
- Vurgusuz son hece vurguludan alçak perdede (bir yarım ses kadar) ama aynı seviyede: ağırlık farkını ses yüksekliği değil perde ve süre veriyor.
- Rehber ses (yapay) sonların %98'ini düz tutuyor; söyleyiş için örnek alınacak şey değil.

**Bizde.** Yazılı ezgide satır sonu süreleri hit bandında (son hece ÷ vurgulu hece 2,1). Kullanıcının kaydında sorun iki yerden geliyordu: işleme zinciri nakaratta sert akortla satır sonlarını tek perdeye düzleştiriyordu (düzeltildi: `vokal_isle.py --son_serbest`, satır sonunda söylenen perde gamın en yakın basamağına oturuyor, yapılan düşüş basamak olarak kalıyor); vurgusuz biten kelimelerin son hecesi ise söylenirken düz tutuluyor, bu yeniden kayıtta söyleyişle düzelecek. Kullanıcının sesine sonradan düşüş eklemek denendi, tutarlı çıkmadı, bırakıldı.

**Vokal hocaları ve yazılı kaynaklar** (alıntılar sayfada doğrulandı):

- Caitlin Smith: "Natural phrasing means being as speech-like as possible."; "It's just as important to not stress an unimportant word as it is to give the important words their glory."; sözü önce şiir gibi sesli oku ([NZ Musician](https://nzmusician.co.nz/?p=37147)).
- Türkçede vurgu: "-AmA- yeterlilik eyleminin olumsuz biçimbiriminin kullanıldığı sözcüklerde vurgu, biçimbirimden önceki seslemdedir. geLEmem, yaPAmaz"; "GELmedi", "geLİyor" ([Ankara Üniversitesi açık ders notu](https://acikders.ankara.edu.tr/mod/resource/view.php?id=88527)).
- Prozodi: "Cümle sonlarındaki heceler, cümle bitişini anlatıyor olmaları sebebi ile daha uzun süreli notaya ya da nota gruplarına karşılık gelebilir." ([Büyükbayram ve Tansever 2020](https://efd.aydin.edu.tr/wp-content/uploads/2020/11/efd_v06i2006.pdf)).
- Bitiş: kelime ünsüzle bitiyorsa "sing through the last consonant and inhale right away" ([Pamelia Phillips](https://www.dummies.com/article/academics-the-arts/music/voice/improving-your-singing-cutting-off-a-note-178790)).
- Kayıt: bölüm bölüm çalış; tekrar sayısı için "somewhere between four and eight strikes a good balance" ([Mike Senior, Sound On Sound](https://www.soundonsound.com/techniques/vocal-comping-editing)).
- Türkçe trap ya da arabesk-pop'ta söyleyişi anlatan sanatçı ya da prodüktör açıklaması bulunamadı.

Sınırlar: ayrıştırılmış vokalde geri vokal ve yankı da var; vurgusuz sınıf 30 kelime; biçim eşikleri (0,7 yarım ses) seçimdir; önizlemeler şarkının 30 saniyesi.

## 6. Çalgılar

Etiketleyici kaba: 81 kesitin 48'inde hiçbir çalgı ailesi eşiği geçmedi, "synth" sınıfı hiç yanmadı. Yalnız en baskın aile sayıldı:

| Baskın eşlik ailesi | Hepsi (81) |
|---|---|
| Gitar / tezeneli telli | 43 (%53; bizim tempodaki 38'in 23'ü) |
| Yaylı | 17 (%21) |
| Piyano / tuşlu | 15 (%19) |
| Nefesli | 4 |
| Akordeon | 2 |

Bizim kayıt da "gitar" okunuyor. Bu tablo yalnız "gitar merkezli şarkı listede azınlık değil" demeye yeter; hangi şarkıda tam olarak ne çalındığını künyeler söylüyor (`muzigi_yapanlar.md`, bölüm 4.1).

## 7. Utanmasam: önce ve sonra

Kâğıt üstünde (nota betiği [`nota_olc.py`](../../muzik/araclar/nota_olc.py), nakarat):

| Ölçü | Hitler, bizim tempo | v4 | v5 |
|---|---|---|---|
| İki ölçüde hece | 12,3 (10,7–14,4) | 8 | 14,5 |
| Vuruş başına hece | 1,54 (1,34–1,80) | 1,0 | 1,81 |
| Bir vuruştan uzun nota | %4 | %31 | %0 |
| Aynı nota / komşu / atlama | %15 / %65 / %20 | %3 / %53 / %44 | %18 / %60 / %23 |
| Bir ölçünün ritminin tekrarı | 0,43 (ölçülen) | 0,35 | 0,86 |

Sesten (dinleme betiği, nakarat kesiti):

| Ölçü | Hitler, bizim tempo | v4 | v5 (iki nakarat kesiti) |
|---|---|---|---|
| Davul tipi | 38'in 31'i düz | yarı zaman | düz |
| Davul (dB) | −4,7 (−6,5 … −4,1) | −7,6 / −7,0 | −5,8 / −5,2 |
| Bas (dB) | −7,65 (−8,7 … −5,6) | −5,6 / −5,0 | −6,4 / −5,9 |
| Öteki çalgılar (dB) | −12,1 (−13,9 … −10,2) | −9,6 / −10,3 | −12,1 / −12,9 |
| Vokal (dB) | −5,25 (−7,3 … −4,1) | −4,5 / −5,3 | −4,1 / −4,7 |
| Hece hızı (/sn) | 2,91 (2,54–3,25) | 2,09 / 2,05 | 2,66 / 2,75 |
| Vuruş başına hece | 1,85 (1,57–2,14) | 1,33 / 1,31 | 1,70 / 1,76 |
| Bir vuruştan uzun nota | %4 (2–6) | %19 / %23 | %5 / %9 |
| Komşu notaya adım | %65 (54–72) | %52 / %53 | %71 / %66 |
| Atlama | %20 (13–26) | %40 / %41 | %25 / %30 |
| Bir ölçünün ritminin tekrarı | 0,43 (0,32–0,51) | 0,26 / 0,37 | 0,40 / 0,35 |
| Ortanca nota (vuruş) | 0,27 (0,23–0,30) | 0,55 / 0,59 | 0,45 / 0,47 |
| Eşlik çalgısı atağı (/sn) | 3,4 (2,3–4,1) | 1,3 / 2,4 | 1,2 / 2,2 |

İkinci kesit nakaratın yanında nakarat sonrasını da içeriyor; uzun notalar oradan geliyor.

İlk on bir satır hit aralığına girdi ya da kenarına geldi. İki satır hâlâ dışarıda:

- **Ortanca nota** hitlerde on altılık kadar, bizde sekizlik. Bir kısmı cetvelden: gerçek seste süs ve titreme bir heceyi birkaç kısa notaya böler, yapay rehber ses bölmez. Ne kadarının gerçek fark olduğu senin kaydınla anlaşılacak.
- **Eşlik atağı** hitlerde saniyede 3,4, bizde 1,2–2,2: gitarımız hitlerdeki eşlikten seyrek çalıyor. Bu turda dokunmadım; "az element" bulgusuyla çelişmeden gitarın ritmini sıklaştırmak bir sonraki denemenin konusu.

Davul programı (nakarat, vuruş başına): kick 0,5 · trampet 0,5 · hi-hat 1,25. Betik bizim trampetin 4. vuruştakini saymıyor (bölüm 2); doğrudan davul kanalına bakınca orada.

Rehber ses yapay olduğu için çarpma, perde oynaması ve bağlı geçiş sayıları hitlerle kıyaslanamaz. Bunları senin sesin getirecek.

### 7.1 v6 (kullanıcının düzeltmelerinden sonra)

v6'da söz ve nakaratın yapısı değişti (`muzik/sarki-02-utanmasam/sozler.md`); nakarat gitarı sekizlik taramaya geçti. Aynı kesitler yeniden ölçüldü:

| Ölçü | Hitler, bizim tempo | v5 (iki nakarat kesiti) | v6 (iki nakarat kesiti) |
|---|---|---|---|
| Davul (dB) | −4,7 (−6,5 … −4,1) | −5,8 / −5,2 | −5,9 / −5,0 |
| Bas (dB) | −7,65 (−8,7 … −5,6) | −6,4 / −5,9 | −6,8 / −5,9 |
| Öteki çalgılar (dB) | −12,1 (−13,9 … −10,2) | −12,1 / −12,9 | −11,9 / −12,0 |
| Vokal (dB) | −5,25 (−7,3 … −4,1) | −4,1 / −4,7 | −3,9 / −5,1 |
| Hece hızı (/sn) | 2,91 (2,54–3,25) | 2,66 / 2,75 | 2,16 / 2,28 |
| Eşlik çalgısı atağı (/sn) | 3,4 (2,3–4,1) | 1,2 / 2,2 | 1,2 / 2,3 |
| Kıtada bir vuruştan uzun nota | %4 (2–6) | %13 | %4 / %6 |

- **Denge** aynı kaldı. Davul, bas ve öteki çalgılar hit aralığında; rehber vokal üst sınırda (ilk kesitte 0,2 dB üstünde).
- **Hece hızı** sesten ölçümde hitlerin alt çeyreğinin altına indi. Bu sayı yapay seste oynak: aynı notalar iki ayrı söyletişte ilk kesitte 2,48 ve 2,16 ölçüldü. Kâğıt üstünde nakarat hâlâ hit ortancasının biraz üstünde (iki ölçüde 13,5 hece; hitlerde 12,3). İki ölçü ayrışıyor, çünkü sesten ölçüm hitlerde geri vokali ve süs notalarını da hece sayıyor; tek sesli yapay rehberde bunlar yok. İkinci kesit ayrıca nakarat sonrasındaki uzun "Ah"ı içeriyor.
- **Eşlik atağı** gitar her sekizlikte vurduğu hâlde neredeyse değişmedi. Ya bu ölçü hafif tarama vuruşlarını saymıyor ya da eşliğimiz hitlerdeki gibi öne çıkan bir çalgı cümlesi taşımadığı için seyrek okunuyor. Hangisi olduğunu bu cetvelle ayıramadım; açık duruyor.

## 8. Sınırlar

- 30 saniyelik kesit şarkının tamamı değil; çoğu nakarat. Kıta ile nakarat arasındaki fark bu ölçümde yok.
- Kanallara ayırma kusursuz değil: 808 bas davula, gitar vuruşu trampete sızabiliyor.
- 81 şarkının 10'u BLOK3. Kümeler onun ağırlığını taşıyor.
- Cetvelin güvenilmez çıkan ölçüleri bölüm 2'de; onlardan sonuç çıkarılmadı.
- Çalgı etiketleyicisi kaba (bölüm 6).
- Sayılar "hitler böyle duyuluyor" der, "böyle yaparsan tutar" demez.
