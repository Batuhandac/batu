# Özgünlük: çalıntı olmaması için ne yaptık, ne yapacağız

**Kural:** Başkasının sözü, melodisi, kaydı ya da sample'ı izinsiz kullanılmaz. Benzerlik bir kere çıkarsa şarkı kaldırılır ve isim yanar.

## 1. Sözler: yapılan kontrol (16 Aralık 2026)

Her ayırt edici satırı tırnak içinde internette arattım.

| Satır | Sonuç | Karar |
|---|---|---|
| "Ağlaya ağlaya dans ediyorum" | Bu satırla eşleşen şarkı yok. Ancak Tekir'in "Ağlaya Ağlaya" adlı şarkısı Spotify Türkiye'de 29. sıraya kadar çıkmış, yaklaşık 38 milyon dinlenmesi var ([kworb](https://kworb.net/spotify/track/6TnN1PLNMaIBvnUB8mdVT1.html)). | Satır kalıyor ("ağlaya ağlaya" herkesin kullandığı bir deyim). **Başlık değişti**, çünkü eski başlıkla aramada onun gölgesinde kalırdık. |
| "Bu pistte herkesin bir gideni var" / "Herkesin bir gideni var" | Eşleşen şarkı ya da söz yok. En yakın örnek Adamlar'ın "Sarılırım Birine" şarkısında geçen farklı bir satır ([last.fm](https://www.last.fm/zh/music/Adamlar/_/Sar%C4%B1l%C4%B1r%C4%B1m+Birine/+lyrics)). | **Yeni başlık bu oldu.** |
| "Gönül bu, söz dinlemez ki" | Azure Wrath'ın "Gönül" şarkısında geçiyor ([lyricsraag](https://lyricsraag.com/gonul-azure-wrath-translation/)). | **Çıkarıldı.** Yerine "Parmaklarım unutmaz ki" geldi. |
| "Bu şehir sensiz uyumuyor" | Birebir eşleşme yok, ama "Sensiz Kalacak Bu Şehir" ve "Şehir Uyumaz" gibi şarkı adlarına çok yakın. | **Çıkarıldı.** Yerine "Işıklar sönse de bitmiyor" geldi. |
| "Gözümde yaş, elimde telefon var" / "Son görülmen gece üç kırk iki" | Eşleşme yok. | Kalıyor. |
| "Gitme demedim, diyemedim" | Eşleşme yok. | Kalıyor. |
| "Ben seni ağlaya ağlaya sevdim" | Birebir eşleşme yok. | Kalıyor. |

Sınırı da açıkça yazayım: Bu arama, internette metni bulunan şarkıları kapsıyor. Sözleri hiçbir yerde yayınlanmamış şarkıları yakalayamaz. Yayından önce son haliyle bir kez daha aratacağız.

## 2. Melodi

- **Rehber melodi sıfırdan yazıldı.** Hiçbir şarkıdan alınmadı ya da uyarlanmadı.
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
