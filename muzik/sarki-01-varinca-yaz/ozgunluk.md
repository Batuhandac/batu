# Özgünlük: çalıntı olmaması için ne yaptık, ne yapacağız

**Kural:** Başkasının sözü, melodisi, kaydı ya da sample'ı izinsiz kullanılmaz. Benzerlik bir kere çıkarsa şarkı kaldırılır ve isim yanar.

## 1. Sözler: yapılan kontrol

Sözler iki katmanda kontrol ediliyor:
- **Birebir arama:** Her ayırt edici satır tırnak içinde internette ve lrclib.net şarkı sözü veritabanında aranıyor.
- **Kalıp benzerliği:** Aynı cümle yapısı ve aynı anahtar kelime, şu an listede olan bir şarkıda geçiyor mu? Bunun için listedeki 28 şarkının sözleriyle karşılaştırıyoruz (`research_notes/Tek şarkı analizi/soz_zanaati.md`).

v2'de yalnızca birebir aramayı yapmıştım. Söz analizi, v2'nin hiçbir satırı kopya olmadan dört güncel hitin cümle kalıbını tekrarladığını gösterdi (Tekir, BLOK3, Poizi, Ahiyan). Bu yüzden v2'nin nakaratı ve başlığı tamamen çıktı.

### v3 "VARINCA YAZ" (16 Aralık 2026)

| Satır / ifade | Birebir arama | Listedeki 28 şarkıyla kalıp karşılaştırması | Karar |
|---|---|---|---|
| "Varınca yaz" (başlık) | Bu adla bir şarkı ya da bu sözü geçen bir şarkı yok. lrclib'de sadece "Geceye Varınca" adlı farklı şarkılar çıkıyor. | Hiçbirinde "varınca" geçmiyor. | Kalıyor |
| "Hâlâ yazmadın" / "hiç mi varmadın" / "bana mı yazmadın" | Eşleşme yok. | "yazmadın" ve "varmadın" hiçbirinde geçmiyor. | Kalıyor |
| "Taksini ben çağırdım" | Eşleşme yok. Simge'nin 2025 tarihli "Taksi" adlı bir şarkısı var ama konusu farklı, satır benzemiyor. | "taksi" hiçbirinde geçmiyor. | Kalıyor. Taksi başlığa çıkmayacak. |
| "Her yere geç kalan kız" | Eşleşme yok. | BLOK3 "Kayıp Kalp"te bir "geç kaldın" sitemi var. Bizimki ise kızın huyunu anlatan bir sıfat, kalıp farklı. | Kalıyor |
| "Bi' beni doğru bildin, o da yanlışmış" | Eşleşme yok. | Doğru/yanlış karşıtlığı yaygın (Çakal ve Tekir'de başka kalıplarla geçiyor). "X'i doğru bildin, o da yanlışmış" kalıbı yok. | Kalıyor. Yayın öncesi tekrar bakılacak. |
| "Plakasını ezberledim" / "Mekân kapanana kadar" | Eşleşme yok. | Yok. | Kalıyor |
| "Beyefendilik işte" | Eşleşme yok. | Çakal "Gözler"de "kibar" kelimesi geçiyor. Bu yüzden "kibar olcam derken" taslağı **"beyefendilik"** ile değiştirildi. | Değiştirildi |
| "Gitme demedim, diyemedim" (v2'den kalan) | Eşleşme yok. | BLOK3 "KUSURA BAKMA"nın nakaratı da bir şeyi söyleyememek üzerine. Bizde bu satır sadece köprüde, nakaratta değil. | Kalıyor |

Sınırı da açıkça yazayım: Bu arama, internette metni bulunan şarkıları kapsıyor. Sözleri hiçbir yerde yayınlanmamış şarkıları yakalayamaz. Sözler senin hikâyenle değiştikçe kontrolü tekrarlayacağız, yayından önce de son haliyle bir kez daha.

### v2'de çıkanlar (kayıt için)

- **"Gönül bu, söz dinlemez ki":** Azure Wrath'ın "Gönül" şarkısında geçiyordu ([lyricsraag](https://lyricsraag.com/gonul-azure-wrath-translation/)).
- **Başlık "Ağlaya Ağlaya Dans":** Tekir'in "Ağlaya Ağlaya" şarkısı var, Spotify Türkiye'de en iyi 29. sıra ([kworb](https://kworb.net/spotify/track/6TnN1PLNMaIBvnUB8mdVT1.html)).

## 2. Melodi

- **Rehber melodi sıfırdan yazıldı.** Hiçbir şarkıdan alınmadı ya da uyarlanmadı. v3'ün melodisi de yeni sözler için baştan yazıldı (`araclar/sarki01.py`).
- **Herkese açık yapı taşları kullanıldı.** Hicaz makamı, Re minör ve Dm–C–B♭–A akor dizisi (Endülüs kadansı) yüzyıllardır binlerce şarkıda geçiyor. Bunlar kimsenin malı değil ve tek başlarına telif konusu olmaz. Telif, ayırt edici melodi ile ritmin birleşimini korur.
- **Basit bir melodi, tesadüfen var olan bir şarkıya benzeyebilir.** Bunu yakalamak için yayından önce iki test yapacağız:
  1. **Mırıldanarak arama:** Nakarat melodisini Google uygulamasının "mırıldanarak ara" özelliğine (Google Hum to Search) ve SoundHound'a mırıldan. Bilinen bir şarkıyla yüksek güvenle eşleşirse melodiyi değiştiririz.
  2. **Kulak testi:** Arabesk ve pop dinleyen 5 kişiye nakaratı dinlet ve sor: "Bu sana hangi şarkıyı hatırlatıyor?" İki kişi aynı şarkıyı söylerse o kısmı değiştiririz.

## 3. Beat (altyapı)

- **Davullar:** Dört dörtlük kick, yarım tempo trampet ve maksum benzeri darbuka geleneksel, ortak kalıplar. Bunlar kimsenin malı değil.
- **Sesler sadece iki kaynaktan gelir:** kendi çaldığımız ya da programladığımız sesler, veya lisanslı telifsiz sample'lar (Splice gibi).
- **Yasak:**
  - YouTube'dan "type beat" indirmek
  - Başka bir şarkıdan izinsiz kesit almak
  - Lisansı belirsiz bir loop paketi kullanmak
- **Bir yapımcıdan beat alırsak yazılı sözleşme şart.** Sözleşme beatin münhasır olup olmadığını ve yapımcının payını açıkça belirtir.

## 4. Yapay zekâ çıktıları

- **Suno gibi araçlar risklidir:** Eğitildikleri şarkılara benzeyen bir şey üretebilirler. Bu yüzden Suno'nun melodisini olduğu gibi kullanmayacağız, sadece fikir alacağız. Melodiyi kendimiz söyleyip değiştireceğiz ve aynı testlerden geçireceğiz.
- **Ses taklidi yok:** Gerçek bir şarkıcının sesi klonlanmayacak.

## 5. Kayıt tutma

Bütün taslaklar, tarihli ses notları ve proje dosyaları `../yazarlik/` klasöründe saklanacak. Bir gün "bu bizim şarkımıza benziyor" diyen biri çıkarsa, şarkıyı ne zaman ve nasıl yazdığımızı belgeleyen kanıt bu olur.
