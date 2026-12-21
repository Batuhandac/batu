# Utanmasam: denetim (v8 → v9)

17 Aralık 2026. "Benim görmediğim yönler de olabilir; her yönden, en ufak her şeye bak" dedin. Bu dosya o bakışın kaydı: neye bakıldı, ne bulundu, ne düzeldi, ne bilerek bırakıldı, ne açık kaldı.

**18 Aralık eki (v10).** Nakaratın son iki satırı kullanıcının cümlesiyle değişti (`sozler.md`, "v9'dan v10'a"). Bu dosyadaki ölçümler v9'a ait; değişenler: rehber vokal artık 390 nota (385'ti; dört tonda 390/390, ±50 cent), nakarat iki ölçüde 13,8 hece (13,2), vurgu işareti yine 4 kelime (76 kelimede), hemen sonraki satırla kafiye %39 (%21). Düzeltme 6'daki "tek kelime" kuralı artık geçerli değil: son nakaratın son satırının ilk yarısı farklı. Rehberin nakaratı yazıya döküldü (Mi minör ve Do minör): yeni iki satır ikisinde de doğru çıktı; eski satırlardan "gelicem" ikisinde de yanlış okundu ("gideceğim", "yiyeceğim"), bu yapay rehber sesin sınırı.

Kısa sonuç: 21 kusur düzeltildi (6 söz, 7 ezgi, 8 müzik ve miks). Ölçülebilen her şey ya hit bandında ya da bandın dışında kaldığı yer gerekçesiyle aşağıda yazılı. Ölçülemeyen üç şey sende: sesin, hikâyen, kulağın.

## 1. Neye, neyle bakıldı

Üç ayrı okuyucu (ajan) çalıştı; her bulguyu uygulamadan önce kendim doğruladım. Ajanların beğenisi ölçü sayılmadı; yalnız somut, sınanabilir kusur ve kaynak arandı.

| Bakış | Nasıl | Karşılaştırma |
|---|---|---|
| Soğuk okuma | Şarkıyı ilk kez gören bir okuyucu söz, ezgi ve nefes kâğıdına baktı: 22 bulgu | Yok; her bulgu tek tek sınandı |
| Kural denetimi | Depodaki bütün araştırma notlarındaki ölçütler tek tek şarkıya uygulandı: 24 "tutmuyor", 11 "bilinemez", 14 "tutuyor"; notların kendi içinde çeliştiği 11 yer | Notlardaki hedefler |
| Yayın öncesi ölçütler | Kayıt, miks, master, teslim ve kısa video için 18 ölçüt, kaynaklarıyla | `research_notes/Yapanlar nasıl yapıyor/yayin_oncesi.md` |
| Vurgu ve ezgi | `araclar/denetim.py`: her kelimenin vurgulu hecesi ezgide de en ağır hece mi (süre, vuruş, perde) | `vurgu.json` |
| Ezgi ve akor | Aynı betik: uzun ya da güçlü vuruştaki her nota akorun sesi mi, gamın içinde mi | Akor tablosu |
| Nefes | Aynı betik: kesintisiz söylenen en uzun yer, en kısa nefes boşlukları | Zamanlama |
| Ses aralığı | Aynı betik: bölüm bölüm en kalın ve en tiz nota, ortalama perde, tepede geçen süre | |
| Kafiye | Satır sonu sesleri; 110 liste hitinde aynı sayım | 110 hit |
| Söz ölçümü | `araclar/konusma_olc.py`: on ölçü | 4,6 milyon kelimelik yazışma, 110 hit |
| Çakışma | Yeni gelen her satır dört katalogda ve indirilmiş sözlerde arandı (dokuzuncu tur) | `ozgunluk.md` |
| Miks | `araclar/karisim_olc.py`: bölüm bölüm yükseklik, parlaklık, genişlik; 30 saniyelik pencerede on ölçü | 84 hit önizlemesi |
| Kanal dengesi ve davul | Kayıt kanallarına ayrılıp ölçüldü (davul, bas, çalgı, vokal; vuruş kalıbı) | 81 hit |
| Kendi kanallarımız | Davul ve çalgı kanalları doğrudan ölçüldü (ayırma aracının göremediği yerler için) | |
| Perde | Rehber vokalin 385 notası tek tek | ±50 cent |
| Anlaşılırlık | Rehber vokal konuşma tanımaya verildi, çıkan yazı sözle karşılaştırıldı | Söz |
| Duraklar, yükseklik, tepe, süre | Her önizleme dosyasında | |
| Kısa video kesitleri | Dokuz kesitin başı ve sonu hece zamanlarıyla karşılaştırıldı | |

## 2. Bulunan ve düzeltilen

### Söz

| # | Kusur | Dayanak | Yapılan |
|---|---|---|---|
| 1 | "Saat üç, yine içtim" | 87 liste şarkısının hiçbirinde saat söylenmiyor | "Kafam güzel yine, elimde telefonum". Senin "elimde telefonum"un duruyor |
| 2 | "Sokağından geçiyorum, 'yolum düştü' diye" nakaratla çelişiyordu: kapısına gidemeyen adam sokağından geçiyor | Soğuk okuma | "Sizin ordan geçemem, yolumu değiştirdim": artık utanan adamın yaptığı şey |
| 3 | İlk yazdığım yedek satır ("Sokağından geçemem…") bilinen bir şarkıya fazla yakındı | Tan Taşçı, "Sokağından Geçmezdim" (2025); nakaratı aynı kalıp | Eledim; yukarıdaki satır dört katalogda başlık olarak yok |
| 4 | Kıta 2'de kafiye yoktu (diye / miyim / fotoğraflara / yanıyor) | Hitlerde satırların %46'sı sonraki iki satırdan biriyle kafiyeli | değiştirdim / miyim / fotoğraflara / hâlâ. Bütün şarkıda üç kafiye ölçüsü de banda girdi (aşağıda) |
| 5 | "geç-" kökü dört kez (geçti, geçmedi, geçiyorum, geçen) | Soğuk okuma | "geçen" → "dün", "geçiyorum" çıktı. Kalan üçünden ikisi senin satırındaki söz oyunu (geçti / geçmedi) |
| 6 | Son nakarat öncekilerle birebir aynıydı | Notlardaki kural: son nakaratta tek kelime değişir | "Hiç bitmemiş gibi" → son nakaratta "Hiç gitmemiş gibi" |

"Ben silemedim hiçbirini, canım yanıyor" da "Ben silemedim, canım yanıyor hâlâ" oldu (kafiye için; "hâlâ" senin v6'daki satırından).

### Ezgi ve söyleyiş

| # | Kusur | Önce | Sonra |
|---|---|---|---|
| 7 | Vurgu ezgiye ters düşüyordu: "ka-PI-na", "hiç-bi' ŞEY", "NA-ber" yerine "na-BER" | 75 çok heceli kelimenin 15'i işaretli | 4'ü işaretli (geçti, özledim, adın, bana; aşağıda) |
| 8 | Nakaratın en tiz notasının ve "Ah…"ın önünde nefes yeri yoktu | Boşluk yok | "Ah…"tan önce 0,66 sn; kesintisiz en uzun yer 4,8 sn; en kısa nefes 0,34 sn |
| 9 | Nakarat öncesinde "bakıyorum bi' / basamıyorum" diye bölünüyordu; heceler vuruşların arasına düşüyordu | "Bi'" ilk satırın sonunda | "Bi'" ikinci satırın başında; iki satır arasında yarım vuruş; heceler ızgarada |
| 10 | Nakarat kıtadan yükselmiyordu: kıtalar nakaratın notasına çıkıyor, köprü en tepede uzun kalıyordu | Nakarat ortalaması kıtadan 1,65 yarım ses yukarıda; köprünün %43'ü en üst iki notada | 2,1 yarım ses; kıtanın tepesi nakaratınkinden 3 yarım ses aşağıda; köprüde %7 |
| 11 | "gel" ile "dicem" yapışıktı | Arada boşluk yok | "gel" tek başına, ardından çeyrek vuruş |
| 12 | Kıta satırlarının hepsi aynı yerden giriyordu | Dört satır da yarım vuruşta | Üçüncü satır (davulun sustuğu yerin ardından) yarım vuruş geç giriyor |
| 13 | Satır sonları `gitar.md`'de "bir vuruş tutulur" yazıyordu, notada üç çeyrekti | 0,75 vuruş | 1 vuruş (nakarat öncesine bağlanan iki satır hariç). "telefonum"un son hecesi kick'le aynı yere geliyor |

### Müzik ve miks

| # | Kusur | Önce | Sonra | Hitler |
|---|---|---|---|---|
| 14 | 4. vuruştaki trampet duyulmuyordu: kick'in uzun kuyruğu örtüyordu | Ayrıştırılmış kayıtta trampet yalnız 2. vuruşta | 2 ve 4'te (nakarat ölçülerinin %80–99'unda) | 2 ve 4 |
| 15 | Orta bant boştu (gitar geride) | 300–2000 Hz payı 0,15–0,19 | 0,23 | 0,26 (0,19–0,36) |
| 16 | Kayıt dardı | Yan / orta −14,6 dB | −12,1 dB | −10,3 (−12,3 – −8,1) |
| 17 | Fazla sıkıştırılmıştı | Tepe / ortalama 10,5 dB; 3 saniyelik yükseklik aralığı 0,5–0,9 LU | 11,6 dB; 1,7 LU | 12,2 (11,1–13,5); 1,5 (0,8–2,4) |
| 18 | Nakarat girince şarkı büyümüyordu | Nakarat kıtadan +0,3 LU | +1,1 LU (Sol minörde +1,2); parlaklık 1,3 kat | Hedef sayı yok; artı olmalı |
| 19 | Alt uç fazlaydı | 90 Hz altı pay 0,73 (kural denetiminin ölçümü) | 0,40 | 0,41 (0,31–0,55) |
| 20 | Belge ve kod uyuşmuyordu | `uretim.py` başlığı eski şarkıyı anlatıyordu; `sozler.md` yaylıyı yalnız son nakaratta sayıyordu | İkisi de düzeltildi (yaylı nakarat öncesinde de var) | |
| 21 | Kısa video kesitleri kelime kesiyordu | 5. kesit önceki satırın son hecesinin içinde başlıyordu | Kesitler hece zamanlarından hesaplanıyor | |

Miksin 30 saniyelik penceresinde (nakarat öncesinden nakarat sonrasına) on ölçünün onu da hit bandında; iki tonda da.

## 3. Bakıldı, bilerek bırakıldı

| Konu | Bulgu | Neden bırakıldı |
|---|---|---|
| Senin satırların | Soğuk okuyucu "sevicem", "Çocuklara", "elimde telefonum", "şu tuşa"yı da sorguladı | Senin kulağın ajanın beğenisinden önce gelir. Hiçbirine dokunulmadı |
| "gel" yerine "dön" | Soğuk okuyucunun önerisi | "Dön" ilk turda Sezen Aksu'nun "Geri Dön"üne yakınlığı yüzünden çıkmıştı |
| Kalan dört vurgu işareti | "geçti", "özledim": tırnak içindeki sözler, konuşur gibi ilk heceden vuruluyor. "adın", "bana": son hece daha uzun ama ilk hece vuruşta | Söyleyince düzeliyor mu, senin kaydınla anlaşılır |
| Akor dışı notalar | Süreye göre %69 akor sesi, %31 gam içi geçiş, gam dışı yok | Geçiş notaları ezgiyi yürütür; gam dışı olmaması yeterli |
| Kick seyrek | Vuruş başına 0,5; hitlerin yarısı 0,75–1,36 | BLOK3'ün beş hitinin ve Ati242'nin "Maraton"unun kalıbı (1'de ve 3'ün "ve"sinde); v5'te bilerek seçildi |
| Kancayla açılış | Notlar çelişiyor (aşağıda). İlk tam nakarat 0:36; bir not 0:31'i sınır sayıyor | Kanca ilk saniyede; ilk kıta 20 saniye |
| Başlık tezahüratı yok | Notlar nakarat sonrasında başlığın üç kez söylenmesini öneriyor | "Utanmasam çok fazla, sıktı" dedin; 10 kez geçiyor |
| Sokak yazımı | Bir not şarkı başına 0–2 bozuk yazım sayıyor; bizde 11 biçim | Seçtiğin yön: "sokak ağzı" |
| Satırlar uzun | Notlar 8–12 hece istiyor; nakarat iki ölçüde 13,2, kıtalar 14 | Kayıtlardan ölçülen hitler iki ölçüde 12,3 (11–14) söylüyor; kıta beyitleri tek başına kesilebilsin istedin |
| İki ayrı kıta | Söylenen 34 satırın 15'i tekrar (%44); bir not %53–73 istiyor | İkinci kıtanın her beyiti ayrı bir kısa video anı |
| Köprü | Ersay Üner'in sekiz hitinde köprü yok | İki satır; neden utandığını söyleyen tek yer ("Büyük konuştum, haklıydın") |
| Telefon | Beş satır telefonun etrafında; liste şarkılarında seyrek (87'nin 6'sı) | İkisi senin satırın. Fazla geldiyse bir kıta telefonsuz yazılır |
| "Kafam güzel yine" | İçki ima ediyor | RTÜK 2025'te Spotify'a argo ve küfürlü içerik yüzünden ceza kesti; bu satır o türden değil ama radyo için sorun olursa değişir |

## 4. Açık kalanlar

Bunlar ölçülemiyor ya da benim elimde değil.

**A. Hikâye (sende).** Kural denetiminin altı bulgusu aynı yere çıkıyor: sevgilinin bir huyu ya da ona nasıl seslendiğin yok; alıntılar genel ("gel", "geçti", "naber"); tek bir sahne yok; seyrek kelime payı %7 (hitlerde %13–23); olay uydurma. Bunları ben uydurarak kapatamam, v7'de denedim ve "fazla özel" oldu. Senin iki üç cümlen kıtaları değiştirecek; nakarat kalıyor.

**B. Ses (sende).** Rehber ses yapay. Aşağıdaki ölçüler onunla hit bandına girmiyor ve senin sesinle yeniden ölçülecek:

| Ölçü | Rehber ses | Hitler |
|---|---|---|
| Ortanca nota (vuruş) | 0,44–0,48 | 0,27 (0,23–0,30): gerçek seste süs bir heceyi birkaç kısa notaya böler |
| Vokalin kapladığı süre | 0,74–0,83 | 0,89 (0,83–0,95): gerçek kayıtta tutulan sesin kuyruğu, çift ses ve ara sesler boşluğu doldurur |
| Kıtada cümleler arası sus (vuruş) | 0,80–0,95 | 0,55 (0,46–0,80) |
| Nota içi perde oynaması (cent) | 9–11 | 17 (14–19) |
| Çarpma, kayma | Yok denecek kadar az | Var |

Tanıma rehber sesin bazı kelimelerini yanlış duyuyor; kayıttan kayda değişiyor. Yeni satırların hepsi her kayıtta doğru duyuldu.

**C. Prodüktör miksi.** Bu altyapı ona verilecek taslak. Eşlik çalgısının atağı kendi kanallarımızda saniyede 2,8–3,1 (hit bandında) ama ayrıştırılmış kayıtta 1,1–2,2 görünüyor: örnek gitarın vuruşu gerçek gitar kadar keskin değil. Gerçek gitar kaydı bunu kapatır. Master yüksekliği bir karar: Spotify −14 LUFS'ta çalıyor; önizlemeler −12 LUFS.

**D. Ezgi benzerliği.** Söz dokuz tur tarandı; ezgi için yalnız istatistik ölçüldü, hiçbir şarkının ezgisine bakılmadı. Yayından önce nakaratı mırıldanarak arama (Google "şarkı ara", Shazam) ve bir müzisyenin kulağı gerekir.

**E. Tutup tutmayacağı.** Hiçbir ölçü bunu söylemez. En yakın sınama: 10 kişiye nakaratı bir kez dinletip ertesi gün mırıldanabilen kaç kişi olduğuna bakmak; kısa videoda hangi kesitin tutulduğunu görmek.

## 5. Notların birbiriyle çeliştiği yerler

Kural denetimi 11 çelişki buldu. Şarkıyı etkileyenler ve hangisine uyduğumuz:

| Konu | Bir not | Öteki not | Uyduğumuz |
|---|---|---|---|
| Açılış | İlk vokal 0:08 civarı, 0:00'da tam kanca olmasın | Kancayla aç | Kancayla açılış |
| Satır uzunluğu ve hız | 8–12 hece, saniyede en çok 2,3–2,5 hece | Kayıtlardan ölçüm: iki ölçüde 12,3 hece, saniyede 2,9 | Ölçüm |
| Başlık tekrarı | 2–5, 4–10, 4–18 kez (üç ayrı not) | | 10 kez; senin sözün |
| Yazım | Ağızdan çıktığı gibi | Bozuk yazım 0–2 | Ağızdan çıktığı gibi; "-yom" hariç |
| Ayrıntı | Tek gece, adı olan arkadaş, yüzü olan sevgili | Üç sanatçının 34 şarkısında ad yok, ayrıntı herkeste olan şey | İkincisi (v8); birincisi senin hikâyenle gelecek |
| Köprü, yeni ikinci kıta | Var | Üner'in sekiz hitinde yok | Var |
| Tekrar payı | %53–73 | Toplam / tekil kelime ≥ 1,8 | İkisi birlikte tutmuyor; %44 |
| Hi-hat | On altılık | Ölçüm: seyrek (vuruş başına 1,3) | Ölçüm |
| 90 Hz altı | En az 0,5 | 0,55–0,70 | 84 önizlemenin ölçümü: 0,41 (0,31–0,55) |

## 6. Ölçüm tabloları

**Kafiye** (110 hit; satır sonu sesine göre):

| Ölçü | Hitler: ortanca (çeyrekler) | v8 | v9 |
|---|---|---|---|
| Sonraki iki satırdan biriyle kafiyeli satır % | 46 (37–61) | 36 | 45 |
| Aynısı, son kelime farklıyken % | 39 (27–53) | 18 | 27 |
| Hemen sonraki satırla kafiyeli % | 28 (13–44) | 15 | 21 |

**Miks** (84 hit önizlemesi; bizde nakarat öncesinden başlayan 30 saniye, Mi minör):

| Ölçü | Hitler: ortanca (çeyrekler) | v8 | v9 |
|---|---|---|---|
| 3 saniyelik yükseklik aralığı (LU) | 1,5 (0,8–2,4) | 0,5–0,9 | 1,7 |
| Tepe / ortalama (dB) | 12,2 (11,1–13,5) | 10,5 | 11,6 |
| 90 Hz altı pay | 0,41 (0,31–0,55) | | 0,40 |
| 90–300 Hz pay | 0,23 (0,17–0,30) | | 0,29 |
| 300–2000 Hz pay | 0,26 (0,19–0,36) | 0,15–0,19 | 0,23 |
| 2–6 kHz pay | 0,04 (0,02–0,06) | | 0,05 |
| 6–16 kHz pay | 0,02 (0,01–0,03) | | 0,03 |
| Ağırlık merkezi (Hz) | 564 (448–764) | | 691 |
| Yan / orta (dB) | −10,3 (−12,3 – −8,1) | −14,6 | −12,1 |
| Mono toplamda kayıp (dB) | −0,39 (−0,62 – −0,25) | | −0,26 |

**Kanal dengesi** (81 hitin bizim tempodaki 38'i; kayıt kanallarına ayrılarak; dB, karışıma göre):

| Kanal | Hitler: ortanca (çeyrekler) | Kıta 1 | Kıta 2 | Nakarat 1 | Nakarat 2 |
|---|---|---|---|---|---|
| Davul | −4,7 (−6,6 – −4,0) | −7,1 | −6,6 | −6,4 | −5,7 |
| Bas | −7,7 (−8,7 – −5,5) | −8,6 | −8,4 | −6,2 | −5,6 |
| Çalgı | −12,1 (−14,1 – −10,0) | −7,0 | −9,3 | −10,1 | −10,5 |
| Vokal | −5,3 (−7,4 – −4,1) | −3,8 | −3,3 | −4,3 | −5,2 |

Hit ölçümü önizlemelerden, yani çoğunlukla nakarattan. Nakaratta dört kanal da bantta ya da kenarında. Kıtada davul ve bas bilerek geride (nakarat büyüsün diye), o yüzden gitar ve ses öne çıkıyor. Rehber vokal öğrenmek için yüksek tutuldu.

**Duraklar ve dosyalar.** Müziğin sustuğu beş yerde altyapı −37 ile −60 dB arasında (nakarat −15 dB): nakarat öncesinin son sözü (iki kez), köprünün sonu, son nakaratın son yarım satırı, kapanış. Kıtalardaki iki davul durağında bas bandı −29 ile −44 dB (öncesi −16 dB). Rehberli önizlemeler −12,3 LUFS, altyapılar −13,9, akustik altyapılar −14,3; tepeler −2,5 ile −4,4 dBFS; süre 167,4 sn. Rehber vokalin 385 notasının hepsi iki tonda da ±50 cent içinde, sessiz nota yok.

**Rehber sesin anlaşılırlığı** (konuşma tanıma, son kayıtlar). Bu turda rehber sese iki düzeltme yapıldı: ezgide nefes olan yerde ses de duruyor ("musun eski" artık "musu neski" diye yapışmıyor); "siliyorum" ve "silemedim"de "l" çift söyletiliyor (yoksa "seviyorum" duyuluyordu; dört denemenin dördünde düzeldi). Hâlâ kayıttan kayda yanlış duyulabilenler: "gelicem" ("gideceğim"), "bi' naber" ("bin haber"), "şu tuşa" ("şu dışa"), kimi yerde "Utanmasam" ("utansam"). Bunlar yapay sesin sınırı; sözü ekrandan takip et.

**Söz ölçümü ve çakışma taraması:** `sozler.md` ve `ozgunluk.md`.

## 6b. 18 Aralık: Gemini ile ikinci okuma

Kullanıcı Gemini'yi bağladı (`araclar/gemini_sor.py`). İki soru gönderildi: nakaratın 31 saniyelik rehber kaydını dinle; sözü oku. Kullanıcının sesi ve hikâyesi gönderilmedi. Her bulgu uygulanmadan önce ölçüldü; aşağıda sonucu.

| Gemini'nin dediği | Ölçüm / kontrol | Sonuç |
|---|---|---|
| Rehberin sözleri büyük ölçüde başka duyuluyor ("Utanmasam" → "Uzanmasam" iki dinleyişte de) | Konuşma tanıma (Whisper) karışımda nakaratı hiç okuyamadı (0 doğru kelime); tek başına vokalde okudu. 6 hit kesitinin 5'inde aynı araç sözü okudu. Vokali ayırıp bant bant ölçünce: 1–4 kHz'de rehber vokal altyapının 1,8 dB altında; 117 hitte (kanallara ayrılmış) ortanca +3,6 dB, çeyrekler +0,8 … +7,0 | **Doğru, düzeltildi.** Rehber vokalde 3 kHz +2 dB; ses varken altyapının ortasında (L+R) 1–4 kHz 5 dB iner (`uretim.py`, `OYUK_DB`). Nakaratta vokal 1–4 kHz'de artık dört tonda +1,9 … +3,5 dB; Whisper nakaratı okuyor (24 kelime). Tüm karışım ölçüleri önceki gibi (Mi minörde 10'un 9'u bantta; yan/orta −11,9 dB). "Uzanmasam" yapay sesin t'si; kullanıcıya t'yi net basması söylendi |
| Vokal altyapının fazla önünde (ilk dinleyiş); vokal nakaratta gömülüyor (ikinci dinleyiş) | İki dinleyiş birbirini tutmuyor; ölçüm ikincisini destekledi | Gemini'nin denge yargısı tutarsız; yalnız ölçümle birlikte kullanılır |
| "Utanmasam sevicem": sevmek bir eylem gibi gelecek zamanla söylenmez; "sevmek" okşamak anlamına da kayar | Sohbet derleminde "sevicem" 60 bin kelimelik sıralamada 52 624., "seveceğim" 35 796. ("seviyorum" 194.). İndirilmiş 363 söz kaydının hiçbirinde "seveceğim / sevicem" yok. "Sevmek = okşamak" anlamı Türkçede var | Kullanıcının cümlesi; kalıyor. Seyrek oluşu kusur da olabilir, ayırt edici de: kararı kullanıcıya bırakıldı. Gemini'nin önerisi: "Utanmasam sarılcam sana eskisi gibi" |
| "'bilmem' dedim" doğal değil; "haberim yok" denirdi | Soru "annem seni sordu" (nasıl, ne yapıyor); "bilmem" tam bu soruya verilen cevap ve satırın anlamı "bilmem / bilmez miyim" karşıtlığında | Katılmadım; kaldı |
| "Hiç gitmemiş gibi": kimin gittiği belli değil | Bilerek böyle (v8'de "Hiç gitmemişim gibi"den çıkarıldı: dinleyen kendi hikâyesini koysun) | Kaldı |
| Utanan, hatalı taraf neden engel koydu, neden ondan "naber" bekliyor? Ne olduğu belli değil | `sozler.md`'deki açık madde ile aynı: kullanıcının "ne oldu" kısmı | Kullanıcının hikâyesi bekleniyor |
| Bilinen bir şarkıya benzeyen satır: bulamadım | Onuncu turda "eskisi gibi" BLOK3 nakaratında bulundu | Benzerlik taramasında Gemini'ye güvenilmez |

Kullanılan modeller ücretsiz katmanın verdiği hızlı modeller (gemini-flash-latest, gemini-3.8-flash); üst modeller ücretsiz katmanda kapalı (429, sınır 0). Ücretsiz katmanda Google gönderileni ürünlerini geliştirmek için kullanıyor.

Not: oyuk ilk başta yalnız rehberde vardı; `vokal_isle.py` de artık aynısını yapıyor (§6c).

## 6c. 18 Aralık: stüdyo vokali (altyapı geri, ses önde)

Kullanıcı: "Altyapı baskın. Ses stüdyoda kaydedilmiş, çok iyi bir aranjörle çalışılmış gibi otursun." 117 hitin kanallara ayrılmış vokali ölçüldü (`araclar/dinle/vokal_olc.py`; vokalin olduğu yarım saniyelik dilimlerde):

| Ölçü | 117 hit: ortanca (çeyrekler) | Rehber, önce (Mi minör: nakarat 1 / 2 / son) | Rehber, sonra |
|---|---|---|---|
| vokal − geri kalan (geniş bant) | −2,5 dB (−4,8 … −0,9) | −3,5 / −3,4 / −2,9 | −1,5 / −1,5 / −0,5 |
| vokal seviyesinin oynaklığı (400 ms) | 3,1 dB (2,2 … 4,2) | 4,6 / 3,7 / 4,3 | 3,4 / 3,0 / 2,7 |
| vokal yan/orta | −13,2 dB (−17,1 … −9,8) | ölçülmedi | −14,0 / −13,8 / −13,3 |

Rehber artık hitlerin sesi önde olanlarının yerinde (üst çeyrek). Öbür üç tonda nakaratlar −1,2 … −2,1 dB, oynaklık 2,6 … 3,4 dB.

Yapılanlar (`araclar/studyo.py`; `uretim.py` ve `vokal_isle.py` ikisi de kullanıyor):

- **Vokal sürme:** 300 ms'lik seviye, ses olan yerde ortancaya doğru çekilir (güç 0,7, en çok ±6 dB). Miks mühendisinin fader'la yaptığı iş.
- **İki kademe kompresör:** hızlı tepe (−24 dB, 4:1, 2 ms) ve yavaş tutkal (−18 dB, 2,5:1, 20 ms).
- **Paralel doygunluk:** 400 Hz–5 kHz arası hafif bozulma, kuru sesin 14 LU altında; ses büyümeden gövdeli duyulur.
- **Satır sonu yankı atışları:** her satırın son hecesi solda noktalı sekizlik, sağda dörtlük gecikmeye gider (12 LU altta).
- **Çift kayıt yalnız son nakaratta, kanca satırlarının altında değil** (son nakaratın 2. ve 4. satırı; ±10 cent, 18 / 27 ms, iki yana, 9 LU altta). İlk denemede bütün nakarat satırlarına konmuştu. Bu, `research_notes/Tek şarkı analizi/tiktok.md` §9 madde 4'e aykırıydı ("kanca satırının altına temiz çift ses yok"), düzeltildi.
- **Altyapı:** ortadaki gitar 2,5 dB geri (orta vokale kalsın). Yan gitarlar 1,5 dB öne: çift kayıt son nakarata çekilince ilk nakaratta genişlik −12,5 dB'e inmişti (hitlerde −12,3 … −8,1); 0,5 dB yetmedi. 808 ve kick 1,5 dB öne, vokal altyapının 2,5 LU üstüne (`VOKAL_DB`), söz bandı oyuğu 3 dB.
- **Aranjman:** her nakarat bir öncekinden büyük: 1. tarama; 2. + parmakla gitar; son: + yaylı, çift kayıt, büyük vuruş.

Karışım (`karisim_olc.py`, 30–60 sn penceresi): Sol ve Mi minör 10 ölçünün 10'unda bantta. Do ve La minörde genişlik −12,33 / −12,42 dB (bandın alt sınırı −12,30), mono kaybı −0,25 / −0,24 (sınır −0,25): sınırda ve kulakla ayırt edilmez, bırakıldı. Nakarat kıtadan +1,3 … +1,5 LU yüksek. Tam duraklarda altyapı −40 dB'in altında.

Anlaşılırlık (Whisper large-v3-turbo, 35,2–76,7 sn; nakaratın 25 kelimelik yazılı hâliyle eşleşen kelime): önceki karışım 8, yeni karışım çift kayıtsız 7, bütün nakarata çift kayıtla 5, rehber ses tek başına 7. Sınırı karışım değil, yapay rehber sesin söyleyişi çiziyor; aradaki fark gürültü düzeyinde. Kullanıcının kaydında eski ve yeni işlem aynı sayıda kelime okundu.

Kullanıcının kaydı: `vokal_isle.py` aynı zinciri kullanıyor. Yeni seçenekler: `--soz_db` (kalın, alçak kayıtta söz bandını aç, gövdeyi kıs), `--oyuk`, `--surucu` (telefon kaydında 0; telefonun otomatik kazancı sesi zaten seviyeliyor, sürme oynaklığı artırdı). Ayar, kaydın söz bandı ve gövde payı hit bandına girecek şekilde seçildi; kayıt, demo ve kişisel ölçümler depoda değil, prova sayfasında.

Sınır: bu bir demo motoru: örnek enstrümanlar ve yapay rehber ses. Stüdyo sesi için kullanıcının stüdyo kaydı ve bir insan prodüktör / miks mühendisi gerekiyor (§4).

## 6d. 18 Aralık: ikinci kayıt (bütün şarkı) ve ezginin genişliği

Kullanıcı bütün şarkıyı La minörde söyledi ve "söz söz gibi olmuş olabilir; bazı yerler daha sert, daha hızlı" diye not düştü. Kayıt, demo ve kişisel ölçümler prova sayfasında, depoda değil. Depoya giren yalnız ezgiyle ilgili bulgu:

| Ölçü (`araclar/dinle/aralik_olc.py`: cümle başına perde aralığı, %10–%90) | 117 hit | Rehber (yazılan ezgi) |
|---|---|---|
| Bir cümlenin gezdiği aralık | ortanca 6,5 yarım ses (çeyrekler 5,2–7,9) | 5,0 |

Yazılan nakaratın ortası kıtanınkinden yalnız iki yarım ses yukarıda (Sol minör yazımında nakarat ortancası Do5, kıta Si bemol4). Ezgi hit bandının altında dar ve nakarat kıtadan yeterince ayrılmıyor: açık madde (§4). Kullanıcının iki tutarlı ritim değişikliği ("sevicem"den sonra beklemeden "seni"; "basamıyo-rum"da "-rum"un yarım vuruş geç gelmesi) onayına sunuldu.

## 6e. 18 Aralık: hype düzeni (BLOK3 / Çakal / Poizi çizgisi)

Kullanıcı gitar düzenini "fena değil ama istediğimiz hype bu değil; bazı bölümler daha hızlı, bazıları daha yavaş olmalı; tek gitar var, prodüksiyonlu bir iş lazım" diye geri çevirdi. Ardından "gitar zorunlu değil, örneklere bak" dedi. Örnekler ölçüldü (`research_notes/Yapanlar nasıl yapıyor/hype_olcumu.md`) ve yeni düzen kuruldu: `araclar/hype.py` (düzen), `araclar/sesler.py` (sentez sesler).

- **Hız hissi davul kalıbıyla değişiyor; tempo 94'te sabit.** Kıta 1 yarım zaman, nakarat düz (BLOK3 kalıbı), kıta 2 drill (triole hi-hat), köprü davulsuz.
- **Çalgılar:** iki yana açık naylon gitar, saz/kanun benzeri tremololu telli, pad, pizzicato, yaylı, koro (son nakarat), zil (kıta 2), piyano (köprü), klarnetle Hicaz cevabı (nakarat sonrası).
- **Telefon sesleri imza:** titreşim, klavye, telefondan "Adın ekranda", ekrana dokunma ile nakarat, sonda çalan telefon.
- **Son nakarat:** rehbere WORLD ile üçlü armoni (formant yerinde kalıyor, Re7 altında Fa diyez).
- **Kişisel kayıt için yeni seçenekler** (`araclar/vokal_isle.py`):
  - `--altyapi`: hazır altyapı dosyası verir (hype altyapısı).
  - `--sertlik_nakarat`: yalnız nakaratlarda autotune.
  - Yazılı notadan uzak söylenen nakarat notaları artık gamdaki en yakın notaya çekiliyor; gerçek autotune da böyle çalışır.

| Ölçü (Mi minör, rehberli) | Hitler | Gitar düzeni | Hype |
|---|---|---|---|
| `karisim_olc.py` bantta | — | 10/10 | 10/10 (Sol 9/10: 3 sn yükseklik aralığı 0,79, sınır 0,80; Do 10/10) |
| Nakarat kıtadan yüksek | artı olmalı | artı | +1,5 LU |
| Hi-hat, vuruş başına (kendi kanallarımız) | 2,11 (1,61–2,23) | ~1,3 | 1,66–2,07 |
| 808 kayması, 10 sn'de | 0,48 (0–0,63) | — | 0–0,5 |
| Vokal − geri kalan (kıta 1 / nakarat 1 / kıta 2 / son nakarat) | −2,5 (−4,8 … −0,9) | −0,5 / −1,5 / −1,5 / −0,5 | −0,4 / −1,4 / −0,2 / −0,5 |
| Konuşma tanıma, 1. nakarat (25 kelime) | — | 5–8 | 9 |

**İlk denemenin kusurları ve düzeltmeleri:**
- 808 kayması 3,9 çıktı: her notanın başındaki perde düşüşü kayma gibi ölçülüyordu. Düşüş kısaltıldı.
- Hi-hat'te on altılık payı 0,45'ti (hitlerde 0,18). Ölçü başına tek on altılık bırakıldı.
- Karışım parlak kaldı (2–6 kHz payı 0,06, ağırlık merkezi 824 Hz) ve dar kaldı (yan/orta −13,7 dB). Trampetin tizi kısıldı ve el çırpma iki yana açıldı (Haas). Eşliğin yan sinyali açıldı, naylon gitar iki ayrı çalışla iki yana kondu.

**Sınır:** Sesler kodla sentezlendi ya da ücretsiz örneklerden geliyor. Ölçüler hit bandında, ama bu bir prodüktörün DAW'da gerçek ses kütüphaneleriyle yapacağı işin yerine geçmez. Hype düzeni yönü gösteriyor; yayın sürümü bu düzenden yola çıkılarak bir prodüktörle bitirilmeli.

## 6f. 18 Aralık (2): kullanıcının kaydı üstünden düzeltmeler

Kullanıcı hype sürümünü kendi sesiyle dinleyip altı not verdi. Ardından "bundan sonra full benim kaydım üstünden gidelim, beni yönlendir: şu kaydı al, sadece şurayı söyle" dedi. Bu yüzden rehber önizlemeleri bu turda yeniden üretilmedi; değişiklikler kaydın işlenişinde ve ezgide. Kayda ait sayılar (seviye, perde, zaman) prova sayfasında, depoda değil.

- **Yankı fazlaydı.** Hitlerle ölçüldü ve hit aralığına indirildi (`research_notes/Yapanlar nasıl yapıyor/hype_olcumu.md` §4).
- **"Her gece özledim" kısık başlıyordu.** Satır öbür kıta satırlarından kısıktı. `studyo.esitle` satırları kendi bölümü içinde eşitliyor (LUFS ile). Bütün satırları tek ortancaya çekmek nakarat ile kıta arasındaki farkı yarıya indirmişti; bölüm içinde eşitleme bu farkı koruyor. Satır içinde kısık başlayan ya da sonu erken sönen heceler en çok 8 dB açılıyor, yalnız perdeli yerde; oda kuyruğu açılmıyor.
- **"Gel dicem sana"nın sonu düşüyordu.** Ölçünce perdenin değil sesin düştüğü çıktı: son hece erken sönüyor. Hece açma bunu kısmen topluyor. Asıl çözüm yeniden kayıt.
- **"Sen de bakıyor musun… / Ben silemedim…" sönüktü.** Kullanıcı iki satırı yazılı ezgiden çok daha dar söylemiş. `--satir 'V2c:sert=0.75,ust=800,db=1.5;V2d:…'` notaları yazılı ezgiye çekiyor ve satırları açıyor. Yine de yeniden kayıt istendi.
- **V1d ezgisi değişti** (kullanıcının önerisi). "Kafam güzel yine, elimde telefonum" eskiden virgülde 0,75 vuruş duruyordu ve 7 vuruş sürüyordu. Artık tek nefes, on altılık ağırlıklı ve 5,5 vuruş: ka-FAM gü-ZEL Yİ-ne e-lim-DE te-le-fo-NUM, "num" 1,5 vuruş. `denetim.py` farkı:
  - "yi" Re, Do minör üstünde ve güçlü vuruşta; adımla akor sesine çözülüyor.
  - Satırdan sonraki nefes payı arttı.
  - Vurgu uyarısı yok.
  - `zamanlama_orijinal.json` ve MIDI yeniden üretildi. Eski kayıt eski zamanlamayla işleniyor (`vokal_isle.py --zamanlama`).
- **Giriş "telefonla kaydedilmiş" gibi olsun mu? (kullanıcının fikri, araştırıldı)**
  - Türkçe hitlerde bunun bir akım olduğunu gösteren kaynak bulunamadı.
  - Lehine:
    - Dar bantlı "telefon sesi"nin kontrastı bilinen bir yöntem ([BMI, The Lo-Fi Effect](https://bmi.com/news/entry/the-lo-fi-effect)).
    - Sesli notla başlayan hitler var ([Loopcloud: Charlie Puth "Attention"](https://www.loopcloud.com/cloud/blog/5178-3-Artists-Who-Used-Voice-Memos-to-Make-Hit-Tracks)).
  - Aleyhine: dinlemelerin %24'ü ilk 5 saniyede geçiliyor ([Lamere 2014](https://musicmachinery.com/2014/05/02/the-skip/)). Girişler ortalama ~5 saniyeye inmiş ([Ohio State](https://news.osu.edu/has-music-streaming-killed-the-instrumental-intro/)). Kanca tam orada.
  - Denendi: `studyo.sesli_not` (220 Hz–6,5 kHz, 2,5 kHz önde, sıkı kompresör, hafif hışırtı, yankısız). Üç sürüm yapıldı: normal, yalnız ilk satır, iki açılış satırı. Konuşma tanıma üç sürümde aynı sonucu verdi; sesli not kancayı anlaşılmaz yapmıyor.
  - Öneri iki satır: altyapı girişte zaten süzgeçli. Karar kullanıcının kulağında.
- **"Adın ekranda" kullanıcının kaydında da telefondan** (`--telefon P1`), rehberdeki gibi.
- **Limitleyici gevşetildi.** Önce −14 LUFS, eşik −1 dBFS. Eski ayar tepe/ortalamayı hit bandının altına itiyordu.
- **Yeniden kayıt için yama:**
  - `--sadece V1c,V1d --lead_kaydet yama.wav`: yalnız birkaç satırın söylendiği kaydı kendi yerine hizalar. Kaydın ne zaman başlatıldığı önemli değil.
  - `--yama yama.wav=V1c,V1d`: o satırları ana kayda koyar. Ses seviyesi yerine geçtiği satırlara eşitlenir.
  - Kendi kaydından kesilen bir parçayla uçtan uca denendi: satırlar yerlerine aynı seviyede oturdu (0,1 dB fark).
- **Kalan:** karışım hit ölçülerinin 10'undan 9'unda bantta. 2–6 kHz payı 0,07 (hitlerde en çok 0,06); kaynak vokalin parlaklığı. Altyapının payı 0,02.

## 6g. 18 Aralık (3): aranjman ve "taşıyan şey"

Kullanıcı iki şey istedi: (1) "Aranjörlüğü ayarla: ek bir alet, daha iyi bir beat, çıkarılacak bir şey var mı; ilk 50 için ne gerekiyorsa." (2) "Emir Can'ın sözlerinde bir şey var; bizde de olabilir, sözde değişikliğe gidebiliriz."

**Aranjman.** Altyapı Gemini'ye dinletildi, her eleştiri 19 hit önizlemesinin kanallarında ölçülerek sınandı (`research_notes/Yapanlar nasıl yapıyor/hype_olcumu.md` §5). Özeti:

- **Eklenen:** imza riff (nakaratın kancasından; naylon gitar + saz benzeri sentez). Nakarat sonralarında ve kapanışta.
- **Çıkarılan:** klarnet cevabı, koro, saz tremolosu, zil arpeji, ilk nakarattaki pizzicato, drill kalıbı.
- **Baştan yapılan:** kick, trampet, el çırpma, hi-hat (hitlerin vuruş boylarına göre).
- **808:** bir pencere yukarı; nakarat kökleri artık telefon hoparlörünün verdiği bölgede.
- **Denge:** davul 4–5 LU geriden hit bandına geldi; öbür çalgılar daraldı.
- **Ana çıkış:** kompresör kalktı, limitleyici yerine yumuşak kırpıcı. Öbür çalgılar artık kick'le çökmüyor.

| Ölçü (kullanıcının kaydıyla, La minör) | Hitler | Önce | Sonra |
|---|---|---|---|
| `karisim_olc.py` bantta | — | 9/10 | 8/10 |
| Nakarat kıtadan yüksek | artı olmalı | +0,9 LU | +1,6 LU |
| Davul, vokalsiz toplama göre (nakarat 1) | −1,8 (−2,5 … −0,7) | −4,6 | −2,0 |
| Öbür çalgılar kick'le pompalanıyor mu (kıta 1) | 0,1 (−1,4 … +0,6) | −2,3 | 0,0 |

`karisim_olc.py` bant dışı iki ölçü:
- 2–6 kHz payı 0,06 (sınırın tam üstünde; kaynak vokalin parlaklığı).
- Yan/orta −12,7 dB (sınır −12,3). Davul ve bas hitlerdeki gibi ortada; öbür çalgılar eskisinden dar.

**Riff ölçümle doğrulanamadı.** Hitlerin kanallarında baskın tek sesli bir üst ezgi çıkmıyor. Riff'in kalıp kalmayacağı kullanıcının kulağına bağlı.

**Söz.** Emir Can İğrek'in 12 sözü ile BLOK3, Çakal ve Poizi'nin 39 şarkısı okundu (`research_notes/Yapanlar nasıl yapıyor/tasiyan_sey.md`). Bizde eksik olan: şarkıyı taşıyan tek bir nesne ve alıntılanacak tek bir görüntü. Öneri üç yerde aynı nesneyi kullanıyor (rehberdeki ad). Söze girmedi; kullanıcının kararı bekleniyor:

| Yer | Şimdi | Öneri |
|---|---|---|
| Nakarat öncesi, ilk satır | Adın ekranda, bakıyorum | Seni "Arama" diye kaydettim |
| Kıta 2, son satır | Ben silemedim, canım yanıyor hâlâ | Ben silemedim, bi' adını değiştirdim |
| Kapanış | Ekrana dokunma, çalan telefon | Telefon titrer; son söz: "Arama" arıyor |

- `denetim.py` farkı (deneme kopyasında): "seni"de vurgu uyarısı (eski satırdaki "adın" uyarısıyla aynı sınıf) ve "nı" hecesi Do minör üstünde güçlü vuruşta Re. Başka yeni bulgu yok.
- Özgünlük taraması: `ozgunluk.md` on birinci tur.
- Risk: kullanıcının yapay zekâ kokusu listesindeki "fazla akıllı". Bu yüzden oyun tek yerde, en sonda ve düz söyleniyor.
- Kapanışın deneme sürümü: `SON=arama` (altyapıda iki titreşim, çalma sesi yok).

## 6h. 18 Aralık (4): ikinci bakış (vokalin genişliği, davul duruşları)

Kullanıcı: "Fena fena iyi. Daha iyisi nasıl olur bir bak, ama doğru yoldayız." Aynı 19 hit önizlemesi yeni yönlerden ölçüldü; altyapı ikinci kez Gemini'ye dinletildi. Sayılar ve tablo: `research_notes/Yapanlar nasıl yapıyor/hype_olcumu.md` §6.

**Vokal zinciri (`vokal_isle.py`, `studyo.py`).** Hepsi hitlerde ölçülüp kullanıcının işlenmiş kaydında farklı çıkan şeyler:

- **Genişlik:** hit vokali iki yana yayılmış (yan enerjinin üçte biri vokalden). Bitmiş sesten iki yana çift ses: `--cift_nakarat`, `--cift_kita`.
- **Islık:** 3–6 kHz payı nakaratta bandın çok üstündeydi, fazlalık "ş/ç/s" anlarındaydı. Islık kesici: `--islik`.
- **Kıtanın altı:** alçaktan söylenen kıtada 250 Hz altı birikiyordu. `--kita_alt`.
- **Seviye:** oynaklık ve tepe/ortalama bandın üstündeydi. Vokal veriyolunda kompresör + yumuşak kırpma: `--sik`.
- **Üst bölge:** telefon kaydında 6 kHz üstü eksikti. `--hava`.
- **Ana çıkış:** sınırlayıcı kalktı, yerine yumuşak kırpıcı geldi (`studyo.kirp`). Sınırlayıcı her kick'te karışımı kısıyor, davul dengesini ve eşliğin kick'le sıçramasını ölçümden gizliyordu.

**Altyapı (`hype.py`, `sesler.py`).**

- **Davul duruşları:** nakaratların 4. ve 8. ölçüsünün son vuruşunda davul ve 808 susar (hitlerde 30 saniyede 2,0 duruş; bizim nakaratta 0 idi).
- **Davul 3 dB geri,** veriyolunda yumuşak kırpma; kick kuyruğu kısaldı.
- **Kick'e yer:** gitar kick'e bağlı kısılıyor; son nakarattaki pizzicato kick'in bastığı sekizliklerde susuyor.
- **Nakaratta gitarın 250 Hz altı** 808'e bırakıldı.
- **Yargıyla eklenenler (ölçüm karşılığı yok):** gerçek el çırpması katmanı (FreePats, CC0); riff'in saz katmanında kaydırma, çarpma ve titreme.
- **Yapılmayanlar (Gemini önerdi, ölçüm desteklemedi):** bendir/darbuka, 808'e üst harmonik, hi-hat'e sağ-sol hareketi.

**Sonuç.** `karisim_olc.py`: 10 ölçünün 9'u bantta (dışarıda: 90–300 Hz payı 0,33; fazlalık vokal kanalından). Bantta olmayanların tam listesi `hype_olcumu.md` §6'nın sonunda.

**Ölçümün yakaladığı hata.** Gerçek el çırpması katmanı davul susturma listesinde yoktu: kıta 2'nin davulsuz soru satırında tek başına çırpıyordu. "Davulun sustuğu yer" sayısı kıta 2'de beklenenin iki katı çıkınca fark edildi; düzeltildi.

**Kullanıcıdan istenen yeni kayıt.** Nakaratın iki ayrı kaydı daha (prova sayfasında kayıt listesi, madde 7): iki yana açılan ses şu an tek kaydın kopyası.

## 6i. 19 Aralık: söyleyiş (satır sonları) ve patlayıcı satır

Kullanıcı: "Bazı kelimelerde sorun var; 'sizin ordan geçemeeem' gibi söylüyor, bu örnekten çok var. Vokal koçları ne diyor, hitler bu kelime okunuşlarını nasıl yapıyor, ona bak. Tekrar okursam vokal örneğindeki gibi robotik olacak." Ayrıca: "Patlayıcı bir söz de lazım."

**Ölçüm.** 66 hit önizlemesinde 229 satır sonu hece hece ölçüldü (`hece_hizala.py`, `satir_sonu_sure.py`, `satir_sonu_bicim.py`). Sayılar ve kaynaklar: `research_notes/Yapanlar nasıl yapıyor/dinleme_olcumu.md` §5.2.

- Hitler duraklamadan önceki heceyi tutuyor (0,45 sn; vurgulu olsun olmasın), ama düz tutmuyor: uzun tutulan sonların %4'ü tek perdede; %39'unda ses sonda bir basamak düşüyor.
- Bu denetimin 1. bölümündeki (vurgu–ezgi) satır sonu muafiyeti ölçümle doğrulandı; değişmedi.
- Yazılı ezgide satır sonu süreleri hit bandında. Ezgi değişmedi.

**Bulunan iki sorun.**

- **İşleme zinciri:** nakarattaki sert akort satır sonlarını tek perdeye düzleştiriyordu; söylenen düşüşler siliniyordu. Düzeltme: `vokal_isle.py --son_serbest 1` (satır sonu notasında söylenen perde gamın en yakın basamağına oturur; 60 ms'den kısa oynamalar sayılmaz). Vurgulu biten sonların biçimi hit bandına girdi.
- **Söyleyiş:** vurgusuz biten kelimelerin (geÇEmem, GEÇmedi, siLİyorum, Gİbi, HÂlâ) son hecesi düz tutuluyor. İşlemle düzelmiyor; sonradan düşüş eklemek denendi, tutarlı çıkmadı, bırakıldı.
- **Geri alınan yönerge:** önceki kayıt listesindeki "gi-Bİ'yi sesini düşürmeden bir vuruş tut". "Gibi"de vurgu ilk hecede ve hitler sonu düşürüyor.

**Yeni kayıt planı (prova sayfası).** Bütün şarkı bölüm bölüm, her bölüm dört beş tekrar; satır satır en iyisi seçilip birleştirilecek. Her satırda yaslanılacak hece ve düşürülecek sonlar "söyleyiş kâğıdı"nda işaretli. Nakaratın tekrarlarından ikisi çift ses olarak kullanılacak (§6h'deki ayrı çift ses kaydı isteği buna bağlandı).

**Patlayıcı satır.** Listedeki alıntılanan satırların kalıpları ve üç aday: `research_notes/Yapanlar nasıl yapıyor/patlayici_satir.md`. Öneri: "Son görülmen az önce / son görüşmemiz geçen sene" (ikinci nakarat öncesi). Söze konmadı; karar kullanıcının.

## 6j. 19 Aralık (2): v11, söyleyiş farkları ve yayın planı

Kullanıcı "Son görülmen" satırını seçti; "Annem seni sordu"yu gülerek söylemek istediğini, "hep aynı olunca şarkı sıradanlaşır" dediğini yazdı; bunun şarkının genelinde doğru olup olmadığını ve yayında tutması için ne gerektiğini sordu.

**Söz (v11).** İkinci nakarat öncesi: "Son görülmen az önce / son görüşmemiz geçen sene" (`tanim.json`: P3, P4; ilk nakarat öncesi P1, P2 aynı). Ezgi ilk nakarat öncesinin çizgisinden; iki satır aynı ritim kalıbında. `denetim.py`: vurgu denetiminde yeni işaret yok (kalan dört işaret eski); "men" ve "ce" Mi♭ akorunun üstünde Re (büyük yedili) tutuyor, nakaratta zaten olan renk (C2, C4, C4z). Özgünlük: `ozgunluk.md`, on ikinci tur.

**Altyapı değişmedi.** Yeni rehber kaydın altyapısı öncekiyle örnek örnek aynı (fark −240 dB); yalnız rehber sesin o iki satırı değişti. Rehber yalnız La minör · hype düzeninde yeniden söyletildi; depodaki önizlemeler (`onizleme/`) bu turda yeniden üretilmedi, ikinci nakarat öncesinde eski söz duyulur.

**Söyleyiş farkları.** Ayrıntı ve kaynaklar: `research_notes/Yapanlar nasıl yapıyor/soyleyis_farklari.md`. Özet:

- Hitlerde cümleden cümleye değişen şey hız ve perde; ses düzeyi neredeyse sabit (29 önizleme; `araclar/soyleyis_cesitlilik.py`).
- Kullanıcının kaydı aynı ölçülerde hitlerin ortasının biraz altında, aralığın içinde; en tekdüze yer Kıta 1.
- Kaynaklar "performans perdeden önce gelir" diyor, belgelenmiş örneklerde bu anlar şarkı başına bir iki tane; aşırı kullanım için uyarı var.
- Hit vokallerinde gülüşü otomatik sayma denemesi doğrulamadan geçemedi (karıştırılan gerçek gülüşlerin %6–8'ini yakaladı); sayı kullanılmadı.

**An haritası** (her bölümde en çok bir an, her biri başka türden; gülüş şarkıda bir kez; nakarat düz):

| Yer | An |
|---|---|
| Kıta 1, "geçti" | Konuşur gibi tek kelime |
| Nakarat | Düz |
| Kıta 2, "bilmez miyim" | Kısa nefes gülüşü (kullanıcının fikri) |
| Kıta 2, "Sen de bakıyor musun…" | Gerçek soru: sonu yukarı |
| İkinci nakarat öncesi | Kuru, süssüz; satırın kendisi an |
| Köprü | İtiraf: kısık ve yakın |
| Son nakarat | Serbest: çatlayan ses, araya giren nida kalır |

Kayıtta: gülüş satırla birlikte söylenir (sonradan eklenmez), tekrar aralarında kayıt kesilmez, her bölümün düz bir tekrarı da alınır. İşlemde: nefesler kesilmez, konuşur gibi söylenen kelimeye tune uygulanmaz (satır bazında `--satir "<anahtar>:sert=…"`; kelime bazında `--konusma`, §6k).

**Yayın planı.** `yayin_plani.md`.

**Eski kayıtlar.** Kullanıcının gitarla söylediği başka şarkıların kayıtları ton, satır sonu alışkanlığı ve hesabın ilk içerikleri için istenildi; ölçüm hattı hazır (ayırma, kelime zamanları, `hece_hizala.py`, `satir_sonu_bicim.py`, ses aralığı). Kayıtlar ve ölçümleri depoya girmez.

## 6k. 19 Aralık (3): şarkıyı bitirmek

Kullanıcı: "Önce şarkıyı bir tamamen bitirelim." Kimlik ve çıkış işleri şarkıdan sonraya kaldı. Bu bölüm şarkının bitmesi için kalan her şeyi ve hazırlananları yazıyor.

**Donduruldu.** Kural: kullanıcının onayladığı hâl kalır; açık bırakılan seçenekler kapanır. Hepsi tek cümleyle geri açılabilir.

| Konu | Karar | Gerekçe |
|---|---|---|
| Söz | v11 | "Son görülmen" onaylandı |
| "Arama" seçeneği | Kapandı | Şarkıda artık bir telefon ekranı satırı var; ikincisi kullanıcının "yapay zekâ kokusu" listesindeki ilk maddeye ("fazla akıllı") girer |
| Altyapı | 18 Aralık (4) düzeni | Kullanıcının "fena fena iyi" dediği sürüm |
| Riff | Kalıyor | Onaylanan sürümde vardı. Hit ölçümü desteklemiyor (§6g); çıkarmak tek argüman |
| Giriş | Normal (sesli not değil) | Onaylanan sürümler böyleydi. Sesli not sürümü aynı kayıttan tek argümanla çıkar; karar kulakla |

**Kalan işler.**

1. Kayıt (kullanıcı). Tek eksik bu. Yedi dosya, yaklaşık 40 dakika: iki kez baştan sona (başta ve sonda), beş bölüm dörder beşer tur. Baştan sona kayıt ana kayıt olur ve akışı verir; bölüm turlarından satır satır en iyisi seçilir. Prova sayfasında her bölüm için bir düğme var: bölümü iki ölçü önden başlatır, tur sayısı kadar çalar, durur. Turlar arasında kayıt kesilmez.

   | Dosya | İçerik | Satır sırası | Tur |
   |---|---|---|---|
   | TAM1, TAM2 | Baştan sona | 0-33 | 1'er |
   | A | Kıta 1 + nakarat öncesi (0:10–0:36) | 2-7 | 5 |
   | B | Nakarat + "Ah… / Bi' utanmasam" (0:36–1:06) | 8-13 | 5 |
   | C | Kıta 2 + "Son görülmen" (1:06–1:32) | 14-19 | 5 |
   | D | Köprü (2:03–2:13) | 26-27 | 4 |
   | E | Son nakarat + kapanış (2:13–2:43) | 28-33 | 4 |

   Son nakarat ayrı bölüm, çünkü an haritasında serbest; kapanıştaki "Bi' utanmasam" öbürlerinden uzun ve nakarat turlarından doldurulamıyor. Açılışın iki satırı nakarat turlarından gelir.
2. Seçme (`kayit_sec.py`): her satırın en iyi tekrarı; yakın olanlar kullanıcıya dinletilir.
3. Karışım ve yayın dosyası (`vokal_isle.py`, `teslim_kontrol.py`).
4. Ezgi için kulak kontrolü (kullanıcı, §4 D): nakaratı mırıldanarak arama. Kayıttan bağımsız, bugün yapılabilir.

**Seçme aracı (`araclar/kayit_sec.py`).** Stüdyodaki "comp". `tara` bir kayıt dosyasındaki tekrarları bulur ve her satırı ölçer; `sec` satır satır sıralar, kesme ve işleme komutlarını yazar.

- Önce söz denetimi: konuşma tanımanın duyduğu söz yazılı sözle karşılaştırılır. Bu olmadan araç başka bölümleri de nakarat sanıp puanlıyordu (ilk denemede bulunan 7 "tekrar"ın 3'ü yanlıştı; denetimle 4 doğru tekrar kaldı, son nakaratın farklı son satırı da ayıklandı).
- Puanda sonradan düzeltilemeyen şey ağır (yutulan hece, anlaşılırlık, tek notada söylenen satır, zamanlama, sönen son hece, kısık giriş), düzeltilebilen hafif (perde). Ağırlıklar ölçüm değil, benim seçimim.
- İlk iki tekrar 5 puandan yakınsa araç seçmez; kulakla seçilir. Gülerek ya da konuşur gibi söylenen tekrarı ayırt edemez; o satırlarda seçim hep kulakla.
- Aynı ezgideki satırlar (nakarat üç yerde) tek kayıttan doldurulur. Tekrarlar yeterince iyiyse her nakarata başka tekrar gider: aynı ses üç kez kopyalanmaz. Ana ses olmayan en iyi iki tekrar o nakaratta iki yana çift ses olur.
- Deneme: kullanıcının tam şarkı kaydındaki üç nakarat ve açılış "tekrar" sayıldı. 18 satır planlandı, 25 parça işlendi (parça başına 13 sn). Çıkan karışımda konuşma tanıma bütün satırları sırasıyla okudu. Vokalin genişliği gerçek çift sesle hit bandında kaldı (yan/orta −12,3 ve −12,1 dB; yapay çift sesle −11,9 ve −12,1; hitlerde −13,2 … −10,2).
- Sınır: ayrı ayrı kaydedilmiş çok tekrarlı dosyalarla denenmedi. Bölümler arası ses dengesi ilk gerçek seçmeden sonra ölçülecek (her dosya kendi tepesine göre ölçekleniyor).

**İşleme aracına eklenenler (`vokal_isle.py`).** Varsayılanlarla çıktı öncekiyle birebir aynı (fark −240 dB).

- `--konusma 'V2b:bilmez miyim;V1b:geçti'`: bu hecelerde akort yok. An haritasındaki konuşulan ve gülünen yerler yazılı notaya çekilmez (§6j'de "henüz yok" denen ayar).
- `--cift_gercek sol.wav,sag.wav`: nakaratta yapay çift ses yerine başka tekrarların kaydı, yapay olanla aynı gürlükte.
- `--nefes 0.45`: yama pencereleri satırdan önce başlar; satır öncesi nefes yamayla birlikte gelir.
- `'#20'` gibi sıra numarasıyla satır seçimi (aynı kodlu satırları ayırmak için), `--yalniz_lead`, `--master_db`.

**Teslim kontrolü (`araclar/teslim_kontrol.py`).** `yayin_oncesi.md`'nin 8–12. ölçütleri tek komutta; `--yaz` ile 24 bit 44,1 kHz WAV yazar. Bugünkü karışımda (kullanıcının eski kaydı) ilk çalıştırma:

| Ölçüt | Karışım | Yazılan dosya |
|---|---|---|
| Gerçek tepe (sınır −1 dBTP) | −0,65: kaldı | −1,05 (dosya 0,4 dB kısıldı) |
| Son sesten sonra sessizlik (en çok 3 sn) | 3,2 sn: kaldı | 1,0 sn |
| Kodlanmış dosyada gerçek tepe, Ogg Vorbis / MP3 96k | −0,1 / — | −0,7 / −0,2 (0'ın altında) |
| Ardışık tam ölçek örnek, doğru akım, mono kayıp, sol-sağ bağıntısı | geçti | geçti |

Kodlanmış dosya için ölçek: 117 hit önizlemesinde (MP3 96k) gerçek tepe ortanca −1,8 dBTP; 24'ü 0'ın üstünde. ffmpeg'in kendi AAC kodlayıcısı kaynağın −3,6 dBFS olduğu bir yerde +2,6 dBTP üretti; bu kodlayıcının kusuru, satır yalnız bilgi olarak yazılıyor.

**Düzeltme: tepe / ortalama aynı biçimde ölçülmemişti.** Hitler 96 kb/sn MP3 önizlemede ölçüldü, bizim karışım çoğu kez WAV'da. Kodlama tepeleri büyütüyor: aynı karışım WAV'da 13,1 dB (bantta), 192k MP3'te 13,7, 96k MP3'te 14,3 dB (hitler 11,1–13,5; yani üstünde). Önceki bölümlerdeki "bantta" sonucu bu ölçü için iyimserdi. Öbür dokuz ölçü biçimden etkilenmiyor. `karisim_olc.py` artık `HIT_BICIMI=1` ile kaydı önce 96k MP3'e kodluyor.

Master sıkılığı taraması (son kattaki yumuşak kırpmaya itiş, aynı biçimde ölçüm):

| İtiş | Tepe / ortalama | Nakaratta kırpma artığı | Öbür ölçüler |
|---|---|---|---|
| 1,5 dB (eski) | 14,4 | −35 dB | aynı |
| 2,5 dB | 13,9 | −30 dB | aynı |
| 3,5 dB | 13,5 (bandın üst kenarı) | −26 dB | aynı |
| 5,5 dB | 12,6 | | 90 Hz altı pay bandın altına düşüyor |

Bitiş sürümü 3,5 ile yapılacak (`--master_db 3.5`). Hit önizlemelerinde tepeye 3 dB'den yakın örneklerin payı bizimkinden yüksek (ortanca %0,75; bizde %0,2): hitler daha sıkı, yani bu yön onlara doğru. Kırpma artığının 9 dB artması kulakla onaylanmalı; ölçüm bunu söylemez.

## 6l. 19 Aralık (4): kayıtlar geldi, üç perde

Kullanıcı yedi dosyalık listeyi beklemeden elindeki her şeyi gönderdi: 11 dosya, biri boş. Kayıtlar üç ayrı perdede çıktı: La minör (iki tam şarkı ve üç bölüm kaydı), Do minör (iki yarım ve bir uzun parça; birlikte tam şarkı), Sol minör (yalnız ilk dakika). İkisi kalın, biri daha ince söylenmiş. Kayıtlar, ölçümleri ve bunlardan çıkan bütün dosyalar depo dışında; burada yalnız karar, araç değişiklikleri ve hitlerden çıkan toplu sayılar var.

**Karar kullanıcının kulağında.** Üç perde de aynı düzenle karıştırıldı (altyapı Sol, Do ve La minörde yeniden yazıldı; La sürümü eskisiyle örnek örnek aynı çıktı, yani üçü aynı aranjman). Prova sayfasında üçünün ilk dakikası yan yana, Do ve La'nın tam şarkısı ayrıca duruyor. Ölçümlerin gösterdiği yön: en yüksek perdede ses daha dolu, daha gür ve hitlerin ortasına daha yakın; en alçak perde hit dağılımının alt ucunda. Bu bir öneri, karar değil: perde seçimi tını ve rahatlık işi, ölçüm bunu söylemez.

**Hit vokalleri hangi perdeden söylüyor** (`araclar/dinle/vokal_perde.py`; 82 bilinen hitin ayrılmış vokal kanalı, sesli çerçevelerin ortanca perdesi, MIDI):

| | %10 | ortanca | %90 |
|---|---|---|---|
| 82 hit | 48,6 (Do3 civarı) | 57,3 (La3) | 65,1 (Fa4) |

BLOK3 48,5–54 (iki şarkıda 57 ve 60), Çakal 53–59, Poizi 50 ve 58, Emir Can İğrek 47–59. 82 şarkının 9'unda ortanca 48,6'nın altında, 17'sinde 52'nin altında, 36'sında 58'in üstünde. Yani kalın söyleyen hit var ama azınlık.

**Vokal kanalının rengi perdeye göre değişiyor** (`araclar/dinle/vokal_bant.py`; vokal kanalının enerjisinin bantlara payı, ortanca; kalın = ortanca perde 52'nin altı, orta = 52–58, ince = 58 üstü):

| Bant | Kalın (17) | Orta (29) | İnce (36) |
|---|---|---|---|
| 150 Hz altı | 0,083 | 0,016 | 0,000 |
| 150–250 | 0,096 | 0,212 | 0,018 |
| 250–500 | 0,304 | 0,305 | 0,238 |
| 500–1000 | 0,255 | 0,208 | 0,321 |
| 1–2 kHz | 0,110 | 0,097 | 0,190 |
| 2–4 kHz | 0,034 | 0,044 | 0,078 |
| 4–6,5 kHz | 0,017 | 0,012 | 0,023 |
| 6,5–10 kHz | 0,029 | 0,017 | 0,026 |
| 10 kHz üstü | 0,016 | 0,011 | 0,010 |

Karışımın vokal ayarı artık perdeye uygun sütunla karşılaştırılıyor: kalın söylenen kayda ince hitin parlaklığı verilirse ses cızırtılı, tersinde boğuk kalıyor.

**Bulunan ve düzeltilen dört şey:**

1. *Zincir yeni kaydı fazla parlattı.* Yeni kayıtlar önceki telefon kaydından belirgin biçimde daha parlak bir aygıtla alınmış. Telefon kaydına göre ayarlanmış zincir (tiz rafı, "s" bastırma eşiği) bu kayıtta vokalin 2–4 kHz payını hit değerlerinin belirgin biçimde üstüne, karışımın 2–6 kHz payını ve ağırlık merkezini bandın üstüne çıkardı. `vokal_isle.py --eq 'Hz:dB:Q;…'` eklendi (ana sese ek çan süzgeçleri); her perde için yukarıdaki tabloya göre ayarlandı. Sonra karışım ölçülerinin onu da bantta.
2. *Uzatılan satır sonu kesiliyordu.* Parça parça kurulan karışımda "telefonum" "telefon" diye bitiyordu (ham kayıtta ve tek kayıtlı karışımda tamdı): yama penceresi yazılı satır sonundan 0,35 sn sonra kapanıyordu, kullanıcı son heceyi bundan uzun tutuyor. `--kuyruk` eklendi (varsayılan 0,35 = eski davranış; seçici akışında 0,9; sonraki satırın nefesine girmez). Sonra konuşma tanıma satırı tam okuyor.
3. *Yazılı ezgiden uzak söylenen kıta notaları akortsuz kalıyordu.* Akort, yazılı notadan `--ust` cent'ten fazla sapan notaya dokunmuyor (kendi ezgisini söylüyorsa bozmasın diye). Kalın söylenen kayıtlarda kıta notalarının kayda değer bir bölümü böyle atlanıyordu. `--gam_cek S` eklendi: bu notalar yazılı notaya değil en yakın gam sesine çekilir (söylediği ezgi kalır, falso gider). Varsayılan 0 (kapalı); yeni karışımlarda 0,8.
4. *Seçici net söylenmiş tekrarı bulamıyordu.* (a) Uzun dosyada konuşma tanıma bir bölümü hiç yazmayınca o satırlar "başka söz" sayılıp düşüyordu: satırın penceresi artık tek başına yeniden dinletiliyor. (b) Söz puanı satırlar arasında karşılaştırılamıyordu: tanıma "arayacağım" yazdığı için doğru söylenmiş "arıycam" satırı en çok 0,86 alıyor, yanlış duyulan satır 0,76 ile yanında duruyordu. Söz artık iki yazımla da karşılaştırılıyor ve puan 0,75–0,95 arasına yayılıyor. (c) Aynı ezgideki satırların bütün tekrarları tek havuz oldu: bir yerin kendi kaydı havuzun en iyisine yakınsa yerinde kalır, değilse o yere başka nakarattaki daha net söyleniş gelir.

Üç değişiklik de varsayılanlarda eski çıktıyı örnek örnek veriyor (önceki karışımla fark −240 dB).

**Kayıt için üç not** (sayfada da var): (1) bu aygıt öncekinden net, bununla devam; (2) satır başına tekrar az (perdeye göre bir ile üç arası), seçicinin işe yaraması için dört beş tur gerekiyor; (3) kulaklıktan mikrofona altyapı sızıyor ve kayıt düzeyi düşük: kulaklığın sesini kıs, mikrofona yaklaş.

**Sınırlar.** Karışımdaki birkaç kelimeyi konuşma tanıma hâlâ yanlış duyuyor (ham kayıtta doğru okuduğu kelimeler); yumuşak söyleyiş mi karışım mı, kulak karar verir. Master itişi (3,5 dB) ve konuşulan kelimeler (`--konusma`) yeni karışımlarda kulakla onaylanmadı. Sol minörde şarkının ikinci yarısı yok; o perde seçilirse kayıt gerekir.

## 6m. 19 Aralık (5): Mac kaydı, hoparlör sızıntısı, son hal

Kullanıcı Mac'te REAPER projesiyle bütün şarkıyı üç tur söyledi (Sol minör), kulaklıksız: altyapı dizüstünün hoparlöründen çalıyor, mikrofon onu da alıyor. Kayıtlar ve onlardan çıkan dosyalar depo dışında; burada yöntem, araç değişiklikleri ve sentetik denemenin sayıları var.

**Sızıntıyı silmek (`araclar/sizinti.py`).** Mikrofona giren altyapı bilinen bir sinyal: yankı giderme (AEC) gibi çıkarılabilir.
1. Kaba gecikme 4 kHz'e indirilmiş çapraz ilinti ile bulunur.
2. İki hoparlörlü (stereo kaynak) aktarım işlevi her frekans için ağırlıklı en küçük kareyle kestirilir; ağırlık şarkının boşluklarından ve gürbüz yinelemeden (IRLS) gelir. 0,4 sn'lik FIR'e çevrilip çıkarılır.
3. İsteğe bağlı olarak Demucs (htdemucs) ile vokal ayrılır.
4. En sonda karar yönlendirmeli Wiener maskesi uygulanır.

Dizüstü hoparlörünün kendi işlemesi ve doğrusal olmayan bozulması yüzünden doğrusal çıkarma tek başına sınırlı kalıyor; boşluklardaki uyum (coherence) bunu gösteriyor. Ayrıştırıcıyla birlikte gerçek boşluklarda sızıntı duyulmaz düzeye iniyor, altyapıyla ilinti neredeyse sıfıra düşüyor.

Sentetik deneme: eski bir kayda bilinen sızıntı eklendi, SI-SDR ölçüldü (dB, yüksek iyi):

| Ham | Doğrusal | Doğrusal + maske | Yalnız Demucs | Doğrusal + Demucs |
|---|---|---|---|---|
| 0,4 | 13,5 | 11,3 | 12,8 | 21,4 |

WPE (yankı azaltma, `nara_wpe`) denendi, satır sonu kuyruğunda ölçülebilir fark yapmadı; kullanılmadı.

**Bulunan ve düzeltilen yedi şey:**

1. *Demucs her çalışmada dosyayı başka bir kazançla veriyordu.* Varsayılan `--clip-mode rescale` aynı girişte bile farklı düzey veriyordu. `--float32 --clip-mode none` ile sabitlendi. Ayrıca ffmpeg `-ac 1` aynı iki kanalı toplayıp +3 dB veriyor; stereo dosya numpy'da ortalanarak okunuyor.
2. *Bir tur bir oktav alçak söylenmiş.* Perde puanı oktavdan bağımsız olduğu için o turun satırları da yüksek puan aldı; satır satır karışınca ses oktav atlardı. `kayit_sec.py tara` artık her satırın oktavını yazıyor. `sec` çoğunluktan farklı oktavdaki dosyayı ana sese ve çift sese almıyor (`--oktav_serbest` ile alınır). O tur kullanılmadı.
3. *Açılış yaması gömülüyordu.* Açılış iki satırı turlarda söylenmemiş, nakarattaki aynı söz oraya yamalanıyor. Yama, yerine geçtiği satırın düzeyine eşitleniyordu; orası boş olduğu için yama da boşluğun düzeyine indi. `vokal_isle.py --yama_sessiz` (varsayılan 8 dB) eklendi: şarkının ortanca satırından bu kadar kısık olan satır "söylenmemiş" sayılıyor; yama bölümün öbür satırlarına, o da yoksa bütün şarkıya eşitleniyor.
4. *Seçici boş "Ah…" satırını seçiyordu.* Hece ve perde puanı satırın kendi düzeyine göre ölçüldüğünden boş satır da yüksek puan alabiliyor; kısa nidada söz denetimi de yok. Söylenmemiş iki "Ah…" iyi puanla seçilmişti. `kayit_sec.py` artık tekrarın ortanca satırından 20 dB'den kısık satırı "sessiz" sayıyor, aday yapmıyor. O yerlere başka nakarattaki söyleniş geliyor.
5. *Konuşma tanıma boş açılışa "Altyazı M.K." yazıyor.* Whisper sessizlikte uydurma altyazı satırı yazıyor. Söz denetiminde bu "başka söz" sayıldığı için zarar vermedi; ama açılışın söylenip söylenmediğine bakarken perde ve düzey de ölçülmeli.

6. *Nakaratta çift ses sözü bulandırıyordu.* Başka turdan gelen gerçek çift sesler ana sesten onlarca, yer yer yüz ms'den fazla kayıktı; üst üste binince ünsüzler eziliyordu (temiz kayıtta net okunan nakarat satırlarını konuşma tanıma karışımda okuyamıyordu, kıtalar sorunsuzdu). `studyo.hizala` eklendi (stüdyodaki VocAlign'ın işi: log-mel öznitelikleriyle alt dizi DTW, WSOLA ile zaman bükme; perde ve tını çift sesin, zamanlama ana sesin). `vokal_isle.py --cift_hizala 0.2` ile açılıyor (varsayılan 0 = eski davranış). Çift sesler de bir kademe kısıldı (`--cift_nakarat 0.4`).
7. *Ses müziğin üstünde ayrı duruyordu.* Vokalin altyapıya göre düzeyi 117 hitin ortancasından yaklaşık 2 dB yüksekti (`dinle/vokal_olc.py` ölçüsüyle). `--vokal_db` buna göre indirildi; şimdi hit ortancasında. Islık kesici de hafifletildi (`--islik 4`): sert ayarda "ş", "ç", "c" sesleri de eziliyordu, hafif ayarda nakarat sözleri belirgin biçimde daha net okunuyor.

Son karışımın on ölçüsünden dokuzu hit bandında, tepe/ortalama oranı bandın üst sınırında. Yayın dosyası teslim kontrolündeki bütün ölçütleri geçti.

**Sınırlar.** Altyapıyı dizüstü hoparlöründen çalıp kaydetmek tavanı belirliyor: ayrıştırıcı kalan sızıntıyı siliyor ama yer yer sesin rengine dokunuyor. Seçicinin "kulak" diye işaretlediği zayıf satırlar var (iki tur birbirine yakın ve ikisi de orta puanlı). Kulaklıkla bu birkaç satırın yeniden söylenmesi en büyük farkı yapar.

## 6n. 19 Aralık (6): kasıntısız ses, yeni altyapı

Kullanıcı son hali dinledi: ses "irite edici", söyleyiş "kasıntı", giriş "sert, müziksiz gibi" ve ince; cümleler yanlış yerden bölünüyor. İstediği: müzikle oturan, önde, yapay durmayan ama profesyonel akortlu bir ses ve daha kaliteli çalgı, beat ve pad. Kendi sesinin yapay zekâ hâliyle küçük rötuşlara da izin verdi; dağıtımcı sorarsa yapay zekâ kullanımı doğru beyan edilecek (önce kendi kayıtlarından gelen çözümler deneniyor).

**Sesin neden kasıntı duyulduğu.** Ham kayıtlar aslında oldukça akıcı (cümle içinde kopma az). Kasıntının bir kısmı işlemeden geliyordu: nakaratta sert akort, hece eşitleme ve fazla parlak tiz. 4–10 kHz payı hit vokallerinin yaklaşık iki katıydı.

**Yapılanlar:**
1. *Akort yumuşadı.* Nakarat sertliği yarıya indi. Hece eşitleme de yarıdan aza indi. Dikkat: yamalar (başka turdan gelen satırlar) seçicinin hazırladığı dosyalarda akortlanmış geliyor. Ana çalıştırmada sertliği değiştirmek onlara dokunmuyor, yama dosyaları yeni ayarla yeniden üretilmeli.
2. *Tiz hit vokallerinin dağılımına indi.* Hava katmanı kapandı. 5 ve 8 kHz kısıldı. 2–10 kHz payları hit ortancasına oturdu. 1–2 kHz'deki eksik dizüstü mikrofonundan geliyor, işlemeyle tam kapanmıyor.
3. *Ses biraz öne alındı.* Vokal ile geri kalanın farkı hit ortancasında. Bandın "önde" tarafına yakın.
4. *Yamada tını eşleme (`vokal_isle.py --yama_renk`).* Stüdyodaki EQ Match gibi çalışıyor. Yamanın uzun süreli tayfı, ana kaydın duyulan satırlarınınkine üçte bir oktavlık yumuşatmayla eşitleniyor. Sınır ±dB, 90 Hz altına ve 12 kHz üstüne dokunulmuyor. Başka turdan gelen satır artık ayrı mikrofondan gelmiş gibi durmuyor.
5. *Satır başına gövde, tiz ve düzey (`--satir "#0:govde=3,tiz=-3,son_db=-3"`).* Zincirin sonunda, o satırın penceresinde 200 Hz gövde ve 4,5 kHz üstü ayarlanıyor. İnce ve sert duyulan açılış için.
6. *Eski seçici çıktısında oktav uyarısı.* La turları Mac turlarına göre bir oktav alçak söylenmiş. Satır satır karışınca ses oktav atlıyor. Oktav bilgisi olmayan eski `tara` çıktısı karışınca `kayit_sec.py sec` artık uyarıyor. Bu yüzden iki ayrı tam sürüm hazırlandı, satırlar karıştırılmadı: biri yalnız La turlarından (Sol'e indirilmiş, kalın), biri yalnız Mac turlarından (orta).

**Altyapı (`hype.py`, ortam değişkenleriyle; ayrıntı ve lisanslar `../LISANSLAR.md`).**
1. *Davul kaydedilmiş tek vuruşlardan.* Hazır döngü yok, kalıplar aynı. Her vuruş, hitlerin davul kanalında ölçülen sönüme kısıldı. Kick'in alt bölgesindeki 10 dB ve 20 dB düşüş süreleri hit hedefiyle aynı.
2. *808'in tınısı kaydedilmiş bir 808'den.* Tek devirlik dalga tablosu kullanılıyor; perde, kayma ve zarf bizim notalarımızdan. Telefon hoparlöründe duyulan ikinci harmonik artık güçlü.
3. *Pad testere sentezi yerine kaydedilmiş bir pad.* Bölümlerin süzgeci korunuyor.
4. *Açılış, kıtalar ve köprüde Rhodes.* Açılış ve kıtalarda tutulan yumuşak akorlar, köprüde piyanonun yerinde. Açılışın "telefon hoparlörü" süzgeci de açıldı.

Aynı vokalle eski ve yeni altyapı karşılaştırıldı (nakarat penceresi, hit önizlemeleri biçiminde). Eski altyapıda on ölçünün altısı bantta: alt bölge ince, 90–300 Hz kalın, tepe/ortalama yüksek. Yeni altyapıda sekizi bantta, bu üçü de bandın içinde. Dışarıda kalanlar: stereo genişlik hitlerden biraz dar, mono uyumu hitlerden iyi.

Kullanıcı iki sürümü dinleyip kalın olanı (La turları) seçti. Onun yayın dosyası teslim kontrolündeki bütün ölçütleri geçti.

## 6o. 19 Aralık (7): kalın sürümde kötü satırların düzeltilmesi

Kullanıcı: girişten sona kadar kötü yerler var; eski kayıtlardan ya da kendi sesinin yapay zekâ hâlinden düzeltilsin.

**Nasıl bulundu.** Her satır üç yerde konuşma tanıyıcıdan geçirildi: ham kayıtta, akortlu kuru lead'de ve tam karışımda. Kuru lead'lerde ayrıca dolu süre, beklenmeyen boşluk, yazılı ezgiye uzaklık ve düzey ölçüldü. Bulunanlar:
1. Önceki master'daki güçlü 3 ve 5 kHz kısması, kuru lead'de anlaşılan satırları karışımda bozuyordu.
2. Birkaç satırda seçilen tur zayıftı: giriş ikinci satırı, "Bi' basamıyorum şu tuşa", "Büyük konuştum".
3. "Bi' 'naber' yaz, yeter bana" La turlarının hiçbirinde karışımda anlaşılmıyordu.
4. İki "Ah…" neredeyse yalnız nefesti. Karışımda satır eşitleme onları kaldırınca oda gürültüsü de kalkıyordu.
5. Bir nakarat "Bi' utanmasam"ı yazılı ezgiden belirgin uzaktı. Çift sesleriyle çatışıyordu.

**Ne yapıldı.**
1. Diğer turlardan satır adayları çıkarıldı: Do ve La turları, aynı oktav. Her satır için daha iyi okunan ve ezgide kalan tur seçildi.
2. Nakaratta en temiz "Bi' utanmasam" öbür nakarata da kondu. Pop yapımında olağan bir yöntem. Aynı kopyadan iki ses üst üste gelmesin diye çift sesler yeniden dağıtıldı.
3. Temiz "Ah…" aynı oturumdan diğer iki yere kondu. Çift sesleri de aynı kuralla değişti.
4. "Bi' 'naber' yaz" Mac turundan alındı. O satır aynı oktavda söylenmiş, tını eşleme ile oturdu.
5. Yapay zekâ ile ses dönüştürme de denendi: kendi sesinden, yerel çalışan bir model, dışarı ses gönderilmedi. Çıkan satırın tınısı komşu satırlara gerçek Mac kaydından daha uzak kaldı. Son karışımda yapay zekâ ile üretilmiş ses yok.
6. Vokal EQ'su iki uç arasında ortaya alındı: anlaşılırlık ile hitlerin tiz dağılımı arasında. 2–6 kHz payı ve ağırlık merkezi bandın hemen üstünde kalıyor. Önceki master'dan açık, ilk kalın denemeden koyu.

Cümle bölünmesi kelime zamanlarıyla da bakıldı. Seçilen turlarda duraklar yazılı ezginin duraklarıyla aynı yerde. "Silemedim"den sonraki es doğru yerde.

Kısa, uzun ünlülü kancalarda ("Bi' utanmasam") konuşma tanıyıcı her sürümde zorlanıyor, Orta sürüm dahil. Orada seçim perdeye, dolu süreye ve temizliğe göre yapıldı.

Yeni master teslim kontrolündeki bütün ölçütleri geçti. Vokalin önde duruşu hit bandında.

## 6p. 20 Aralık: cızırtı ve "şiir gibi" giriş

Kullanıcının iki şikâyeti vardı. Kayıtta çok cızırtı var. Baştaki satırları şiir okur gibi söylemiş, onların düzeltilmesi gerek.

**Cızırtı nereden geliyordu.** Kayıttan master'a kadar her aşama ayrı ayrı ölçüldü.
1. En büyük kaynak master'daki yumuşak kırpmaydı. Karışım önce kırpılıyor, sonra -12 LUFS'a geri kısılıyordu, yani gereğinden 3 dB fazla kırpılıyordu. Sesli yerlerde 2–12 kHz bozulması sinyalin yalnızca 12–14 dB altındaydı (en kötü %5'lik pencerelerde). Bu duyulur bir hışırtıdır.
2. Perde izinin kaçtığı kareler. Alçak satır sonlarında ve hırıltılı seste harvest perdeyi bir anda aşağı kaçırıyor. Ton indirme ve akort sesi bu yanlış perdeyle yeniden sentezleyince kısa hırıltılar çıkıyordu.
3. Ağız tıkları ham kayıtta vardı. Zincirdeki sıkıştırma onları öne çıkarıyordu.
4. Paralel doygunluk ve telefon hattı satırındaki bozulma örneklemesiz yapılıyordu. Doygunluğun tek kutuplu süzgeci 5–12 kHz'e bozulma hışırtısı bırakıyordu.

**Ne yapıldı.**
1. `studyo.sinirla`, yani `vokal_isle.py --sinirlayici --master_db 2.5`: ileri bakışlı tepe sınırlayıcı. Tepeler 4 kat örneklemede bulunuyor; ileri bakış 5 ms, bırakış 80 ms. Aynı yükseklikte (-12 LUFS) 2–12 kHz bozulması:
   - ortancada yaklaşık -24 dB'den -42 dB'ye indi;
   - en kötü %5'lik pencerelerde -13/-14 dB'den -22/-28 dB'ye indi.

   Kazanç inişi zamanın %95'inde 1,5 dB'den az, yani pompalama duyulmuyor.
2. `studyo.perde_onar` (`--perde_onar`): perde izi sentezden önce onarılıyor. Kayan ortancadan uzaklaşan kareler ortancaya çekiliyor. Satır sonunda hırıltıya düşen kareler son sağlam perdede tutuluyor. Ton indirmede de aynı onarım yapıldı.
3. `tik_temizle.py`: ham kayıttaki ağız tıklarını temizler.
   - Tıkı, LPC artığında tek başına duran kısa bir tepe olarak bulur.
   - Gırtlak darbeleri tık sayılmasın diye komşu artıklara bakar.
   - Bulunan tıkı AR ara değerle onarır.
   - 2–3 ms süren, salınımlı ağız seslerini yakalamaz.
4. Diğer değişiklikler:
   - Doygunluk ve telefon hattı 4 kat örneklemede çalışıyor; doygunluğa 5 kHz'te dik kesim eklendi.
   - Vokal kırpması da 4 kat örneklemede çalışıyor; kırpma 2,5 dB'den 1 dB'ye indi.
   - Duraklarda aşağı genişletici var (`--kapi 8`).

**Şiir gibi giriş.** İki ölçüye bakıldı:
- satırda tutulan nota payı (150 ms'den uzun ve 0,4 yarım sesten az oynayan parçalar);
- perdenin ortalama kayma hızı.

Giriş, birinci kıta ve nakarat öncesi (ilk 8 satır) konuşma gibi çıktı: tutulan pay nakaratın çok altındaydı ve perde sürekli kayıyordu.

`--satir "#N:gam=0.85"` bu satırları yazılı notalara değil, kendi ezgisinin gamdaki basamaklarına çeker (Auto-Tune'un gam kipi gibi). Hece hizası gerekmez. Bundan sonra sekiz satırın tutulan payı ve kayma hızı nakarat aralığına girdi.

Kıtanın iki satırı ("Engeli kaldırdım", "Çocuklara 'geçti' dedim") öbür turdan alındı. O turda bu satırlar daha az nefesli söylenmiş ve gam kipiyle tutuluyor. Önceki turda nefesli söyleyiş sentezde hışırtıya dönüyordu ve gam kipi bile notayı tutturamıyordu.

Bütün satırlar tam karışımda konuşma tanıyıcıdan geçirildi. Sonuç önceki master'la aynı düzeyde. Kısa kancalarda ve "Ah…"larda tanıyıcı yine zorlanıyor (§6o).

Yeni master teslim kontrolündeki bütün ölçütleri geçti. `karisim_olc` sonucu önceki master'la aynı. Bir fark var: kırpma kalkınca tepe/ortalama bandın hemen üstüne çıktı, tiz pay biraz arttı.

**0:56'daki cızırtı.** Kullanıcı nakarattan sonraki "Ah…"da aşırı cızırtı duydu. Kaynağı şu: üç "Ah…" yaması aynı kapanış "Ah"ından kopyalanıyor ve o kayıtta asıl ses yazılı zamandan yaklaşık 2 saniye geç başlıyor. Yamanın baş kısmı yalnızca oda gürültüsü, ince bir ıslık sesi ve ağız tıklarından oluşuyordu. Satır ve hece eşitleme bu gürültüyü şarkı sesi düzeyine çıkarıyordu.

Yapılanlar:
- Sesten önceki ve sonraki kısım susturuldu (60–80 ms geçişle).
- Islık sesi dar çentikle alındı.
- Nakarat sonrası "Ah…"lar çift seslerle aynı ana çekildi; önceden çift sesler yazılı zamanda, ana ses 2 saniye geç giriyordu.

Sonuçta o bölgede 4 kHz üstü düzey 5–15 dB indi. Master'ın tepesi -1,5 dBTP'ye çekildi, çünkü 96k MP3'e kodlanınca 0'ı aşıyordu. Yükseklik -12,5 LUFS.

İleride yapılacak iş (araçta yok): yama penceresinde sesin başladığı ve bittiği yer kendiliğinden bulunmalı, ses dışı kısım eşitlemeye girmemeli.

## 6q. 20 Aralık (2): Windows kaydı, kaydı alan söz sayfası, v12 sözü

**Kayıt.** Windows'ta REAPER yoktu; iki programı (kaydedici ve altyapı) elle aynı anda başlatmak hizayı bozuyordu. Söz sayfası (`araclar/reaper_karaoke.py --gom`) artık kaydı kendisi alıyor. Altyapı ile mikrofon aynı ses saatinden gidiyor. Kayıt altyapının ilk örneğiyle başlıyor; tarayıcının bildirdiği çıkış ve giriş gecikmesi düşülüyor. Ses işlenmiyor: yankı ve gürültü bastırma, otomatik seviye kapalı. Hiza denemesinde sayfa altyapıyı kendisine kaydetti; tam şarkıda sapma sıfır örnek çıktı. Bölüm bölüm kayıt da var: bölümden 2 ölçü önce başlıyor, bitince durup kaydediyor. Dosyanın yorumuna altyapıdaki başlangıç anı yazılıyor, birleştirirken parça o sayıyla yerine oturuyor.

**İlk kayıtlar.** Bir tam ve bir yarım tur geldi. Kulaklıkla alınmış: sayım bölgesinde altyapı kayda sızmamış. Satır satır seçimle (`kayit_sec.py`) ilk birleştirme yapıldı. Nakaratlar, açılış ve ilk nakarat öncesi iyi. Köprü, kıta 2'nin son satırı, kapanış ve "Ah…"lar zayıf; bunlar bölüm bölüm yeniden istendi. Tam karışımda konuşma tanıma bütün satırları sırasıyla okudu. Karışım hit önizlemelerine göre (30–60 sn penceresi): 2–6 kHz payı bantta (önceki kalın sürümde üstündeydi); 300–2000 Hz payı ve ağırlık merkezi üstünde, 90–300 Hz payı ve yan/orta altında. Ses yeni mikrofondan daha ince geliyor; zincirin eşitleyicisi önceki kayıtlara göre ayarlıydı, bölüm kayıtları gelince yeniden ayarlanacak.

**Söz (v12).** İkinci nakarat öncesinin ikinci satırı kullanıcının seçimiyle "yine kimleydin geçen sene" oldu (`sozler.md`, `tanim.json` P4, `vurgu.json`). Aynı ezgi, aynı hece sayısı. Özgünlük notu: `ozgunluk.md`.

## 6r. 20 Aralık (3): giriş ve ara, beş kayıttan seçim, eko ve nefes

**Düzen 2.** Kullanıcı "önce bi çıtır müzik sonra utanmasam girsin; sonra çıtır bi boşluk, şarkı 'engeli kaldırdım'la başlasın" dedi. `tanim.json`'a iki bölüm girdi:
- başa 2 ölçü giriş: Mi♭ · Re7; gitar, pad, Rhodes, telefon titreşimi;
- açılışla kıta 1 arasına 2 ölçü ara: aynı akorlar, üstte imza riff'inin son iki ölçüsü (Re7'den kıtanın Sol minörüne çözülür).

Açılışın süzgeci (telefon hoparlörü gibi) artık ara boyunca açılıyor (`hype.py`). Şarkı 68 ölçü, 2:54. Söz ve ezgi aynı, tempo 94; yeni zamanlar `sozler.md`'de.

**Eski kayıtları yeni düzene taşıma.** Her kayıt, açılışla kıta 1 arasındaki sessiz yerden bölünüp araya 2 ölçü sessizlik eklendi. Kesim ilk satırın bitişinden hemen sonra; ikinci satırın nefesi onunla kalıyor. Böylece kaydın her satırı aynı kaymayla yeni düzene oturuyor. Tarama (`kayit_sec.py tara`) yeni zamanlamayla yeniden çalıştırıldı.

**Seçim.** Beş tam tur tarandı: iki Windows, iki eski Sol, bir Mac. Mac turu öbürlerinden bir oktav yüksek söylendiği için seçicinin oktav denetimiyle dışarıda kaldı. Seçiciye iki düzeltme:
- `sec --gecis 6`: satır satır en iyisi, bir kıtada dört satırı üç ayrı kayıttan alıyordu. Mikrofon, oda ve tını satır satır değişir; kullanıcı "ayrık bi ürün istemiyorum" demişti. Artık komşu satırın kaydından en çok 6 puan düşük bir tekrar varsa o alınıyor.
- Kısık satır cezası: perde ve hece puanı düzeyden bağımsız. Bu yüzden gürültü düzeyine yakın söylenmiş bir "Ah…" en yüksek puanla seçilmiş, yamada gürültüsüyle birlikte ~19 dB yükseltilmişti. Tekrarın ortancasından 8 dB'den fazla kısık satır, fark başına 2 puan kaybediyor.

**Eko.** Kaynağı aşama aşama ölçüldü (sert kesilişten 80–250 ms sonraki seviye). Eklenen bütün yankılar kapatıldığında (plaka, satır sonu atışları, çift sesler) vokal kanalının kuyruğu değişmedi. Eko kayıtların kendisinde:
- oda;
- eski kayıtlarda hoparlör sızıntısının kalıntısı;
- Windows kaydında kulaklıktan gelen çok kısık sızıntı. Demucs ile ayrılınca altyapıyla bağıntılı çıktı.

WPE ile yankı giderme ölçüde 1 dB'den az kazandırdı. Demucs ile ayırma kuyruğu değiştirmedi. İkisi de kullanılmadı. Yapılanlar:
1. Bütün satırlar yamadan geldiği için ana kaydın satır araları susturuldu (`vokal_isle.py --yama_disi_sus`). Spektrogramda satır aralarında müzik kalıntısı ve düzenli tıkırtı görünüyordu; susturulunca o bölgeler boşaldı.
2. Cümle sonu oda kesici 10 dB'den 14 dB'e çıktı.
3. Eklenen yankı da kısıldı: plaka 15 LU'dan 18'e, atışlar 18 LU'dan 26'ya, kıtadaki yapay çift ses 0,4'ten 0,15'e.

Nakarattaki gerçek çift seslerin ana sese hizası ölçüldü: 20 ms'nin içinde, eko yapmıyor.

**Nefes.** `studyo.nefes_bul` ve `nefes_kis`, `vokal_isle.py --nefes_kis 9` ile çalışıyor. Nefes, 30 ms çerçevede şöyle tanınıyor: perdesiz (öz ilinti tepesi düşük), ağırlık merkezi 0,5–4,2 kHz ("s" ve "ş" daha tizde), en az 0,16 sn süren yer. Bulunan yer 9 dB kısılıyor, perdeli hecenin önündeki 30 ms kalıyor. İlk denemede perde maskesine dayanılmıştı; maske nefesin çoğunu sesli saydığı için kısma 0,1 dB'de kaldı. Spektral tanıyıcı bulduğu nefeslerin çoğunu satır başından 0,2–0,6 sn önce buldu. Bir yamada nefeslerde 7 dB, sesin geri kalanında 0,0 dB değişim ölçüldü.

**Zamanlama.** Ana satırlar da artık satır satır yazılı zamana kaydırılıyor (`--zaman`; önceden yalnız çift seslerde). Satırın içindeki ritim kullanıcının.

**Kayıt kiti 2.** Kullanıcıya ayrı gönderilen Windows kitinde altyapı ve söz sayfası yeni düzende. Sayfa, kaydın WAV yorumuna `surum=duzen2` yazıyor (`reaper_karaoke.py --surum`). `kayit_reaper/` projeleri eski düzende kaldı; README'de not var.

**Sonuç.** Yeni karışım teslim kontrolünün 14 maddesinden geçti. Satır sonlarındaki kuyruk, ilk Windows birleştirmesine göre kuru tarafa geçti; satır araları boş. Vokal kanalı satır satır konuşma tanımaya verildi:
- "Ben silemedim / canım yanıyor / hâlâ" üç parça duyuluyor, duraklama "silemedim"den sonra.
- Nakarat öncesi 2'nin ikinci satırı iki Windows turunda da "geçen gece" söylenmiş; söz "sene". Yeniden kayıt gerekiyor.
- Köprünün iki satırı belirsiz ("haklıydın" ve "naber" tam duyulmuyor). Yeniden kayıt listesinde.

## 6s. 21 Aralık: yalnız Windows kayıtları, Poizi ölçüsü

Kullanıcı şunları söyledi:
- "Engeli"ye girmeden önceki nefes duyuluyor.
- 1:06'da cızırtı var, satır anlaşılmıyor.
- Eski kayıttan alınan yerler irite ediyor; orada ezgiyle söylememiş.
- Poizi'deki gibi pürüzsüz ve müzikle uyumlu bir ses istiyor.

**Kaynak.** 1:06'daki "Ah…" eski Sol kaydından geliyordu. Kısık söylendiği için yamada yükseltilmiş, gürültüsü ve düzenli tıkırtısı da onunla yükselmişti. "Engeli"den önceki nefes de eski kayıttandı.

**Seçim.** Artık yalnız Windows kayıtları kullanılıyor: bir tam tur, bir açılış, bir yarım tur. Eski Sol ve Mac kayıtları dışarıda. Köprü ve kıta 2 de böylece yeni kayıttan geliyor; konuşma tanıma köprünün iki satırını artık anlaşılır duyuyor. Nakarat 2'nin ikinci satırı tam turda "geliysem" söylenmişti; yerine aynı turun son nakaratındaki "gelicem" kondu.

**Nefes.**
- Önceki sıkı tanıyıcı Windows kaydında nefeslerin çoğunu kaçırıyordu.
- Gevşek tanıyıcı ise satır içinde nefesli söylenmiş heceyi nefes sanıyordu.
- Yeni seçenek `vokal_isle.py --nefes_arasi 18`: gevşek tanıyıcı yalnız satır aralarında ve satır başının hemen önünde çalışıyor, bulduğunu 18 dB kısıyor. Satır içinde eski sıkı tanıyıcı ve 9 dB kalıyor.
- Denemede satır aralarında 51 nefes öbeği bulundu; satır içindeki seste değişim 0,00 dB.

**Cümle içi es.** "Ben silemedim, canım yanıyor hâlâ": yazılı ezgide "silemedim"den sonra 0,66 sn es var, kayıtta kısa kalmış. Bu yüzden duraklama yanlış yerde duyuluyordu. Kayıtta satırın ikinci parçası ("canım…") yazılı yerine kaydırıldı. Kaydırma ham kayıtta yapıldı, çünkü yapay çift ses de aynı kayıttan üretiliyor. Konuşma tanıma artık satırı "silemedim"den bölüyor.

**Çift ses.** Son nakaratın bir satırında gerçek çift ses başka bir söyleyişten geliyordu: ana ses "gelicem", çift ses "geliysem" diyordu ve kelime bulanıyordu. O çift ses o satırdan çıkarıldı.

**Poizi ölçüsü.** Beş Poizi ve iki BLOK3 önizlemesi Demucs ile ayrıldı. Bizim karışımın 30 saniyelik nakarat ve kıta parçası da aynı yoldan geçirildi, ölçüler aynı araçla alındı (`tiktok/scripts/vmetrics.py`, yankı ölçüsü ve tını payları). Poizi ortancaları:

| Ölçü | Poizi ortancası (aralık) |
|---|---|
| Notaya ±15 cent oturan kare | %58 (46–62) |
| Nota içi oynama (cent) | 15 (11,5–18) |
| Vokal kanalında 250–800 Hz payı | 0,47 (0,33–0,55) |
| Vokal kanalında 800–2000 Hz payı | 0,27 (0,11–0,44) |
| Vokal kanalında 5–9 kHz payı | 0,046 (0,025–0,065) |

Pürüz (jitter, shimmer), ses/gürültü oranı ve kuyruk bizde zaten bu aralıktaydı. Ayrılan üç şey vardı:
1. **Nakarat gevşekti** (bandın altında). `--sertlik_nakarat` 0,5'ten 0,8'e çıktı; nakarat bandın ortasına geldi.
2. **Sertlik 0,8'e çıkınca kıta fazla düzleşti** (nota içi oynama bandın yarısının altında: robotik). Nedeni `vokal_isle.py`'deki akort hızının (düzeltme eğrisinin yumuşatma penceresi) bütün şarkı için tek olmasıydı. Artık bölüme göre: nakaratta kısa pencere, kıtada uzun. Kıta yine de bandın biraz üstünde ve altında kalıyor (notaya oturma çok, nota içi oynama az). Bunun nedeni kıtadaki gam kipi (`--satir '#0:gam=0.85;…'`, eski "şiir gibi" kayıtlar için konmuştu). Kulakta yapay gelirse ilk gevşetilecek yer burası.
3. **Vokal koyu ve kutuluydu.** 250–800 Hz payı bandın üstündeydi, 800–2000 Hz payı ortancanın altındaydı. EQ'da 700 Hz +2 yerine 650 Hz −1,5, 1,4 kHz −1 yerine 1,2 kHz +2,5, 8 kHz −4 yerine −2. Üç pay da bandın içine girdi. 3 ve 5 kHz'teki kısma ("irite edici" tiz) aynı kaldı; 2–5 kHz payı zaten Poizi'yle aynıydı.

"Ah…" satırlarında 4,5 kHz üstü 3 dB kısıldı (`--satir '#12:tiz=-3;…'`): nefesli söylenen "Ah", sıkıştırmadan sonra pürüzlü duyuluyordu.

Tempo aynı (94). Nakarat öncesi 2'nin ikinci satırı Windows turlarında da "geçen gece" söylenmiş; söz "sene".

## 6t. 21 Aralık (2): doğal akort, kaydın kendi duruşları, nefes zarfı

Kullanıcı şunları söyledi:
- Ses yeterince "pure" değil.
- Neredeyse her sözden önce nefes duyuluyor.
- Bazı yerlerde ses "tık" diye kesiliyor; yayarak yedirmek lazım.
- Autotune çok belli ve şarkının başından itibaren duyguyu öldürmüş.
- Son mikrofonlu kayıtlarda duruşlar, uzatmalar ve söyleyiş güzeldi.
- Açılışın son satırında "gibi"den sonra ses birden kesiliyor; "gibiii" diye uzasın.

**Akort.** Eski akort kıtada gam kipinde ve hızlı pencerede çalışıyordu. Notayı basamaklı ve düz yapıyordu. WORLD yeniden sentezi de vızıltı ve tiz geçişler ekliyordu.
- `vokal_isle.py --akort dogal`: her söylenen notanın merkezini bir kez taşıyor. Nota içindeki oynama ve geçişler kalıyor.
- `--kaydirici psola`: perde kaydırma Praat ile yapılıyor; kaydın kendi periyotları ve titreşimi korunuyor.
- Kullanıcı üç önizlemeden (eski akort; doğal akort; doğal akort ve daha yumuşak sıkıştırma) ikincisini seçti. Sıkıştırma zinciri bu yüzden değişmedi.

**Zaman.** `--dogal_zaman`: satırlar yazılı yerlerine kaydırılmıyor, söylendikleri yerde kalıyor. Çift ses, atış, eşitleme ve nefes zarfı pencereleri her satırın kendi kaymasıyla oraya taşınıyor. Satırın sonu ölçülen ses sonuna uzuyor; uzun tutulan satır sonları kesilmiyor. Üç "Bi' utanmasam" satırı ezgiden geç ve uzatılarak söylenmiş. Kayma araması bunu sınıra yakın değerle buluyor; ezgiyle karşılaştırınca doğru çıktı.

**Nefes ve "tık".** Zincir (sürücü, iki kompresör, sıkıştırıcı) nefesleri belirgin biçimde yükseltiyordu. Satır arası kısma yazılı zamanlarla ve 20 ms'lik rampayla çalışıyordu: kuyrukları kesiyor, nefesin kuyruğunu basamakla geri getiriyordu.
- `--nefes_zarf 24 --nefes_zarf_uzun 40`: ölçülen satır zamanlarıyla, zincirden sonra, satır arası zarf. Kenarlar yükseltilmiş kosinüs.
- `--yama_gecis 0.12`: her satır tek kayıttan geliyor; kayıt değişimi boşluğun ortasında 120 ms eş-güç geçişle.
- `--kenar_yumusak`, `--pencere_olc`: kısıcı kenarları ve pencereler uzun ve yumuşak.
- Sonuç: satır başlarından önceki boşluklar belirgin biçimde temizlendi. Kalan "yüksek" görünen üç yer satırın kendi ilk ünsüzü ("**K**apına", "**S**en de", "**H**iç"). Vokal kanalında sayılan tiz tıklar beşte birin altına indi. Sert seviye düşüşlerinin hepsi ünlüden ünsüze geçiş.

**Kalın seste ölçüm hatası.** Sesli çerçeve ölçüsü (30 ms pencerede öz ilinti tepesi) kalın seste uzun ünlülerde eşiğin altında kalıyordu. Üç yerde bozuyordu:
1. `nefes_kis` uzun tutulan "i"nin ortasında çukur açıyordu.
2. Ölçülen satır sonu uzatılan "gibiii"nin ortasına düşüyordu; uzatma kuyruk diye kısılıyordu.
3. Son "Bi' utanmasam"da kısık söylenen "Bi'" satır öncesi boşluk sayılıp kısılıyordu (konuşma tanıma satırı tanıyamıyordu).

`--nefes_koru` üçünü de kapatıyor: perdeli yerler kısılmıyor; satır sonu kesintisiz süren ünlüye kadar uzuyor; satır başı geriye doğru, kısa ötümsüz ünsüz köprüsüyle, satıra yakın seviyedeki gevşek sesliye kadar uzuyor. Nefes tizde kaldığı için girmiyor ("Engeli"den önceki nefes dışarıda kaldı).

**Uzatma.** Açılışın son hecesi ("bi") kaydın kendi sesiyle Praat PSOLA'da uzatıldı. Perde aynı notada kalıyor, hafif titreşim var, sonu yumuşakça sönüyor. Ara riffinin ilk ölçüsüne kadar sürüyor. Kullanıcı iki boydan kısasını seçti (`muzik4/kod/uzat.py`, depo dışında).

**Seçim.** Ana kayıt Windows tam turu. Açılış ayrı turdan, kıta 2'nin iki satırı yarım turdan geliyor. Bunlardan ikincisi tam turda konuşma tanımada anlaşılmıyordu, yarım turda anlaşılıyor. Nakarat 2'nin ikinci satırı aynı turun son nakaratından. Gerçek çift sesler on dört kaynaktan, her satır kendi söylendiği yerden kesilerek.

**Sonuç.** Teslim kontrolünün 14 maddesi geçti. Konuşma tanıma 34 satırın 31'ini söze uygun okuyor. Kalan üçü:
- Nakarat öncesi 2'nin ikinci satırı "gece" (söz "sene"): yeniden kayıt gerekiyor.
- "Bi' naber" bitişik okunuyor.
- Son "Bi' utanmasam" kısık okunuyor; ham kayıtta da öyle.

## 6u. 21 Aralık (3): uzatma kaydın kendi ünlüleriyle, kelime zamanları, satır başı

**Uzatma.** Kullanıcı "gibiii"deki uzatmanın titreyip cızırdadığını duydu. Sebep: çok kısa ve nefesli bir ünlü birkaç katına çekilmişti; uzatılan ses vızıltılı çıkıyordu, üstüne yapay titreşim eklenmişti. Yeni uzatma aynı kaydın üç ayrı yerdeki gerçek "i" ünlülerinden kuruluyor. Ünlüler eş-güçle ard arda ekleniyor, yalnız hafifçe uzatılıyor ve tutulan notaya kaydın kendi perdesinden yumuşakça geçiyor. Doğallık ölçüleri (perdeli/gürültü oranı, tiz payı, kare kare perde oynaklığı) kaydın kendi tuttuğu ünlülere yakın. Kullanıcı yenisini daha iyi buldu, sonunda "kalınlaşma" duydu. Kaynağı: satır sonu yankı atışı tutulan kalın notayı tekrar ediyordu, oda kuyruğu da ses bittikten sonra sürüyordu. Bu satırda atış kapatıldı (`--satir '#1:atis=0'`, yeni anahtar). Uzatmanın sonundaki perde düşüşü kaldırıldı, sönüm uzatıldı. Ölçü: ses bittikten sonraki kalın uğultu artık düzgünce sönüyor (`muzik4/kod/uzat2.py`, depo dışında).

**Kelime zamanı.** İki yerde kelime, ham kayıtta tutulan ünlünün ortasından perde dalgasına hizalı kısa bir parça çıkarılarak öne alındı. Aynı süre sonraki duraklamaya oranın kendi oda sesiyle eklendi; satırın geri kalanı yerinde kaldı (`muzik4/kod/duzen_kes.py`, depo dışında).
- "Engeli": kullanıcı "Engelii" diye uzamış duyuyordu. Konuşma tanıma önce "Engeliyi" okuyordu, şimdi "Engel'i" okuyor.
- "özledim": kullanıcı daha önce gelmesini istedi. Önündeki "ce" kısaltıldı, kelime yaklaşık on altılık nota öne geldi.

**Satır başı.** "Sen de bakıyor musun"da "Se" zayıf geliyordu. Bu satırın kaydında perde kayması ters yönde bulunmuştu, satırın penceresi geç başlıyordu. Satır başı ölçüsü geriye yürürken pencerenin başına takıldı, "S" ve ünlünün girişi satır öncesi boşluk sayılıp kısıldı. Satırın kayması elle verildi. Ölçü: "S" aynı satırdaki "musun"un "s"si ile aynı düzeye geldi. Arama sınırını bütün satırlarda genişletmek denendi ve bırakıldı: bir satırda baş, önceki satırın sonuna kayıyordu.

**Yan etki.** Ham kayıttaki iki küçük değişiklik bazı satırların perde kayması aramasını değiştirdi. Değişen satırlar tek tek yazılı ezgiyle karşılaştırıldı. Birinde ("Kapına gelicem" son nakarat) akort artık yazılı notaya daha yakın, öbürlerinde fark duyulmayacak kadar küçük.

**Sonuç.** Teslim kontrolünün 14 maddesi geçti. Ani düşüş/yükselme listesi bir öncekiyle aynı; yeni çıkanlar ünlüden ünsüze doğal geçişler. Tiz geçişler (dakikada) bir öncekinden az.

## 6v. 21 Aralık (4): nefesler, yutkunma, uzatma yeniden, "silemedim" boşluğu, 2. nakarat öncesi es

Kullanıcı dakika dakika liste verdi: satır öncesi nefesler (yedi yer), bir yutkunma, "u-utanmasam" diye çift giren iki satır başı, uzatmada hâlâ titreme, "Ben silemedim / canım yanıyor" arasında yanlış es.

**Neden duyuluyordu.** Katman katman döküm (`KATMAN=1`: kuru vokal, çift ses, yankı, atış ayrı dosyalara) nefesin kuru vokalde olduğunu gösterdi; yankı ve çift ses kaynağı değil. Sıkıştırma ham kayıtta nefesle ses arasındaki büyük farkı birkaç desibele indiriyordu. Nefesler ayrıca satırın korunan bölgesinin içinde kalıyordu: satır sonu sönüm döngüsü, sesin hemen ardından gelen nefesi sönüm sayıyordu; kısa boşluklarda da nefes zarfı devreye giremiyordu. "u-u" girişleri, "U"nun hemen önündeki sesli nefesti.

**Ne yapıldı.**
- Satır sonu sönüm döngüsü artık iki ardışık nefes karesinde duruyor (perdesiz, tizi yüksek) (`studyo.zaman_bul`).
- Yeni `--sus 'a-b[:rampa[:dB]];...'` anahtarı (`studyo.sus_kazanc`): elle verilen aralıklar zincirden sonra, kenarları yumuşak olarak kısılıyor. Kayıttaki gerçek çift seslere de aynı kazanç uygulanıyor. Aralıklar ham kayıtta tek tek ölçüldü; her birinin sonu, sonraki satırın ilk ünsüzünden önce bitiyor.
- "Ben silemedim, canım yanıyor hâlâ": kayıttaki sessiz boşluk kısaltıldı, satırın sonraki kısmı öne alındı, çıkan süre satırın sonuna eklendi; satırın dışında hiçbir şey değişmedi (`muzik4/kod/kaydir.py`, depo dışında).
- Uzatma: önceki sürümde ünlünün içindeki küçük bir çukur ve parça eklerindeki perde sıçramaları titreme olarak duyuluyordu. Sıkıştırıcı da sondaki sönümü geri yükseltiyordu. Yeni uzatma aynı kaydın ünlülerinden alınan zarfla yeniden sentezleniyor (WORLD): perde tek bir yumuşak eğriyle notaya iniyor, düzey düz, gürültü oranı kaydın kendi ünlülerine eşit. Sönüm zincirden sonra `--sus` ile veriliyor (`muzik4/kod/uzat_world.py`, depo dışında). Bu kısım yapay sentez; dağıtıcı sorarsa doğru beyan edilecek.
- 2. nakarat öncesi: kullanıcının sorusuna B seçeneği hazırlandı. 1. nakarattan önceki müzik duruşu altyapının kendisinden alınıp 2. nakarattan önceye kondu.

**Sonuç.** Teslim kontrolünün 14 maddesi geçti. Vokal kanalında her nefes noktası, ardından gelen sesin 23–33 dB altına indi (önce aynı düzeydeydi). Yutkunma da 5 dB kadar daha kısıldı ve çevresinin altında kaldı. Satır başlarının ilk ünsüzleri değişmedi. Konuşma tanıma "silemedim canım yanıyor hala"yı tek parça, iki "Utanmasam"ı tek "U" ile okuyor. Uzatmada perde düzgün iniyor, düzey çukursuz, sönüm geri yükselmiyor.

## 6w. 21 Aralık (5): imza ezgisi ve zengin eşlik

Kullanıcı BLOK3 ve Poizi şarkılarında girişte bir enstrümanın kendi ezgisini çaldığını, bizimkinin "basic bi beat" kaldığını söyledi. İstek: "aha bu o şarkı" dedirten, prodüksiyonlu bir eşlik.

**Ölçü.** Referansların eşlik kanalında (htdemucs, AudioSet etiketleri) BLOK3 ve Poizi'de telli çalgı (gitar), "Çok Güzel Gülüyorsun"da keman, Çakal'da org ve piyano öne çıkıyor. Vokal varken eşlikte öne çıkan bir ezgi neredeyse hiç yok. Buna göre imza ezgi vokalin olmadığı yerlerde çalıyor; nakarattaki zenginlik yaylılardan ve uzun karşı ezgiden geliyor.

**Ne yapıldı** (`hype.py`, `IMZA=1`; ayrıntı `araclar/imza.py`):
- İmza ezgisi: çelik telli gitar, çift kayıt (sağ ve sol). Her ölçüde akorun seslerinden 3-3-2 ritminde yükselip basamakla iniyor, tepe notaya alttan kayarak giriyor. Re7'de Hicaz dönüşüyle Sol'e çözülüyor. Girişte tek başına çalıyor ve telefon süzgecinden geçmiyor. Arada, iki nakarat sonrasında ve kapanışta dönüyor.
- Yaylı grubu (keman, viyola, çello; VSCO-2, CC0): ön nakarat, nakaratlar, köprü. Solo keman: 2. ve son nakaratta uzun notalı karşı ezgi, 2. nakarat sonrasında imzanın tepe notaları, köprüde seyrek bir çizgi. Arp: köprüde arpej. Glockenspiel: arada ve 2. nakarat sonrasında imzanın ilk notaları, 2. kıtada imzanın ilk hücresi, nakarat başlarında tek vuruş. Giriş ve kapanışta hafif plak dokusu.
- Eski riff, zil riff'i ve GM yaylıları bu düzende çıktı.

**Sonuç.** Anahtar verilmeden kurulan altyapı eskisiyle birebir aynı (örnek örnek karşılaştırıldı). Yeni düzende bölüm yükseklikleri eskisine 1 dB yakın kaldı. Teslim kontrolünün 14 maddesi geçti. Kullanıcının kulağı bekleniyor.

## 6x. 21 Aralık (6): 2. nakarat öncesi es, canlı giriş, doğal davul, çello, kontrbas, piyano

Kullanıcının yorumu: 1:42'deki es çok iyi (B), 1:44'teki keman çok iyi. Girişte yalnız gitar kalınca sönük duruyor. Davullar yapay ve sıradan. Gitar, çello, kontrbas, piyano eklensin ama abartılmasın.

**Ne yapıldı** (`hype.py`, `IMZA=1`):
- Es: 2. nakarattan önceki ters crash çıktı. Müzik artık 1. nakarattan önceki gibi duruyor (iki duruşun düzey eğrisi aynı).
- Giriş: telefon süzgeci kalktı. Keman imza ezgisine eşlik ediyor (giriş, ara, kapanış). Altta kontrbas kökleri ve uzun notalı bir çello çizgisi var (giriş, açılış, ara, iki nakarat sonrası). Açılışa kabaran gerçek bir asma zille giriliyor. Giriş eskisinden 2 dB kadar daha dolu.
- Davul: vuruşlara küçük zaman ve şiddet sapmaları, on altılık hi-hat'e hafif swing ve vurgu sırası eklendi. Trampet her vuruşta aynı örneği çalmıyor (üç örnek sırayla). Kıtada hafif hayalet trampetler var. Doldurmalar her ölçü yerine dört ölçüde bir geliyor.
- Ziller: sentez crash, riser ve ters crash yerine gerçek ziller (VSCO-2, CC0) kullanılıyor: vuruş ve kabaran asma zil.
- Eşlik: piyano 2. nakaratın ikinci yarısında ve son nakaratta yüksek, seyrek akorlar çalıyor. Shaker 2. nakarattan, tef 2. nakarat sonrasından itibaren giriyor. Hepsi ana çalgıların birkaç dB altında tutuldu.

**Sonuç.** Anahtar verilmeden kurulan altyapı yine eskisiyle birebir aynı. Yeni kanalların bölüm bölüm düzeyi ölçüldü; piyano, shaker ve tef öne çıkmasın diye bir tur daha kısıldı. Teslim kontrolünün 14 maddesi geçti. Girişin düzeyi eskisinden 2 dB kadar yüksek; gürültüye kayan tizi azaldı, gövdesi arttı. Öteki bölümler eskisine 0,4 dB yakın. Kullanıcının kulağı bekleniyor.

## 6y. 21 Aralık (7): 4 ölçülük giriş ve akılda kalan kanca

Kullanıcının yorumları sırayla: girişteki gitar baskın ve kulağı rahatsız ediyor; giriş biraz uzasın, akılda kalan bir imza ezgisi olsun. Tek başına önde keman ucuz duruyor. Yaylı, piyano ve arp katmanı "Türkiye ilk 50" değil, dizi jeneriği gibi. Pop naylon gitar riffi de hâlâ rahatsız ediyor; yan flüt gibi bir şey denensin, yaylılar şarkının içinde de gerektiği kadar duyulsun.

**Ne yapıldı:**
- Giriş 2 ölçüden 4 ölçüye çıktı (ayrı şarkı tanımı). Vokal işleme aracına, kaydı bu kadar ileri kaydıran bir seçenek eklendi (`--on_ek`). Önizlemeler hazır vokalin yeni altyapıyla karıştırılmasıyla yapıldı. Bu yöntem, gerçek karışımla ayrıca karşılaştırılıp doğrulandı.
- İki kanca ezgisi yazıldı: A yeni ve Hicaz renkli, B nakarat ezgisinden. Dört sesle denendi: solo keman, katmanlı orkestra, pop gitar ve şimdi flüt. Flüt sürümünde girişte gitar yok. Kancayı iki flüt çalıyor (biri titreşimli, biri düz); altında yumuşak, uzun yaylı akorları var. Girişin ilk iki ölçüsü hafif hi-hat ve el çırpmayla, son iki ölçüsü yarım davul ve basla geliyor. Flüt kancanın kısa hâli iki nakarat sonrasında gitarın yerini alıyor.
- Yaylılar açılışta, nakarat öncesinde, 1. nakaratta ve sonrasında öne alındı. Açılışta naylon gitar biraz kısıldı.
- Örnekleyici düzeltmeleri (`imza.py`): her örneğin kendi akort sapması ölçülüp düzeltiliyor (`INCE_AKORT=1`). Dinamik katmanlar doğru okunuyor; her örneğin düzeyi eşitleniyor; az örnekli katmanlar atılıyor (`VKATMAN=1`). Bu düzeltmeden önce kontrbas ve yaylılarda notadan notaya düzey zıplıyordu; köprüdeki kontrbas olması gerekenden çok yüksekti. Şimdi aynı çalgının notaları aynı düzeyde.

**Sonuç.** Anahtar verilmeden kurulan altyapı eskisiyle birebir aynı. Durakların zamanı uzun girişle birlikte doğru kayıyor. 1. ve 2. nakarattan önceki eslerin düzey eğrisi eskisiyle aynı. Önizleme masterlarında gerçek tepe sınırın altında. Kullanıcının A/B seçimi ve flüt ile yaylılar hakkındaki kulağı bekleniyor.

## 7. Yeniden çalıştırmak için

```
cd muzik/araclar
python3 denetim.py ../sarki-02-utanmasam -3
python3 nota_olc.py ../sarki-02-utanmasam/tanim.json
python3 karisim_olc.py ../sarki-02-utanmasam/onizleme/ton-3_rehber_vokal.mp3 ../sarki-02-utanmasam/tanim.json
SARKI=../sarki-02-utanmasam/tanim.json VOKAL=vokal_insan_ton-3.wav python3 hype.py ../sarki-02-utanmasam <gecici> <ornekler> -3
python3 perde_kontrol.py ../sarki-02-utanmasam/zamanlama_orijinal.json <vokal.wav> -1 0 -3
python3 vokal_isle.py <kayit> ../sarki-02-utanmasam --tmp <depo_disi> --ornekler <ornekler> --ton 2 --altyapi <gecici>/hype_altyapi_ton+2.wav \
  --sertlik_nakarat 1.0 --son_serbest 1 --satir_esitle 0.9 --hece_esitle 0.8 --telefon P1 [--sesli_not 'Açılış/C1,Açılış/C2'] [--yama <yama.wav>=V1c,V1d]
```

`hype.py` için ortam değişkenleri:
- `KANAL=1`: her kanalı ayrı dosyaya yazar (`<gecici>/hype_kanal/`, kayan noktalı).
- `TEPE_kick=…`, `TEPE_snare=…`, `TEPE_clap=…`, `TEPE_hat=…`: davul tepe seviyeleri (dB).
- `SEV_<kanal>=…`: öbür kanalların seviyesi (LUFS).
- `SON=arama`: kapanışta çalma sesi yerine titreşim (söz önerisi kabul edilirse varsayılan olacak).
- `SUS=0`: nakaratlardaki davul duruşlarını kapatır.
- `ELCIRP=0`: gerçek el çırpması katmanını kapatır.
- `DAVUL_KIRP=…`: davul veriyolundaki yumuşak kırpma (dB; varsayılan 3).

Kullanıcının kaydı için 18 Aralık (4) zinciri (`vokal_isle.py`'ye ek argümanlar):

```
--cift_nakarat 0.6 --cift_kita 0.4 --kita_alt 7.5 --surucu 0.5 --islik 7 --sik 2.5 --hava 3 --vokal_db -1.7
```

Çok tekrarlı kayıttan bitiş sürümü (19 Aralık 3; kayıtlar ve bütün çıktılar depo dışında):

```
python3 kayit_sec.py tara <kayit> ../sarki-02-utanmasam --satirlar 8-13 --ad B1 --cikti <depo_disi>/B1.json     # her dosya için
python3 kayit_sec.py sec ../sarki-02-utanmasam <depo_disi>/*.json --kes <depo_disi>/kes --ek "--ust 180 --esik 30 --kalan 10 --sertlik_nakarat 1.0 --son_serbest 1"
bash <depo_disi>/kes/komutlar.sh
python3 vokal_isle.py <ana kayit> ../sarki-02-utanmasam ... --konusma 'V2b:bilmez miyim;V1b:geçti' --master_db 3.5 $(cat <depo_disi>/kes/ana_arg.txt)
HIT_BICIMI=1 python3 karisim_olc.py <depo_disi>/<ad>.wav ../sarki-02-utanmasam/tanim.json
python3 teslim_kontrol.py <depo_disi>/<ad>.wav --yaz <depo_disi>/utanmasam_master.wav
```

Üç perdede gelen kayıtlar (19 Aralık 4): altyapı her perde için ayrı yazılır (`python3 hype.py <sarki> <cikti> <ornekler> <ton>`; Sol 0, La 2, Do 5), `kayit_sec.py tara` ve `vokal_isle.py` aynı `--ton` ile çalışır. Seçici akışına eklenenler: `--ek "… --gam_cek 0.8"`, ana çalıştırmada `--gam_cek 0.8 --eq '<perdeye göre>'`; `--kuyruk` `ana_arg.txt`'den gelir. Vokalin rengi `python3 dinle/vokal_bant.py biz <ad>_vokal.wav` ile §6l'deki tabloya bakılarak ayarlanır.

Bölümlerin satır sıraları §6k'deki tabloda (tam kayıt için `--satirlar 0-33`; eldeki tam kayıtta tek tekrar bulundu, 34 satırın hepsi söz denetiminden geçti).

Söyleyiş ölçümleri (19 Aralık; `hece_hizala.py` bir iş dosyası ister: `[{"ad", "wav", "bpm", "kelimeler": [[kelime, bas, son, olasılık], …]}]`):

```
python hece_hizala.py <hizalama.jsonl> <is.json>
python satir_sonu_bicim.py <bicim.jsonl> <is.json> -- <hizalama.jsonl>
python soyleyis_cesitlilik.py <is.json> -- <hizalama.jsonl>
```

Hit ölçümlerinin ham verisi (indirilmiş önizlemeler, sözler) depoya girmez; betiklerde yalnız toplu sayılar durur.
