# Gündelik konuşma Türkçesi: nasıl konuşuyoruz, ne konuşuyoruz, hangi veriyle bakılır

> Bu dosya bir araştırma ajanının raporudur (17 Aralık 2026). Sayıların kaynağı her satırda yazıyor; kaynakları ben ayrıca tek tek açıp doğrulamadım. "Ö" etiketli sayımlar açık veri üzerinde yapılmış kaba sayımlardır. Özet ve şarkıya etkisi: [`README.md`](README.md).

Hazırlanma tarihi: 17 Aralık 2026. Konu konuşma dilidir; şarkı sözü çözümlemesi yapılmadı.

## 0. Nasıl okunur

**Kanıt etiketleri.** Her sayının yanında kaynağı var.

| Etiket | Anlamı |
|---|---|
| **[A]** | Hakemli makale ya da tez; metnini indirip okudum |
| **[B]** | Kurum anketi ya da resmî istatistik |
| **[C]** | Haber ya da popüler liste; zayıf kanıt |
| **[Ö]** | Kendi ölçümüm: açık veriyi indirip saydım (yöntem Ek-1'de) |
| **[2.el]** | Özgün kaynağı açamadım; başka bir kaynağın aktarımından aldım |

`(K12)` gibi numaralar sondaki kaynakçaya gider. `/M` = bir milyon sözcükte kaç kez geçtiği.

**Üç sınır.**

1. Türkçe doğal konuşmanın açık, indirilebilir bir çevriyazı derlemi yok (ODTÜ Sözlü Türkçe Derlemi başvuruyla açılıyor). Bu yüzden *konuşma* sayıları küçük derlemlerden geliyor (18 bin–280 bin sözcük). Büyük sayılar *yazışmadan* geliyor.
2. Yazışma konuşma değildir: yazarken dolgu sözcükler azalır, ses düşmesini yazıp yazmamak bir tercihe dönüşür. İki tür sayıyı hep ayrı sütunda verdim.
3. Kendi ölçümlerim düzenli ifadeyle yapılmış kaba sayımlardır. Ölçtüğüm yazışma verisi Bluesky kullanıcılarından geliyor; yaş bilgisi yok, kullanıcı kitlesi büyük olasılıkla yetişkin ve kentli. 18–30 yaşı temsil ettiğini söyleyemem.

**Kullandığım veri tabanları**

| Kısa ad | Ne | Büyüklük | Tür | Kaynak |
|---|---|---|---|---|
| STD demo | ODTÜ Sözlü Türkçe Derlemi tanıtım sürümü | 23 konuşma, 18.357 sözcük, 2,4 saat | doğal konuşma | K2 |
| STD | Sözlü Türkçe Derlemi (yayın öncesi sürüm) | 107 konuşma, ≈280.000 sözcük, ≈22 saat | doğal konuşma | K4, K5 |
| Yılmaz | 12 konuşmalık doktora verisi | 12 konuşma | doğal konuşma | K3 |
| CoTY | Türkçe Gençlik Dili Derlemi | 168.748 sözcük, 123 konuşmacı (62 kız, 61 erkek), 14–18 yaş, 26 sa 11 dk | arkadaş sohbeti | K6 |
| Bluesky-TR | Bluesky'da Türkçe karşılıklı yazışmalar | 134.663 zincir, 556.825 mesaj, 4.662.500 sözcük | yazılı sohbet | Ö1 |
| OPUS altyazı | OpenSubtitles v2018 Türkçe sıklık listesi | 705.088.559 sözcük | çeviri film altyazısı | Ö2 |
| YODAS örneği | YouTube konuşmalarının altyazısı, 2 dosya | 130.622 sözcük, 215 video | konuşma, yazımı düzeltilmiş | Ö3 |

---

## Bir sayfada: en önemli 10 bulgu

1. **Konuşmanın yaklaşık yüzde biri "şey", yüzde biri "yani".** Konuşmada *şey* 12.403/M (K6), *yani* ≈10.241/M (K2'deki sayılardan hesabım). Yazışmada *şey* 2.418/M, *yani* 1.205/M (Ö1): beş ile sekiz kat daha az. Yazı diliyle düşünen metin bu ikisini hiç kullanmaz.
2. **Bazı kısalmalar yazıda bile çoğunlukta, bazıları değil.** Yazışmada kısaltılmış yazımın payı: *yapıcam/gelicem* %70, *di mi* %60, *baya* %84, *bişey* %47, *bi* %33, *geliyo* %18, *geliyom* yalnız %2 (Ö1). *‑ıcam* nötr-gündelik, *‑yom* ise işaretli (ağız ya da şaka tınısı).
3. **Devrik cümle konuşmada kural dışı değil, yarı yarıya.** Kendiliğinden konuşmada özne-nesne-yüklem üçü de varken yüklem yalnız %56 sonda; %44'ünde sonda değil (Slobin ve Bever 1982, 500 sözce; [2.el], K8). İşlevi: önce yargıyı söyle, sonra aklına geleni ekle (K1).
4. **Sözceler kısa.** Konuşmada cümle ortalama üç kelime (K1, ≈5.000 sözcüklük örnek). Yazışmada mesajların ortancası 6 kelime; %43,3'ü beş kelime ya da daha kısa (Ö1).
5. **Cümlenin sonu doludur.** Yazışmada en sık mesaj sonu sözcüğü *ya* (8.519 mesaj). *artık, be, zaten, yani, galiba, sanki, bari, maalesef* en sık sonda durur (Ö1). Gençlerde hitap sözcüklerinin %40'ı sonda, %33'ü başta (K6).
6. **"Hayır" değil "yok", "evet"in yanında "aynen".** Konuşmada *yok* 270, *hayır* 150 (K4). *Aynen* gençlerde 1.950/M, yetişkin derleminde 19,93/M: yaklaşık yüz kat (K6).
7. **Duygu dolaylı söylenir.** Türkçe iletişim deyimlerinin %66'sı dolaylı, Almancada %12 (K24). *Üzgünüm* çeviri altyazıda yazışmaya göre yaklaşık on kat sık; gündelik karşılığı *üzüldüm, kusura bakma, canım sıkkın* (Ö1, Ö2). Kapanış sözü *neyse*: 3.874 mesaj (Ö1).
8. **Mesajda nokta yok.** Mesajların %67,7'si noktalama olmadan bitiyor; noktayla biten %15,0 (Ö1). *slm, nbr, kib* artık nadir (77, 32, 22 kez); *tmm* 308'e karşı *tamam* 4.809 (Ö1).
9. **Kalıcı argo ile liste argosu ayrı şeyler.** 4,66 milyon sözcüklük yazışmada *aynen* 1.692, *kral* 969, *flört* 684, *kanka* 513, *darlamak* 356 mesajda geçiyor. Haber listelerindeki *rizz, salty, simp, no cap* hiç geçmiyor; *situationship* 2, *delulu* 5, *red flag* 17 (Ö1).
10. **Gençlerin derdi para, iş, gelecek ve kararsızlık.** Evlenmeyi "düşünüyorum ama emin değilim" diyen %47,8; ekonomi evlilik kararını etkiliyor diyen %89,4 (K30). Yurt dışına yerleşmek isteyen %28 (K29). Annesiyle yaşayan %60,2; yalnız yaşamak isteyip yaşayamayan %28,1 (K32). Ghosting yaşadığını söyleyen üniversiteli %40,9 (K34). Yazışmada *iş* 2.956/M, *aşk* 1.081/M (Ö1).

---

# BÖLÜM 1 — İnsanlar NASIL konuşuyor

## 1a. Ses düşmeleri ve kısalmalar

Akın (K1), ODTÜ derleminden ≈5.000 sözcüklük bir örnekte bu kısalmaları tek tek belgeliyor ve şimdiki ve gelecek zaman eklerindeki düşmeler için şunu yazıyor: "çok sık görülür ve … birçok kişi tarafından normal karşılanır." Yüzde vermiyor. Yüzdeleri yazışma verisinde ben saydım (Ö1): **sütundaki pay, insanların bu biçimi yazarken de kısaltma oranıdır; söyleyişteki oran bundan yüksektir.**

| Yazı dili | Konuşma biçimi | Konuşmada (kaynak) | Yazışmada kısa yazımın payı (Ö1) | Karar |
|---|---|---|---|---|
| ‑acağım / ‑eceğim | yapıcam, gelicem, gitcem | Sık, normal (K1); dijital yazıda "yaygın ve öngörülebilir" (K12) | 8.305'e karşı 3.558 → **%70** | Genel |
| ‑acağız / ‑eceğiz | gidicez, alcaz, çıkıcaz | K1 | 2.800'e karşı 2.415 → %54 | Genel |
| bayağı | baya | — | 1.749'a karşı 334 → **%84** | Genel |
| vallahi | valla | K1 | 4.863'e karşı 891 → %85 | Genel |
| değil mi | di mi, dimi | K1; gençlerde yanıt sözü (K6) | 2.368'e karşı 1.581 → **%60** | Genel |
| nerede / orada / burada | nerde / orda / burda | K1 | %53 / %42 / %37 | Genel |
| tabii | tabi | K1 | 2.880'e karşı 2.703 → %52 | Genel |
| bir şey | bişey, bişi, bi şey | "Çok sık" (K1); gençlik derleminde anahtar sözcük (K6) | 4.488'e karşı 5.075 → %47 | Genel |
| bir | bi | "Genellikle" (K1) | 31.474'e karşı 64.203 → **%33** | Genel |
| bir de / bir daha / bir tane / bir tık | bi de / bi daha / bi tane / bi tık | — | %43 / %46 / %50 / %66 | Genel |
| ‑yorsun | yapıyosun | K1 | 2.087'ye karşı 5.559 → %27 | Genel |
| herhalde | heralde | K12 | 327'ye karşı 1.035 → %24 | Yaygın |
| ‑yor (o) | geliyo, yapıyo, diyo | Sık, normal (K1) | 11.094'e karşı 50.140 → **%18** | Söyleyişte genel; yazımı seçmeli |
| ‑yorlar / ‑yordu | geliyolar / geliyodu | K1 | %18 / %17,5 | Aynı |
| ne oldu, ne olur, ne haber, ne yapalım | noldu, nolur, naber, napalım | naaptın, naabalım, nolacak (K1) | 602 / 398 / 277 / 219 kez | Genel soru kalıpları |
| ne yapıyorsun | napıyosun, napıyon | K1 | 41 + 34'e karşı açık yazım 20 + 12 | Genel |
| dakika, hanımefendi, anneanne, ancak | dakka, hanfendi, annane, anca | K1 | ölçmedim | Söyleyişte genel; pek yazılmaz |
| ‑yoruz | gidiyoz | Örnek var (K1) | 447'ye karşı 9.022 → %4,7 | **İşaretli** |
| ‑yorum | geliyom, diyom | Örnek var (K1); K12 "yaygın" diyor | 1.332'ye karşı 62.610 → **%2,1** | **İşaretli**: ağız ya da şaka-samimiyet tınısı |
| ‑yorsun | biliyon, napıyon, geliyon | K1 | birkaç yüz (diyon 64, biliyon 55, napıyon 34) | Bölgesel-samimi |
| ile (‑le / ‑la) | arkadaşlarlan, zornan | Ağız özelliği (K1) | ölçmedim | Bölgesel |
| böyle / öyle / şöyle | böle / öle / şöle | — | %1,9 / %0,9 / %1,9 | Yazımda eskimiş ya da çocuksu |
| kanka, valla, evet | qanqa, walla, ewet | 2018 lise verisi (K13) | qanqa 8, walla 101 (valla 4.863), ewet 9 kez | Eskimiş |

Notlar:

- *‑yom* için kaynaklar çelişiyor: K12 bu yazımı "yaygın" sayıyor, benim sayımımda %2,1. Bluesky kitlesi genç değilse fark buradan geliyor olabilir; yine de *geliyom* ile *gelicem* aynı düzeyde değil.
- Çeviri altyazıda bu biçimler yok denecek kadar az: *‑yo* 23/M (yazışmada 2.379/M), *‑ıcam* 33/M (yazışmada 1.268/M), *bi* 115/M (yazışmada 6.750/M) (Ö2).
- YouTube altyazılarında da yok: 73.538 sözcükte *‑yo* 1 kez, *‑yor* 1.123 kez (Ö3). Altyazı yazanlar söyleyişi düzeltiyor; bu tür veriden ses düşmesi öğrenilmez.
- "‑ler düşmesi" (çoğul öznede yüklemin çoğul eki almaması) için sayısal kaynak **bulunamadı**.

## 1b. Sözdizimi

**Devrik cümle**

- Sıklık, konuşma: Slobin ve Bever (1982), 500 kendiliğinden sözcede özne, nesne ve yüklemin üçü de bulunan dizilişleri saymış (Ö özne, N nesne, Y yüklem): ÖNY %48, ÖYN %25, NYÖ %13, NÖY %8, YÖN %6, YNÖ %1'den az. Yüklem %56 sonda, %44 sonda değil. [2.el]: sayılar Türk vd.'nin aktarımından (K8); özgün makaleyi açmadım.
- Sıklık, yazı: BOUN ağaç yapılı derleminde (9.761 yazılı cümle) üç öğe de varken ÖNY %59,53, NYÖ %22,44, YÖN %6,75, ÖYN %5,89, NÖY %4,46, YNÖ %0,94 (K8). Tüm öğe dizilişlerinde yüklemin sonda olmadığı durum 15.436'da 2.711, yani %17,6 (K8, Tablo 14'ten hesabım).
- Yazışmada alt sınır: en az üç kelimelik mesajların %1,06'sı çekimli fiilden sonra kişi zamiriyle, %1,69'u zaman-yer zarfıyla bitiyor (Ö1). Bu dar bir kalıp sayımıdır; gerçek oran daha yüksek.
- İki kalıpta doğrudan karşılaştırma: *seni seviyorum* 141, *seviyorum seni* 58 (devrik %29); *seni özledim* 33, *özledim seni* 19 (devrik %37) (Ö1).
- İşlev: Akın'a göre konuşan kişi yargıyı hemen vermek ister, sonra aklına geleni yüklemin arkasına ekler; bu bilinçli bir süsleme değil, yargıya odaklanmadır (K1). Arkaya düşenler zaman, yer, kişi ve söylem sözcükleridir: "ben de öyle demiştim ona zaten", "hep kahve içmeye gitmek zorunda değiliz yani hani", "siz ona ikiniz gidersiniz olmazsa" (K1). Dilbilim yazınına göre yeni bilgi yüklemin hemen önünde durur; bilinen bilgi yüklemden sonraya atılabilir (K8).
- "Devrik cümle Türkçede en çok konuşma dilinde yer alır" (K9); ders kitabı tartışması için K10.

**Özne düşmesi.** Türkçe özne düşüren bir dil; açık özne ancak odak ya da bağlam değişikliği için kullanılır (K8). Yazılı derlemde nesnesi yazılı tümcelerin %72,5'inde özne yazılmamış (K8, Tablo 14'ten hesabım: 6.458'e karşı 2.446). Konuşma için oran **bulunamadı**.

**Sözce uzunluğu**

- Konuşma: "cümlelerdeki sözcük sayısı ortalama üç kelimedir"; cümleler çoğunlukla basit, fiilimsi az (K1).
- Yazışma: mesaj başına ortalama 8,7, ortanca 6 kelime; %43,3'ü en çok beş, %72,5'i en çok on kelime (Ö1).
- YouTube altyazı bölütleri: ortanca 5 ve 7 kelime (Ö3). Bu altyazı bölütüdür, sözce değildir.

**Yarım bırakılan cümle.** Akın eksiltili cümleleri konuşmanın olağan parçası sayıyor: "Pazartesi…", "çorbayı…?", "Edirne'den…" (K1). Yazışmada mesajların %4,3'ü üç noktayla bitiyor (Ö1). Konuşmadaki oran **bulunamadı**.

**Tekrar.** Onay ve pekiştirmede ikileme: "olsun olsun", "yok yok", "iyiydi iyiydi", "tabi tabi", "evet evet", "ya ya" (K1). Yazışmada: *yok yok* 642, *evet evet* 472, *çok çok* 451, *tamam tamam* 256, *gel gel* 101, *aynen aynen* 45 kez (Ö1).

**Kendini düzeltme.** Cümle ortasındaki *yani* düzeltme işaretidir (K3: 1.032 *yani*nin 229'u, %22'si ortada). *Şey* de düzeltme, kelime arama ve sözü elde tutma için kullanılır (K2). Düzeltmenin kendi sıklığı **bulunamadı**.

**"Gereksiz sözcük".** Yazıda anlatım bozukluğu sayılan fazlalık, konuşmada akıcılığın parçası (K1).

**En sık kısa söz dizileri (Ö1)**

- Tek başına mesaj olanlar: *evet, kesinlikle, tamam, ben de, maalesef, aynen, bence de, umarım, doğru, peki, bakim, anlaştık, olur, aynen öyle, tamamdır, eyvallah, mantıklı, yaaa, üzdü, keşke, yok artık, hem de nasıl, hadi bakalım, noldu*.
- Açılışlar: *ben de, o zaman, bu arada, yok ya, yok yok, bi de, evet ya, ay ben, ya ben, valla ben, neyse ki, di mi*.
- Kapanışlar: *…o zaman, …şu an, …var mı, …ben de, …di mi, …mi ya, …demek ki, …gerek yok, …özür dilerim, …merak ettim, …gibi hissediyorum, …gibi geliyor bana, …ben ya, …var ya*.
- Üçlüler: *bir şey yok, ama yine de, o kadar da değil, ben de öyle, ne yazık ki, değil mi ya, iyi ki varsın, tamam o zaman, ne gerek var, gibi geliyor bana, o değil de, hem de nasıl, ne olursa olsun, bu ne ya, yapacak bir şey yok*.

## 1c. Söylem belirleyicileri ve dolgu sözcükler

Konuşma sütunu derlem çalışmalarından; yazışma sütunu Ö1. "Baş / son", sözcüğün mesajın ilk ya da son sözcüğü olma yüzdesidir.

| Sözcük | Konuşmada sıklık | Yazışmada /M | Baş / son % (yazışma) | Konuşmada konum | İşlev |
|---|---|---|---|---|---|
| **şey** | 12.403/M, konuşmacıların %92'si (K6); STD demoda tüm biçimleriyle 301 = 16.397/M (K2) | 2.418 | 1,7 / 5,3 | Orta %88, baş %11, son %1 (K3, 851 örnek) | Kelime arama, düzeltme, sözü tutma, yeni konu açma, yüz koruma (K2) |
| **yani** | STD demoda 188 = 10.241/M (K2); YouTube'da 6.061–6.813/M (Ö3) | 1.205 | 17,9 / 20,9 | Baş %49, orta %22, son %29 (K3, 1.032 örnek) | Başta bağlar ve sürdürür; ortada düzeltir; sonda özetler, pekiştirir, sözü devreder (K3). "Dört gün yani", "valla yani" (K1) |
| **ya** | 880 = 5.215/M (K6); YouTube'da 3.318–4.502/M (Ö3) | **8.589** | 10 / 21 | — | Pekiştirme, sitem, şaşırma, neden bildirme ("gidiyoz ya") (K1). Yazışmada en sık yedinci sözcük |
| **işte** | 12 konuşmada 473 (K3); YouTube'da ≈2.000/M (Ö3) | 1.422 | 17,5 / 21,5 | Baş %43, orta %42, son %15 (K3) | Anlatıyı ilerletme, "bildiğin gibi" |
| **falan / filan** | f(a)lan 1.468 (K6) | 1.579 / 218 | 0,4 / 7,0 | Sözcükten hemen sonra | Belirsizleştirme, "ve benzeri" |
| **hani** | YouTube'da 639–1.244/M (Ö3) | 214 | 27,8 / — | Her yerde (K1) | Hatırlatma, ortak bilgiye çağrı |
| **ee** | 436 = 2.584/M (K6) | — | — | — | Duraksama |
| **evet** | 9.375/M gençlerde, 7.853/M yetişkin derleminde (K6) | 2.030 | 56 / — | — | Onay, dinliyorum işareti, konu kapama (K5) |
| **yok** ("hayır" yerine) | 280 bin sözcükte *yok* 270, *hayır* 150 (K4) | yok 4.787, hayır 579 | — | — | Reddetme, konu değiştirme; *hayır* daha çok yayın dilinde (K4) |
| **aynen** | Gençlerde 329 = 1.950/M; yetişkin derleminde 3 = 19,93/M (K6) | 377 | 65,3 / — | — | %47 dinliyorum işareti, %25 katılma (K6). "Aynen öyle" 353 kez (Ö1) |
| **kanka** | 680 = 4.030/M; %59'u başta (K6) | 85 | 31,7 / 14,1 | Baş | Hitap; kızların %48'i de kullanıyor (K6) |
| **abi** | 302 = 1.790/M; çoğu ortada (175), sonra sonda (117) (K6) | 1.363 | 30,7 / 15,8 | Orta ve son | Hitap, cinsiyetten bağımsız |
| **lan / ulan / la** | 299 = 1.772/M; 197'si sonda (K6) | 427 / 227 / 152 | lan 19,8 / 10,8 | Son | Erkek konuşmasında (K6) |
| **be** | 93 = 551/M (K6) | 1.246 | 0,5 / 20,8 | Son | Yakınma, yumuşatma |
| **valla** | — | 1.043 | 38,5 / 16,0 | — | İçtenlik, "gerçekten" |
| **bence** | — | 1.611 | 22 / 22 | — | Görüş bildirme |
| **zaten** | — | 2.006 | 5,7 / 17,6 | — | "Bilinen şey bu" |
| **artık** | Gençlik derleminde ilk 100 sözcükte (K6) | 1.565 | 6,6 / 22,7 | — | Bıkkınlık, eşik |
| **neyse** | — | 838 | 27,6 / 6,8 | — | Konuyu kapatma |
| **tamam** | — | 1.031 | 45,6 / 12,7 | — | Kabul, kapama |
| **galiba / sanki / bari** | — | 513 / 588 / 328 | son %28 / %24 / %32 | — | Yumuşatma |

Tablonun gösterdikleri:

- **Dolgunun konuşmadaki yoğunluğu.** *Şey* konuşmada yazışmaya göre yaklaşık beş kat, *yani* yaklaşık sekiz buçuk kat sık. Yazıya geçerken ilk bunlar siliniyor. *Ya* tersine yazışmada daha da sık.
- **Yılmaz'ın sıralaması** (12 konuşma): *yani* 1.032, *şey* 851, *işte* 473 (K3). STD demoda tek başına *şey* (116), *yani*den (188) sonra ikinci; ekli biçimleriyle birlikte *şey* öne geçiyor. Yalnız *hı-hı, hm, ha* gibi sesler daha sık (K2).
- **Onay sesleri.** Gençlik derleminde sözcük olmayan yanıtlar 1.305 kez: *hı-hı* 337, *hıı* 147, *ha* 146, *hı* 126, *haa* 86, *hmm* 59, *oha* 40 (K6). Sözcük olan yanıtlar 1.728 kez; %45'i *evet* (793). *Ciddi misin* 16, *harbi mi* 12 (K6).
- **Hitap.** Gençlik derleminde 2.111 hitap: *kanka* 680, *oğlum* 452, *abi* 302, *lan/ulan* 299, *aslanım* 84, *kardeşim* 58, *bro* 38, *canım* 26, *aga* 20. Konum: son %40, baş %33, orta %24, tek başına %2 (K6).
- **Pekiştirme.** *Çok* 1.705 kez (10.104/M; derlemin yedinci en sık sözcüğü). Ardından *biraz* 196, *bayağı* 188, *bir tık* 26. Kızlar 1.955, erkekler 901 pekiştirici kullanmış (K6).
- **Tezdeki iki tutarsızlık.** K6'nın tablolarında *ya* için bağıl sıklık 1.514,88, *f(a)lan* için 5.462,37 basılmış. Ham sayılardan (880 ve 1.468) hesaplayınca 5.215/M ve 8.699/M çıkıyor. *Ya* için dizgi hatası olmalı; *falan* için hangi sayının doğru olduğunu bilmiyorum.

## 1d. Duygu ifadesi

**Dolaylılık ölçülmüş bir özellik.** Türkçe iletişim deyimlerinin %66'sı dolaylı, %34'ü doğrudan; Almancada %12 dolaylı, %88 doğrudan (K24).

**Üzüntünün kelime dağarcığı bedenden geliyor.** Türkçe üzüntü deyimlerinde en verimli organlar *yürek/kalp* ve *ciğer*. Baskın imge ateş: *yüreği yanmak, ciğeri yanmak, bağrı yanmak, yüreğine ateş düşmek* (İngilizce karşılığı yok). İkinci imge darbe: *kalbi kırılmak, ciğeri parçalanmak*. Üçüncüsü yük ve tıkanma: *boğazı düğümlenmek, yüreği sıkışmak*. Ayrıca *gözleri dolmak, burnunun direği sızlamak, boynu bükülmek* (K23; yazar verinin sınırlı olduğunu belirtiyor).

**Yazışmada duygu nasıl söyleniyor (Ö1; 556.825 mesajda kaç mesajda geçtiği)**

| Ne söyleniyor | Sayılar |
|---|---|
| Üzüntüyü küçülterek | *canım sıkkın / sıkıldı* 222, *moralim bozuk* 97, *içim acıdı / sıkıldı / daraldı / burkuldu* 206, *üzüldüm* 427, *üzdü* (tek başına mesaj olarak sık) |
| Doğrudan ad koyarak (seyrek) | *iyi değilim* 87, *mutsuzum* 67, *yalnızım* 44, *kötüyüm* 41, *kırıldım* 55, *alındım* 49 |
| "İyiyim" diyerek | *iyiyim* 597 (*iyi değilim*in yaklaşık yedi katı) |
| Özlemi dolaylı söyleyerek | *aklıma geldi* 1.051, *keşke* 2.559, *özledim* 461, *unutamıyorum* 28 |
| Şefkat | *kıyamam* 753 |
| Öfkeyi abartıyla | *kafayı yedim* 218, *çıldırdım* 212, *sinir oldum* 185, *delirdim / delircem* 180, *bıktım* 156, *yoruldum* 152 |
| Küsme ve tavır | *küs‑* 571, *trip at‑* 75, *bana ne* 273, *umrumda* 166 |
| Boş verme ve kapama | *neyse* 3.874, *boşver* 691, *takma / takmıyorum* 350, *napalım* 322, *yapacak bir şey yok* 168, *geçer / geçecek* 808 |
| Kadere bağlama | *nasip* 334, *kısmet* 330, *hayırlısı* 293 |
| Şakaya vurma | *şaka şaka / şaka bir yana* 278 |
| Ünlemler | *ay* 6.163, *of / off / of ya* 2.248, *aman* 1.344, *yazık* 784 |

Dikkat: bu sayımlar kalıbın geçtiği mesajları sayıyor, anlam ayrımı yapmıyor. *Ağlıyorum* (317) çoğu kez gülmeyi anlatıyor olabilir; ayırmadım.

**Yumuşatma cümlenin sonunda.** *…gibi geliyor bana, …gibi hissediyorum, …galiba, …sanki, …bence* en sık mesaj sonlarında (Ö1). Akın'ın konuşma örneklerinde de aynı: yargı önce, yumuşatma sonra (K1).

**Küsmek.** Yakın biriyle çözülmemiş bir çatışmadan sonra konuşmayı kesmek; bağışlama, kısmi çözüm ya da kopmayla biter (K25). Tezin yalnız başlık sayfasını okudum, tanım arama özetinden: [2.el].

**"Çeviri kokan" duygu sözleri (Ö2 ile Ö1 karşılaştırması, /M)**

| Sözcük | Çeviri altyazı | Gerçek yazışma | Oran |
|---|---|---|---|
| tanrım | 1.021 | 26 | altyazıda ≈39 kat |
| üzgünüm | 808 | 83 | ≈10 kat |
| dostum | 626 | 114 | ≈5,5 kat |
| lütfen | 1.555 | 553 | ≈2,8 kat |
| harika | 863 | 307 | ≈2,8 kat |
| sanırım | 1.025 | 662 | ≈1,5 kat |
| valla | 9 | 1.043 | yazışmada ≈116 kat |
| abi | 49 | 1.363 | ≈28 kat |
| baya | 20 | 375 | ≈19 kat |
| mesela | 97 | 515 | ≈5 kat |
| be | 274 | 1.246 | ≈4,5 kat |
| falan | 397 | 1.579 | ≈4 kat |
| zaten | 574 | 2.006 | ≈3,5 kat |
| ya | 2.645 | 8.589 | ≈3,2 kat |
| neyse | 271 | 838 | ≈3,1 kat |
| hani | 85 | 214 | ≈2,5 kat |
| işte | 630 | 1.422 | ≈2,3 kat |

Üstteki altı sözcük bir metinde yoğunsa metin çeviri gibi duruyor; alttaki on bir sözcük hiç yoksa konuşma gibi durmuyor.

Özür için gündelik dağılım: *kusura bakma* 609, *pardon* 627, *özür dilerim* 542, *üzgünüm* 387, *affedersin* 96 mesaj (Ö1). Akın, gençlerdeki *görüşürüz* ve *kendine iyi bak* kalıplarını çeviri kaynaklı sayıyor (K1).

## 1e. Mesajlaşma dili

**Noktalama ve biçim (Ö1)**

| Özellik | Mesajların payı |
|---|---|
| Hiç noktalama olmadan bitiyor | **%67,7** |
| Noktayla bitiyor | %15,0 |
| Üç noktayla bitiyor | %4,3 |
| Soru işareti içeriyor | %7,8 |
| Ünlem içeriyor | %2,0 |
| Küçük harfle başlıyor | %22,4 |
| Emoji içeriyor | %21,3 |
| Klavyeye rastgele basarak gülme (*sjsj, ksks, asdfg*) | %11,2 |
| *:)* ya da *:D* | %6,7 |
| Harf uzatma (*yaaa, çoook*) | %6,4 |
| *haha / ahaha* | %2,5 |

- Küçük harf oranı düşük çıkıyor, çünkü telefonlar ilk harfi kendiliğinden büyütüyor.
- Rastgele harfle gülme, *haha*dan yaklaşık dört buçuk kat yaygın.
- Türkçe öğretmeni adaylarının WhatsApp yazışmalarında da noktalama çok az kullanılmış, yerine emoji konmuş (K14, 30 kişi). Stresli ve kararsız anlarda emoji azalıyor (K15).
- Noktanın soğuk algılanması üzerine Türkçe çalışma **bulunamadı**. Bilinen çalışma İngilizce: Binghamton, 126 öğrenci; Türkçe basına haber olarak geçmiş (K26).

**Üç yazım stratejisi (K12; kavramsal çalışma, sıklık vermiyor)**

- İskelet yazım: *slm, nbr, tmm, ztn, hyr, mrb, msj, tşk, kib, inş, nys*.
- Yazımsal vurgu: *hayırrr, eveeet, çooook, yaaa, offff, noluuur*. İşlevleri: sitem, şaşkınlık, rica, bıkkınlık.
- Yazımsal kaynaşma: *bisi, bidaha, biara, heralde, saol, napcam bilmiyom, gelcem bekle, noldu yine*.

**Kısaltmalar bugün ne kadar yaşıyor (Ö1; kaç kez)**

| Kısaltma | Sayı | Açık yazımı |
|---|---|---|
| aq | 1.537 (üçte biri mesaj sonunda) | — |
| amk | 1.183 | — |
| tmm | 308 | tamam 4.809 |
| tşk | 133 | — |
| knk | 89 | kanka 398 |
| slm | 77 | — |
| nbr | 32 | naber 277 |
| kib | 22 | — |

Klasik SMS kısaltmaları (*slm, nbr, kib*) bu veride nadir; *mrb* 13, *ztn* 8, *hyr* 21, *msj* 11, *nys* 20 kez. Yaşayan tek iskelet yazım *inş* (553). Kısaltılmış küfür canlı; cümle sonunda bir tür noktalama gibi duruyor. 2018 lise verisindeki (K13) *q* ve *w* yazımları ile dua kısaltmaları da seyrek: *qanqa* 8, *ewet* 9, *aeo* 6, *sçs* 3, *bb* 60 kez (Ö1).

**Açılış ve kapanış.** Öğrenci mesajlarının çoğu hitapla başlayıp iyi dilekle bitiyor (K16). Konuşmada kapanış *hadi* ile: "Hadi görüşürüz", "Hadi kapatıyorum" (K1).

**Emoji yerine geçen sözcükler.** Sistemli çalışma **bulunamadı**. Yazışmada görülen: tek sözcüklük tepki mesajları (*üzdü, oha, yaaa, yok artık, hem de nasıl*), harf uzatma ve rastgele harfle gülme (Ö1).

**Sesli mesaj dili.** Türkçe araştırma **bulunamadı**. Tek sayı şirket beyanı: WhatsApp'ta günde 7 milyar sesli mesaj (dünya geneli, bağımsız doğrulama yok).

## 1f. Güncel argo: hangisi kalıcı, hangisi geçici

Elimde üç zaman noktası var: yetişkin konuşma derlemi (STD), 2019–2021'de kaydedilmiş gençlik derlemi (K6) ve güncel yazışma (Ö1; tarih aralığı veri kartında yazmıyor). Bir de haber listeleri var (K20, K21, K22). Bir sözcük hem derlemde hem yazışmada geçiyorsa "yerleşmiş", yalnız haber listesinde varsa "liste sözcüğü" dedim. Uyarı: Bluesky kitlesi genç değilse, gençler arasında yaşayan bazı sözcükler burada az görünür.

**Yerleşmiş (derlemde ya da yazışmada yüksek)**

| Sözcük | Kanıt |
|---|---|
| aynen | Gençlerde 1.950/M, 80 konuşmacı kullanıyor (K6); yazışmada 1.692 mesaj |
| kanka | Gençlik derleminin birinci hitabı (680) (K6); yazışmada 513 mesaj |
| abi, lan, oğlum | K6; yazışmada *abi* 1.363/M |
| baya, aşırı, cidden, harbi | Gençlik derleminde ayırt edici pekiştiriciler (K6); yazışmada *aşırı* 1.752, *cidden* 1.378, *harbi* 448 mesaj |
| bi tık | Gençlik derleminde 26 (K6); yazışmada 329 mesaj |
| oha | K6'da 74; yazışmada 733 mesaj |
| kral | 969 mesaj (gerçek anlamı da içinde); *kraliçe* 256 |
| efsane | 484 mesaj |
| flört, date | 684 ve 419 mesaj |
| darlamak, darlanmak | 356 mesaj |
| trip, trip atmak | 159 ve 75 mesaj |
| takılmak | 520 mesaj |
| stalklamak | 2018 lise verisinde var (K13); yazışmada 135 mesaj |
| toksik | 129 mesaj |
| ghostlamak | 120 mesaj; akademik yazına girmiş (K34, K35) |
| story, DM, engellemek, bloklamak, sessize almak, takipten çıkmak | 251 / 1.313 / 771 / 1.415 / 182 / 173 mesaj |
| random, vibe, manifestlemek | 300 / 168 / 141 mesaj |
| bro | Gençlik derleminde 38 (K6); yazışmada 300 mesaj |
| eyvallah, helal, hayırdır, sıkıntı yok | 540 / 610 / 327 / 243 mesaj |

**Orta (var ama seyrek)**

*tatlış* 74, *crush* 63, *görüldü* 62, *boomer* 59, *slay* 57, *kafam güzel* 53, *ayar olmak / ayar vermek* 65, *cringe* 32, *mood* 28, *love bombing* 27, *gaslighting* 20, *red flag* 17 mesaj (Ö1).

**Liste sözcüğü (haberde var, yazışmada yok denecek kadar az)**

*rizz, salty, simp, no cap, green flag* 0; *flex* 1; *lowkey, breadcrumbing, situationship* 2; *delulu* 5; *GOAT, benching* 6; *pick me, shiplemek* 7 mesaj (Ö1). Bu sözcükler K20, K21 ve K22 listelerinde "Z kuşağı dili" olarak geçiyor.

**Akademik gözlemler**

- 100 lise öğrencisinden 50 yeni sözcük derlenmiş; %86'sı TDK sözlüğünde yok, %53,4'ü doğrudan İngilizce (K18).
- Y ve Z kuşağı daha çok yabancı sözcük kullanıyor (K19; 30 kişilik küçük örneklem).
- Gençlik derleminde yetişkin derlemine göre ayırt edici sözcükler: *aşırı, bayağı, cidden, gerçekten, full; aynen, oha, of, okey; aga, bro, kanka, la, lan, oğlum* (K6).

**Sonuç.** İlişki kavramlarının İngilizce adları (*situationship, breadcrumbing, benching*) Türkçe yazışmada tutunmamış. Aynı durumlar Türkçe fiillerle anlatılıyor: *yazmadı, cevap vermedi, engelledi, takıldık, görüldü attı*. *Cevap verme‑* 275 mesajda geçiyor (Ö1).

---

# BÖLÜM 2 — İnsanlar NE konuşuyor

## 2.1 Gençler arkadaşlarıyla ne konuşuyor (gerçek konuşma kaydı)

Gençlik derleminde (14–18 yaş; 660 konu geçişi, 47 alt konu) konu dağılımı (K6):

| Ana konu | Sayı | Öne çıkan alt konular |
|---|---|---|
| Eğlence | 151 | sosyal medya 37, dizi-program 33, ünlüler 28, müzik 15, oyun 14 |
| Sosyal ve duygusal bağlar | 133 | arkadaşlar 38, öğretmenler 26, aile 24, sevgili 18, hoşlandığı kişi 12, evcil hayvan 10 |
| Eğitim | 111 | ders çalışma 28, üniversite sınavı 23, sınavlar 18 |
| Hayat | 65 | gelecek 30, geçmiş 21, günlük rutin 14 |
| Sağlık | 58 | COVID 32, ruh sağlığı 4, stres 3 |
| Yerler | 34 | yaşadığı yer 21, yurt dışı 8 |
| Eşya | 29 | kıyafet 16, elektronik 13 |
| Yemek / beden algısı / siyaset-haber | 25 / 24 / 17 | — |

Not: bu derlem 14–18 yaş. 18–30 yaş için aynı türden bir konuşma derlemi **bulunamadı**. Sevgili ve hoşlanılan kişi toplam 30 konu geçişi; arkadaş, aile ve öğretmen toplam 88.

## 2.2 Dertler: anketler ne diyor

**Para ve iş**

- Genç işsizliği %15,3; kadınlarda %22,1. Ne eğitimde ne işte olanlar %23,3; kadınlarda %30,9 (K27).
- İş bulmak zor diyen %72. Engeller: iş yok %38, tanıdık yok %33, ücret düşük %29 (K29).
- İş bulmada en önemli etken "güçlü kişilerle bağlantı" diyen %58 (K32).
- Geliri harcamasını karşılamayan %49. Kredi kartı borcu olan %35, tüketici kredisi %19, arkadaşa borçlu %19 (K29).
- Kişisel gelirin ortancası 10.001–30.000 TL; gençlerin "gerekli" dediği 30.001–50.000 TL (K29).
- Parasız kalıp muhtaç olmaktan korkan: on gençten sekizi (K33).

**Gelecek ve ruh hâli**

- Hayatından memnun %54 (2017'de %71); gelecekten umutlu %45 (2017'de %67) (K29).
- Gelecek kaygısı yüksek ya da çok yüksek %58,1; birinci kaygı ekonomi %52,2 (K30).
- "Mutsuzum" ya da "çok mutsuzum" diyen 2015'te %9, 2025'te %22 (K33).
- 18–24 yaşta mutlu olduğunu söyleyen %54,4. Mutluluk kaynağı: sağlık %38,8, başarı %22,8, para %16,6. Erkeklerde para %24,2; kadınlarda sevgi %20,1 (K27).
- "Çok" korkulanlar: çok fazla göçmen ve mülteci %68,5, terör %62, iklim %61,9, işsiz kalmak %61,6, ağır hastalık %60,8 (K32).

**Ev ve aile**

- Annesiyle yaşayan %60,2, babasıyla %54,4; yalnız yaşayan %6,8. Yalnız yaşamak isteyip yaşayamayan %28,1 (K32).
- Kadınların %26'sı "ev genci", erkeklerin %6'sı. Temel gelir kaynağı hâlâ aile (K29).
- Gençlerin önemli bulduğu şeyler: başarılı kariyer %72,2, bağımsız olmak %71,4, iyi görünmek %64,4, zenginleşmek %55,1, çocuk sahibi olmak %44,0, evlenmek %40,5 (K32).

**Gitmek**

- Yurt dışına yerleşmek isteyen %28 (2023'te %43); bunların %35'i gidebileceğine inanmıyor; ilk tercih Almanya (K29).
- Altı aydan uzun süre başka ülkeye taşınmak isteyen %34 (K32).
- İmkânı olsa başka ülkede yaşamak isteyen %63 (KAS 2023, 18–25 yaş; [2.el], K32'nin aktarımı).
- Pasaportu olan %16. On gençten sekizi tatilde hiç yurt dışına çıkmamış (K33).
- Yabancı dilde kendini yeterli gören %16 (K29).

**Ekran**

- Sosyal medya kullanan %98: WhatsApp %94, Instagram %92, YouTube %84, X %56, TikTok %47 (K33; 17–25 yaş).
- Boş zamanda sosyal medya %68,3; günde üç saat ve üzeri internet %67,5 (K30).
- Üretken yapay zekâ kullanan %39,4 (16–24 yaş) (K27).

Yöntem uyarısı: K29 yüz yüze ve olasılıklı (1.403 kişi, 18–29 yaş). K30 ve K32 çevrimiçi panel, kotalı (1.932 ve 1.233 kişi). K33'ü ikincil özetten aldım.

## 2.3 İlişkiler

**Evlilik: istiyor ama emin değil**

- 15–24 yaşta hiç evlenmemiş erkek %96,8, kadın %88,9 (K27).
- İlk evlenme yaşı erkekte 28,5, kadında 26,0. 2025'te 552.237 evlenme, 193.793 boşanma; boşanmaların %34,0'ı ilk beş yılda (K28).
- 17–25 yaşta bekâr oranı 2015'te %81, 2025'te %90 (K33).
- Evliliği önemli bulan %83,2. Kesin planlayan %37,6; **düşünen ama emin olmayan %47,8**; düşünmeyen %14,6 (K30; 18–35 yaş, evli olmayanlar).
- Evlenmemiş olma nedeni: doğru kişiyi bulamamak %71,4 (K30).
- **Ekonomi kararı etkiliyor diyen %89,4.** Engeller: düğün masrafı ve gelir %52,8, kira ve ev fiyatı %51,6, toplumsal beklenti %35,4, ailenin karışması %25,5. Erkeklerde düğün %66,2, konut %64,9 (K30).
- Evlilik konusunda toplumsal baskı hisseden %73,9 (K30).
- Eş seçiminde önemli: eğitim %56,5, aile onayı %50, din %44,3, ekonomik durum %43,7 (K32).
- Bakanlık araştırmasına göre gençlerin yaklaşık %40'ı evliliğe sıcak bakmıyor (K31; haber aktarımı).

**Ghosting ve yazışmayı kesmek**

- 18–30 yaş 225 üniversitelinin %40,9'u ghosting, %42,7'si sevgi bombardımanı yaşadığını söylüyor (K34).
- Nitel çalışmada (30 kişi) ghosting "aldatılmak gibi" anlatılıyor; "ghostlanma kaygısı" ve duvar örme davranışı çıkıyor (K35).
- Yazışmada sözcük düzeyi: *engelle‑* 771, *blok* 1.415, *sessize al‑* 182, *takipten çık‑* 173, *ghost‑* 120, *görüldü* 62, *mavi tik* 44 mesaj (Ö1). Bluesky'da "engellemek" platformun kendi işlevi için de kullanılıyor; hepsi ilişki bağlamı değil.

**Flört uygulamaları**

- Tinder toplumda "takılma uygulaması" olarak damgalı; kadınlar "o tarz kadın" muamelesinden, erkekler görünürlük sorunundan söz ediyor (K36; nitel).
- Kullanıcılar eşleştikleri kişinin gerçekliğinden şüphe edip doğrulama testleri yapıyor (K37; 8 kişi, nitel).
- Yazışmada: *tinder / bumble* 125, *eşleş‑* 78 mesaj (Ö1).
- Türkiye'de flört uygulaması kullanım oranı **bulunamadı**.

**Adı konmamış ilişki.** *Situationship* üzerine Türkçe akademik çalışma **bulunamadı**; yalnız haber sözlüğünde var (K22). Sözcük yazışmada 2 kez geçiyor; aynı alan *flört* (684) ve *takılmak* (520) ile konuşuluyor (Ö1).

**Hikâye izleme, eski sevgiliyi sessize alma.** Türkçe nicel çalışma **bulunamadı**. Yazışmada *story* 251, *eski sevgili* 216, *ex* 155, *stalk‑* 135 mesaj (Ö1).

**Ayrılık.** Evli olmayan gençlerde ayrılık sıklığı üzerine veri **bulunamadı**. Yazışmada *ayrıl‑* 725, *aldat‑* 272, *unut‑* 3.394 mesaj (Ö1; *unut‑* her bağlamı içeriyor).

## 2.4 Yazışmada hangi konu ne kadar geçiyor (Ö1)

Sözcük köklerinin milyon sözcükteki sıklığı:

| Konu | /M |
|---|---|
| iş | 2.956 |
| uyku, uyumak | 1.619 |
| aşk | 1.081 |
| para | 1.015 |
| kahve | 910 |
| kedi | 570 |
| sevgili | 550 |
| engellemek | 532 |
| çay | 476 |
| evlenmek, evlilik | 440 |
| sıkılmak | 378 |
| sigara | 371 |
| özlemek | 345 |
| ayrılmak | 166 |
| yorgun | 158 |
| terapi | 120 |
| kira | 99 |
| maaş | 91 |
| yurt dışı | 77 |
| kaygı, anksiyete | 74 |
| sınav | 65 |

Mesaj sayısıyla bazı ek konular: *annem* 769, *babam* 547, *terapi / psikolog* 594, *kredi kartı / borç* 581, *mesai* 543, *patron / müdür* 536, *pazartesi* 572, *cuma* 685, *hafta sonu* 588, *depresyon* 385, *yapay zekâ* 313, *istifa* 182 (Ö1).

Uyarı: *iş* çok anlamlı bir sözcük ("bu iş", "işim var"). Sıralama kabaca yön gösterir.

## 2.5 "Herkesin dilinde ama şarkıya girmemiş" konular

Şarkılarda hangi konunun ne kadar işlendiğini ölçen bir kaynak **bulunamadı**; görev gereği şarkı sözü de taramadım. Aşağıdaki liste yalnızca "gündelik konuşmada ve anketlerde yüksek çıkan" konulardır. Şarkılarda bulunup bulunmadıkları ayrıca doğrulanmalı; bu kısım benim çıkarımım.

1. **Evlenmeyi isteyip emin olamamak.** %47,8 "düşünüyorum ama emin değilim" (K30).
2. **Paranın ilişkiye girmesi.** Düğün, kira, ev: %89,4 (K30).
3. **Aile evinde yaşamak, kendi evine çıkamamak.** %60,2 ve %28,1 (K32).
4. **Gitmek isteyip gidememek.** %28 istiyor, isteyenlerin %35'i inanmıyor (K29).
5. **Cevap gelmemesi.** Ghosting %40,9 (K34); gündelik sözleri *yazmadı, görüldü, engelledi*.
6. **İş bulamamak ve "tanıdık".** %72 ve %33 (K29).
7. **Yorgunluk, uyku, mesai, pazartesi.** Yazışmada *uyku* aşktan sık (Ö1).
8. **Kredi kartı borcu.** %35 (K29).
9. **"Ne zaman evleniyorsun" baskısı.** %73,9 (K30).
10. **Küçük gündelik şeyler.** Kahve, çay, kedi, sigara: her biri *özlemek*ten sık (Ö1).

---

# BÖLÜM 3 — Açık veri kümeleri

Her Hugging Face kümesini `https://huggingface.co/api/datasets/<ad>` adresinden denetledim; hepsi var ve özel değil. Erişim onayı isteyenleri tabloda belirttim. Dosya boyutlarını ve OPUS adreslerini ayrıca sınadım. "Gerçek konuşma" sütunu benim değerlendirmem.

## 3.1 En işe yarar beş küme

| Sıra | Küme ve adres | Boyut | Lisans | Ne kadar gerçek konuşma |
|---|---|---|---|---|
| 1 | **Bluesky Türkçe karşılıklı yazışmalar** — https://huggingface.co/datasets/Human-Convs/Bluesky-Turkish-Multi-Turn-Conversations | 134.663 zincir, 556.825 mesaj, 4,66 M sözcük; tek dosya 26,7 MB | **Belirtilmemiş** | Yüksek. Gerçek insanların karşılıklı yazışması; kısalmalar, küfür, şaka yerinde. Yazılı; yaş bilgisi ve belge yok. İndirip ölçtüm |
| 2 | **ForumSohbetleri** — https://huggingface.co/datasets/turkish-nlp-suite/ForumSohbetleri | 2.776.571 konu, 8,14 GB | CC BY-SA 4.0 | Orta-yüksek. Forum yazışması; önizlemede "bi süredir", "geçiyodu", "gidicez". Alt kümeler: kadinlarklubu 743.613, memurlar 708.198, donanimhaber 162.525, iyinet 93.531, forumum 57.219 (aile ve evlilik bölümleri var). Uzun, anlatı ağırlıklı |
| 3 | **YODAS Türkçe** — https://huggingface.co/datasets/espnet/yodas (şimdi `espnet/yodas1.1` adına yönleniyor) | Yalnız metin: `tr000` 64 dosya 52,4 MB (elle girilmiş altyazı), `tr100` 430 dosya 331,7 MB (otomatik altyazı). Ses: 58 GB ve 385 GB | CC BY 4.0 | Orta. Gerçek konuşma ama yazımı düzeltilmiş: dolgu sözcükler duruyor (*yani* ≈6.000–6.800/M), ses düşmeleri yok. İçerik karışık; otomatik altyazıda hatalı satırlar çok |
| 4 | **OffensEval 2020 Türkçe** — https://huggingface.co/datasets/coltekin/offenseval2020_tr | 31.756 + 3.528 tweet | CC BY 2.0 | Orta-yüksek. Gerçek tweetler. Tek tek mesaj, karşılıklı değil. Betikle yüklenen küme, önizleme yok; içeriği açıp bakmadım |
| 5 | **Türkçe YouTube yorumları** — https://huggingface.co/datasets/yusiqo/Turkish-Youtube-Comments | 8.912 yorum-yanıt çifti | MIT | Orta. Gerçek ve gayriresmî; teknoloji kanallarından, konu dar |

Dosya adresleri:

- Bluesky: `https://huggingface.co/datasets/Human-Convs/Bluesky-Turkish-Multi-Turn-Conversations/resolve/main/bluesky_tur_conversations_v2.parquet`
- YODAS metin: `https://huggingface.co/datasets/espnet/yodas/resolve/main/data/tr000/text/00000000.txt` (00000000–00000063)

Lisans notu: birinci sıradaki kümenin lisansı yok. İnceleme ve sayım için kullanılabilir; içeriğini yeniden yayımlamak için uygun değil.

## 3.2 Karşıt örnek: "nasıl konuşulmaz" verisi

**OPUS OpenSubtitles Türkçe.** Büyük ama çeviri. Bölüm 1d'deki karşılaştırma bu veriyle yapıldı; "çeviri kokusu" sözlüğü çıkarmak için değerli, konuşma örneği olarak yanıltıcı.

| Dosya | Boyut |
|---|---|
| https://object.pouta.csc.fi/OPUS-OpenSubtitles/v2018/freq/tr.freq.gz (sıklık listesi) | 11,9 MB |
| https://object.pouta.csc.fi/OPUS-OpenSubtitles/v2018/mono/tr.txt.gz | 1,59 GB |
| https://object.pouta.csc.fi/OPUS-OpenSubtitles/v2024/mono/tr.txt.gz | 2,30 GB |
| https://object.pouta.csc.fi/OPUS-TED2020/v1/mono/tr.txt.gz (çeviri konferans konuşması) | 13,4 MB |
| https://object.pouta.csc.fi/OPUS-QED/v2.0a/mono/tr.txt.gz (çeviri eğitim videosu) | 16,3 MB |

Hugging Face kopyaları: `Helsinki-NLP/OpenSubtitles2024` (ODC-BY, erişim için onay kutusu var), `alamios/OpenSubtitles-v2024` ve `alamios/OpenSubtitles-v2018` (lisans belirtilmemiş).

## 3.3 Diğer kümeler

| Küme (huggingface.co/datasets/…) | Boyut | Lisans | Değerlendirme |
|---|---|---|---|
| yt-data-1/Turkish-Podcast-Merge | 626.176 bölüt, 218 GB (ses içinde) | Belirtilmemiş | Gerçek konuşma, yazımı düzeltilmiş, tek kişilik anlatım ağırlıklı. Metni almak için sesi de indirmek gerekiyor |
| Aynursusuz/Turkish-Podcast-Merge-v1 | 162 parquet dosyası | — | Aynı tür |
| Toygar/turkish-offensive-language-detection | csv | CC BY 2.0 | Tweet; saldırgan dil etiketi |
| ctoraman/large-scale-hate-speech-turkish-v2 | tsv | CC BY-NC-SA 4.0 | Tweet; ticari kullanım yok |
| anilguven/turkish_tweet_emotion_dataset | 1–10 bin | Belirtilmemiş | Duygu etiketli tweet |
| yankihue/tweets-turkish | 11.108 | Belirtilmemiş | Haber ve siyaset ağırlıklı, yazı diline yakın |
| ozertuu/eksiSozlukScrapy | csv | Apache-2.0 | Ekşi Sözlük girdileri; yazı ile konuşma arası, tek kişilik |
| sinxcosx11/eksi | json | OpenRAIL | Aynı tür |
| turkish-nlp-suite/BuyukSinema | 87 bin film yorumu | CC BY-SA | Yorum dili, karşılıklı değil |
| yagmurtuncer/turkish-text-normalization | 10–100 bin | CC BY 4.0, **elle onaylı erişim** | Gayriresmî-düzeltilmiş cümle çiftleri; tam aranan şey ama başvuru gerekiyor |
| issai/Turkish_Speech_Corpus | 218 saat | MIT | Okuma konuşması; doğal değil |
| mozilla-foundation/common_voice_17_0, google/fleurs | — | — | Okunan cümleler; doğal değil |
| TFLai/Turkish-Dialog-Dataset | txt | MIT | Kaynağı belirsiz; içeriğini doğrulamadım |
| 3nesdeniz/turkish-daily-dialogues-5k | 5 bin | CC BY 4.0 | Büyük olasılıkla yapay üretim; kullanmayın |
| SpeechDataAI/turkish-conversational-speech | yalnız tanıtım dosyası | "other" | Ticari ürün örneği |
| kerem0comert/eksisozluk | boş | — | Kullanılamaz |

**Kaggle** (liste arayüzünden baktım; indirmek hesap gerektiriyor, indirmeyi denemedim):

| Küme (kaggle.com/datasets/…) | Boyut | Lisans |
|---|---|---|
| talharzgarakku/turkish-dialog-dataset | 9,2 MB | CC0; içeriği doğrulamadım |
| toygarr/turkish-offensive-language-detection | 3,3 MB | CC BY-SA 4.0 |
| gittimemurlukk/youtube-trke-yorumlar-yagmura-youtube-comments | 1,8 MB | Belirtilmemiş |
| kbulutozler/5k-turkish-tweets-with-incivil-content | 0,4 MB | Belirtilmemiş |
| anills/turkish-call-center-conversations | 0,4 MB | Açıklamada |
| anil1055/turkish-tweet-dataset | 0,2 MB | Özgün yazarlara ait |

**Açık olmayanlar**

- ODTÜ Sözlü Türkçe Derlemi (std.metu.edu.tr): başvuruyla; yalnız tanıtım sürümü.
- Türkçe Ulusal Derlemi sözlü bölümü: web arayüzünden sorgu; indirilemiyor.
- CoTY gençlik derlemi: yalnız tez; veri paylaşılmamış (K6).

GitHub depo araması sonuç döndürmedi; GitHub'daki kümeleri doğrulayamadım.

## 3.4 Veriyle ne yapılabilir

- Bir söz taslağındaki sözcükleri Bluesky ve OPUS sıklıklarıyla karşılaştırmak: OPUS'ta kat kat sık olan sözcükler çeviri kokusu taşır. İki sayım betiği hazır (Ek-1).
- ForumSohbetleri'nin `kadinlarklubu` ve `forumum` alt kümelerinden ilişki ve evlilik konularını süzüp insanların dertlerini kendi cümleleriyle okumak. Bunu yapmadım.

---

# Bulunamayanlar

| Aranan | Durum |
|---|---|
| Konuşmada devrik cümle oranını veren güncel Türkçe derlem çalışması | Bulunamadı. Tek sayı 1982 tarihli ve ikinci elden (K8); K1 yalnız "çok sık" diyor |
| Konuşmada özne düşme oranı | Bulunamadı; yalnız yazılı derlem hesabı var (K8) |
| Yarım cümle ve kendini düzeltme sıklığı | Bulunamadı |
| "‑ler düşmesi" için sayı | Bulunamadı |
| STD'nin tamamı için dolgu sözcük sıklık listesi | Bulunamadı; tek tek sözcük çalışmaları var (K2, K4, K5) |
| *Neyse* üzerine söylem çalışması | Bulunamadı |
| Mesajda nokta ve "tamam." algısı üzerine Türkçe çalışma | Bulunamadı; yalnız İngilizce çalışmanın haberi (K26) |
| Sesli mesaj dili üzerine Türkçe araştırma | Bulunamadı |
| Emoji yerine geçen sözcükler üzerine çalışma | Bulunamadı |
| Hikâye izleme, eski sevgiliyi engelleme üzerine nicel Türkçe çalışma | Bulunamadı |
| Türkiye'de flört uygulaması kullanım oranı | Bulunamadı |
| *Situationship* üzerine Türkçe akademik çalışma | Bulunamadı |
| 18–30 yaş için doğal konuşma derlemi ve konu dağılımı | Bulunamadı; CoTY 14–18 yaş |
| KONDA'nın 2024–2025 gençlik verisinde aşk ve ilişki | Bulunamadı; KONDA verisine yalnız TOG özeti üzerinden ulaştım (K33) |
| KAS Türkiye Gençlik Araştırması 2025 | Bulunamadı; 2023 sayısı ikinci elden |
| Sosyal medyada gençlerin en çok konuştuğu konuları ölçen araştırma | Bulunamadı |
| Hangi konuların şarkılara girmediği | Kaynak yok; 2.5'teki liste çıkarım |

**Erişilemeyenler**

- `acikbilim.yok.gov.tr` bu oturumun ağ izinlerinde yok. "Türkçede günlük konuşma bağlamında kullanım sıklığı yüksek söylem belirleyicilerinin işlev ve konum özellikleri" başlıklı tez bu yüzden açılamadı; adresin ağ ayarlarında izinli hâle getirilmesi gerekiyor. Bu tez 1c için en doğrudan kaynak olabilir.
- Kawaguchi'nin *yani* çalışması (tufs.ac.jp) ve Aydınlık'taki köşe yazısı 403 verdi.
- KONDA'nın ve İstanbul Planlama Ajansı'nın gençlik raporlarının PDF'leri indirilemedi (sayfa döndü).

---

# Kaynakça

**Konuşma dili ve derlem çalışmaları**

- **K1** Akın, L. (2015). Konuşma dili grameri ve sözlü derlemlerden yararlanarak konuşma dili özelliklerinin tespiti. *Türkiyat Mecmuası* 25. https://dergipark.org.tr/en/download/article-file/173136 [A]
- **K2** Erdoğan, Y. (2013). Interactional functions of şey in Turkish: Evidence from Spoken Turkish Corpus. *Dil ve Edebiyat Dergisi* 10(2), 33–52. https://dergipark.org.tr/tr/download/article-file/182659 [A]
- **K3** Yılmaz, E. (2004). *A pragmatic analysis of Turkish discourse particles: yani, işte and şey*. Doktora tezi, ODTÜ. https://open.metu.edu.tr/bitstream/handle/11511/14097/index.pdf [A]
- **K4** Altunay, S. ve Aksan, Y. (2018). *Yok* ve *hayır* üzerine STD çalışması. *Mersin Üniversitesi Dil ve Edebiyat Dergisi* 15(2), 23–43. https://dergipark.org.tr/en/download/article-file/603099 [A]
- **K5** Özcan, G. ve Aksan, Y. (2017). *Evet* üzerine STD çalışması. *Mersin Üniversitesi Dil ve Edebiyat Dergisi* 14(2), 15–35. https://dergipark.org.tr/en/download/article-file/391906 [A; ayrıntısına girmedim]
- **K6** Efeoğlu-Özcan, E. (2022). *The Corpus of Turkish Youth Language (CoTY)*. Doktora tezi, ODTÜ. https://open.metu.edu.tr/bitstream/handle/11511/99431/Efeoglu-Ozcan_2022.pdf [A]
- **K7** Efeoğlu-Özcan, E. ve Işık-Güler, H. (2024). Derlem dilbilim ile gençlik diline bakış. *Dil Dergisi* 175(2), 92–115. https://dergipark.org.tr/en/download/article-file/4209543 [A; özet]
- **K8** Türk, U. vd. Resources for Turkish dependency parsing: Introducing the BOUN Treebank and the BoAT annotation tool. arXiv:2002.10416. https://arxiv.org/abs/2002.10416 [A]. Slobin ve Bever (1982) sayıları bu makalenin aktarımından.
- **K9** Köse (2021). Devrik cümle üzerine. https://dergipark.org.tr/en/download/article-file/2063755 [A; özet]
- **K10** Tekin, N. M. ve Öztürk, B. (2022). Türkçenin yabancı dil olarak öğretiminde devrik cümle yapısı. *RumeliDE* 27, 1–12. https://dergipark.org.tr/en/download/article-file/2376822 [A; özet]
- **K11** Dursunoğlu, H. (2006). Türkiye Türkçesinde konuşma dili ile yazı dili arasındaki ilişki. *A.Ü. Türkiyat Araştırmaları Enstitüsü Dergisi* 30, 1–21. https://dergipark.org.tr/en/download/article-file/32971 [A; özet]

**Mesajlaşma ve sosyal medya dili**

- **K12** Sır Dündar ve Varol Öcal (2026). Dijital iletişimde ses olaylarının yazımsal temsili ve yeni bir terminoloji önerisi. *DADA* 2, 588–607. https://dergipark.org.tr/tr/download/article-file/6269638 [A]
- **K13** Hithit, M. (2020). Teknolojinin gideri: Sanalizasyon! *AHBV Edebiyat Fakültesi Dergisi* (2), 57–73. https://dergipark.org.tr/en/download/article-file/1177276 [A]
- **K14** Tanrıkulu (2017). Türkçe öğretmeni adaylarının WhatsApp yazışmalarında yazım ve noktalama. https://dergipark.org.tr/tr/download/article-file/3675186 [A; özet]
- **K15** Pınar ve Pınar (2019), emoji kullanımı: https://dergipark.org.tr/en/download/article-file/1958359 ; (2017) *İdil*: https://www.idildergisi.com/makale/pdf/1511808478.pdf [A; özet]
- **K16** Maden (2019). Öğrenci mesajlarında açılış ve kapanış. https://dergipark.org.tr/en/download/article-file/834066 [A; özet]
- **K17** Ermağan (2022). Mesaj dili kısaltmaları. https://dergipark.org.tr/tr/download/article-file/2040293 [A; özet]
- **K26** Birgün. WhatsApp'ta nokta işareti kullanmak kabalık mı? https://www.birgun.net/haber/whatsapp-ta-nokta-isareti-kullanmak-kabalik-mi-263693 [C]

**Argo ve kuşak dili**

- **K18** Şafak ve Bilginsoy (2019). *RumeliDE* Ö5, 125–136. https://dergipark.org.tr/en/download/article-file/786313 [A]
- **K19** Toksöz ve Toksöz (2024). *Kültür Araştırmaları Dergisi* 21, 167–184. https://dergipark.org.tr/en/download/article-file/3764219 [A]
- **K20** Habertürk, 27.06.2024. https://www.haberturk.com/z-kusagi-dili-ve-edebiyati-na-giris-z-kusaginin-cok-sik-kullandigi-kelimeler-3697865 [C]
- **K21** CNN Türk, 10.07.2025. https://www.cnnturk.com/yasam/galeri/z-kusagini-anlama-rehberi-en-cok-kullandiklari-20-jargon-gencler-anlatamamaktan-ebeveynler-anlamamaktan-dertli-2307952 [C]
- **K22** Habertürk, 07.07.2026. https://www.haberturk.com/eskiden-ayrilik-vardi-simdi-ghosting-var-z-kusaginin-ask-dilinin-sifresini-cozuyoruz-iste-gunumuz-iliski-sozlugu-3894717 [C]

**Duygu ve dolaylılık**

- **K23** Koca Helvacı (2024). *Dil Araştırmaları* 34, 249–266. https://dergipark.org.tr/tr/download/article-file/3451775 [A]
- **K24** Erdoğan, E. (2022). *Dil Araştırmaları* 31, 77–91. https://dergipark.org.tr/en/download/article-file/2601730 [A]
- **K25** Koçyiğit (2019). Küsmek üzerine yüksek lisans tezi, Boğaziçi Üniversitesi. https://digitalarchive.library.bogazici.edu.tr/bitstreams/2a278595-00d8-4557-91c6-95ad41cdaeec/download [2.el]

**Gençlik anketleri ve istatistik**

- **K27** TÜİK, İstatistiklerle Gençlik 2025 (14 Mayıs 2026). Aktaran: https://www.alomaliye.com/?p=184757 [B]
- **K28** TÜİK, Evlenme ve Boşanma İstatistikleri 2025 (24 Şubat 2026). Aktaran: https://www.alomaliye.com/?p=180065 [B]
- **K29** Habitat Derneği ve Infakto, Türkiye'de Gençlerin İyi Olma Hali 6 (saha 9–24 Ekim 2025; 1.403 kişi; 18–29 yaş; yüz yüze). https://habitatdernegi.org/wp-content/uploads/2026/03/Turkiyede-Genclerin-Iyi-Olma-Hali-Arastirma-Raporu-6-Kisa-Rapor.pdf ; ayrıntılı: https://habitatdernegi.org/wp-content/uploads/2026/05/GIOH6_Detayli-Rapor.pdf [B]
- **K30** TÜSİAR, Türkiye Gençlik Araştırması (9 Aralık 2026; çevrimiçi, kotalı; 1.932 kişi; 18–35 yaş, evli olmayanlar). Aktaran: https://indigodergisi.com/2026/12/turkiye-genclik-arastirmasi-2026/ [B; haber aktarımı]
- **K31** Cumhuriyet, 8 Haziran 2026. https://www.cumhuriyet.com.tr/turkiye/bakanligin-arastirmalari-ekonomik-ve-sosyal-krizin-itirafi-oldu-gencler-evlenmek-istemiyor-2510191 [C]
- **K32** Lüküslü, D. ve Uzun, B. (2024). *Gençlik Araştırması Türkiye 2024*. Friedrich-Ebert-Stiftung (1.233 kişi; 14–29 yaş; çevrimiçi; 9 Şubat–25 Mart 2024). https://collections.fes.de/publikationen/ident/fes/21629 [B]
- **K33** Toplum Gönüllüleri Vakfı, Türkiye'de 100 Genç Olsaydı (KONDA verisi; 17–25 yaş). https://www.tog.org.tr/100-genc ; özetini okuduğum yer: https://raporbulteni.substack.com/p/114-tog-turkiyede-100-genc-olsayd [B; ikincil özet]

**İlişkiler**

- **K34** Duman ve Nazari (2024). *Nevşehir HBV Üniversitesi SBE Dergisi* 14(4). https://dergipark.org.tr/tr/download/article-file/4048391 [A]
- **K35** Duman (2025). *Toplumsal Politika Dergisi* 6(1), 79–105. https://dergipark.org.tr/en/download/article-file/4893175 [A]
- **K36** Cöbek, G. (2023). *Akdeniz Kadın Çalışmaları ve Toplumsal Cinsiyet Dergisi* VI(2), 331–356. https://dergipark.org.tr/en/download/article-file/3016099 [A; özet]
- **K37** Özsoy, M. ve Gençoğlu, A. (2026). *Yeni Medya* 20. https://dergipark.org.tr/tr/download/article-file/5584822 [A; özet]

**Kendi ölçümlerim**

- **Ö1** Bluesky Türkçe yazışmaları (3.1'deki birinci küme).
- **Ö2** OPUS OpenSubtitles v2018 Türkçe sıklık listesi (3.2).
- **Ö3** YODAS `tr000` ve `tr100` kümelerinin ilk metin dosyaları (3.1'deki üçüncü küme).

---

# Ek-1 — Ölçüm yöntemi ve dosyalar

- Sayımlar küçük harfe çevrilmiş metinde düzenli ifadelerle yapıldı. Sözcük sıklıkları 4.662.500 sözcük üzerinden milyon başına; kalıp sayımları 556.825 mesaj üzerinden "kaç mesajda geçtiği" olarak verildi.
- Bilinen hatalar: *‑yon* sayımı *tansiyon, aksiyon* gibi sözcüklerle şişiyor (bu yüzden tabloda yalnız tek tek fiilleri verdim); *‑cem* içinde *düşüncem* (41), *‑acağım* içinde *bacağım* (28) var; *kral* ve *iş* gerçek anlamlarını da içeriyor.
- Devrik cümle sayımı dar bir kalıba dayanıyor; alt sınırdır.
- YODAS örneği iki dosyadan ibaret; kümenin tamamını temsil etmez.

Ham veri, sayım betikleri ve sayım çıktıları depoda değil (indirilen kümelerin bir kısmının lisansı yeniden yayımlamaya uygun değil); yalnız toplu sayılar burada.
