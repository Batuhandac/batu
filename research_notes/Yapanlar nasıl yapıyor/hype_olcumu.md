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

