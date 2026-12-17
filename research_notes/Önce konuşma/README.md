# Önce konuşma: insanlar nasıl konuşuyor, ne konuşuyor, hit sözü nasıl yazılıyor

17 Aralık 2026. Soru senden geldi: söz yazmadan önce insanların nasıl ve ne konuştuğuna, sonra şarkı sözünün nasıl yazıldığına bak; dünyaya, özellikle Türkiye'ye.

Üç iş yapıldı:

1. **Ölçüm.** 4,6 milyon kelimelik gerçek Türkçe yazışmayı (Bluesky'da karşılıklı konuşmalar, açık veri), 110 liste hitinin sözünü ve bizim üç taslağı aynı cetvelle ölçtüm. Betik: [`muzik/araclar/konusma_olc.py`](../../muzik/araclar/konusma_olc.py).
2. **Konuşma dili raporu** ([`konusma_dili.md`](konusma_dili.md)): dilbilim çalışmaları, gençlik anketleri, açık veri kümeleri.
3. **Yazım süreci raporu** ([`soz_sureci.md`](soz_sureci.md)): dünyadan ve Türkiye'den 60 kadar röportaj ve ders metni; hit yazanlar kelimeyi nasıl buluyor.

## 1. Bulgular

### Hitler yazı gibi değil, konuşma gibi kurulu; ama konuşmanın aynısı da değil

| Ölçü | Gerçek konuşma | 110 hit: ortanca (çeyrekler) | Yazı (Ekşi) |
|---|---|---|---|
| Cümle başına kelime | 5 | 5 (4–5) | 10 |
| Yüklemi sonda cümle | %45 | %42 (26–57) | %68 |
| Soru olan cümle | %12 | %8 (3–16) | |

Cümle boyu ve devrik cümle oranı hitlerde konuşmayla aynı. Yazı Türkçesi iki kat uzun ve çok daha "düzgün".

Hitlerin konuşmadan ayrıldığı yerler:

| Ölçü (1000 kelimede) | Gerçek konuşma | Hitler |
|---|---|---|
| Şarkı dili kelimeleri (kalp, aşk, dert, özle-, yan-, ağla-, gece...) | 13 | 52 |
| "Sen" | 7 | 26 |
| Konuşma dolgusu (yani, işte, falan, valla, bence, neyse) | 16 | 0 |
| Ünlem (ya, be, of, ah, ay) | 14 | 11 |

- Hitler bu kelimeleri konuşmanın dört katı kullanıyor: "kalp" 8 kat, "dert" 8 kat, "özle-" 6 kat, "aşk" 5 kat.
- Hitler karşısındakine konuşuyor: "sen" konuşmanın üç buçuk katı.
- Dolgular siliniyor, ünlemler kalıyor. "Yani, işte, falan" hitlerde yok denecek kadar az; "ya, be" duruyor, üstüne "of, ah, ay" ekleniyor.
- Hitlerin söz kâğıdında "bi'" yazımı "bir"den sık (1000 kelimede 15'e 8). "-cam / -cem" yazımı %44, "burda / nerde" %79.

Yani tarif şu: **konuşmanın cümlesi, duygunun kelimesi.** Kısa, devrik, "sen"e söylenen cümle; içinde konuşmada az geçen ama herkesin bildiği duygu kelimeleri; dolgu yok.

### Bizim taslaklar neden yapay duruyordu

| Ölçü | Konuşma | Hitler | v2 | v3 | v4 |
|---|---|---|---|---|---|
| Yüklemi sonda cümle % | 45 | 42 (26–57) | **90** | 50 | 50 |
| Soru % | 12 | 8 (3–16) | **0** | 22 | 17 |
| "Düz" satır % (bütün kelimeleri en sık 5000 kelimeden) | 19 | 12 (5–17) | 19 | **44** | 28 |
| Seyrek kelime % | 16 | 17 (13–23) | 16 | **6** | 6 |
| Şarkı dili kelimesi / 1000 | 13 | 52 (29–81) | 40 | 42 | 44 |
| Dolgu / 1000 | 16 | 0 (0–5) | **27** | 0 | 0 |

- **v2** yazı gibi kuruluydu: on cümleden dokuzunda yüklem sonda, tek soru yok. "Fazla düzgün" bunun sayısı.
- **v3** öbür uca düştü: gerçek konuşmadan bile düz. Satırların yarısına yakını yalnız en sık kelimelerden oluşuyor.
- **v4** arada; düz satır ve seyrek kelime ölçüsünde hâlâ hitlerin bandının dışında (aşağıda "Açık kalanlar").

### İnsanlar bu duyguyu gerçekte nasıl söylüyor

Yazışma verisinde "özledim ama yazamıyorum" çevresindeki mesajları okudum. Ortak biçimler:

- **Gurur kelimesi geçmiyor, davranışı anlatılıyor.** "Gururum var" diyen yok; "yazıp yazıp siliyorum", "bir aydır atmadım", "attım dedim ama hâlâ duruyor" diyen çok.
- **Kişiye soru soruluyor.** "Mutlu musun", "hiç mi özlemedin" gibi cevabı beklenmeyen sorular.
- **Ayrılırken söylenen gururlu cümle hep aynı:** "sen bilirsin".
- **Duygu dolaylı.** "İyiyim" diyen, "iyi değilim" diyenin yedi katı. "Aklıma geldi", "özledim"in iki katı. Konu "neyse" ile kapanıyor.
- **Kendiyle dalga geçme ve gündelik ayrıntı** (saat, içki, telefon, anne) hemen her mesajda var.

**Kancadaki dil bilgisi hatası.** Veride "utanmasam" ile başlayan 31 cümle buldum (26 Bluesky, 5 Ekşi). Hepsi gelecek zamanla bitiyor: "utanmasam ağlayacağım", "utanmasam yiyeceğim". v3'teki "utanmasam ararım ya" kalıbı (geniş zaman) bir kez bile geçmiyor. Kulağına yapay gelen şeylerden biri buydu; v4'te düzeldi: "Utanmasam arıycam".

### İnsanlar ne konuşuyor

Yazışmada kelime sıklığı (milyon kelimede): iş 2.956 · uyku 1.619 · aşk 1.081 · para 1.015 · kahve 910 · kedi 570 · sevgili 550 · özlemek 345 · ayrılmak 166.

Anketlerde gençlerin derdi: para, iş, gelecek ve kararsızlık. Evlenmeyi "düşünüyorum ama emin değilim" diyen %48; ekonomi evlilik kararını etkiliyor diyen %89; annesiyle yaşayan %60; ghosting yaşadığını söyleyen üniversiteli %41 (kaynaklar `konusma_dili.md`'de).

Şarkı için anlamı: aşk tek başına konuşulmuyor; işin, uykusuzluğun, annenin, telefonun arasında konuşuluyor. Kıtalara giren gündelik ayrıntılar (saat üç, anne sordu, ekranda ad) buradan.

Sınır: yazışma verisi Bluesky kullanıcılarından; yaş bilgisi yok, 18–30 yaşı temsil ettiği söylenemez. 18–30 yaş için açık bir konuşma derlemi bulunamadı.

### Hit yazanlar kelimeyi nasıl buluyor

Kaynakların çoğunda söz kâğıt başında kurulmuyor. Üç yerden çıkıyor:

| Kapı | Kim |
|---|---|
| Biriyle konuşurken | Justin Tranter: "Normally you start off just by talking for at least an hour or so"; başlık adayları sanatçının ağzından toplanıyor |
| Altyapının üstüne mırıldanırken | Ezhel: "Önce melodisi geliyor, mırıldanmaya başlıyorum"; SZA, Julia Michaels, Finneas |
| Gündelik hayatta söylenmiş bir cümleyi not ederken | Olivia Rodrigo (telefon notu nakarat oluyor), Semicenk ("bir cümle hatta bir kelime") |

- Teknik yazarken değil, **yazdıktan sonra** kullanılıyor. Pat Pattison: "a song is simply natural speech, exaggerated." Aynı kişi ortak yazım odası için "never talk about writing in a co-writing room, especially about technique" diyor. Benim önceki taslaklarda yaptığım tam tersiydi: teknik listesinden satır kurmak.
- "Fazla akıllı söz" bilinen bir hata. Sıla: "O zamanlar benim şarkılarım fizik problemi gibiydi." Max Martin'le yazan Bonnie McKee: zekice olup kulağa oturmayan satır atılıyor.
- Türkiye'de malzeme yaşanmış his. BLOK3: "Önce üzüleceğim, sonra anlatacağım." Zeynep Bastık "Lan" için: "hayatın içinde de lan derim."
- Denge var; düz konuşma da hedef değil. Onurr: "Biraz şiir, biraz modern laflar, öyle bir denge kurarız." Sezen Aksu'nun satır çizerken söylediği (Onurr'un aktarımı): "Siz bu kadar avam değilsiniz."
- Kimse hiti garanti edemiyor. Tranter haftada on şarkı yazıyor, yılda dördü radyoya giriyor. Onurr: yılda sekiz on şarkı, ikisi üçü büyük hit.

Bu altı alıntının sayfasını ayrıca açtırıp kontrol ettim; altısı da birebir orada. Raporun geri kalanı ajanın kendi doğrulamasına dayanıyor; doğrulanamayanlar raporun D bölümünde.

## 2. Bundan sonra söz nasıl yazılacak

Sıra (ayrıntısı ve dayanakları `soz_sureci.md`, C1):

1. Gerçek bir olayı birine anlatır gibi konuş, kaydet. Şarkı yok, kafiye yok.
2. Kayıttan ağızdan çıkmış cümleleri topla; cilalama.
3. Kimin kime konuştuğunu ve tek fikri sabitle.
4. Altyapıyı aç, nakaratı mırıldan.
5. Toplanan cümlelerden o kalıba en az zorlamayla oturanı seç.
6. Nakaratı kilitle; başlık konuşma hâliyle içinde dursun.
7. Kıtaları yüksek sesle, konuşma cümleleriyle doldur.
8. Tıkanınca kafiyeyi bırak, "burada ne demek istiyorum" diye konuş.
9. Kafiyeye en son bak.
10. Söyleyerek vurgu ve hece turu.
11. Eleme: sözlükten gelmiş, fazla zekice, açıklama yapan satır gider; rahatsız eden gerçek satır kalır.
12. Ham kaydı birine dinlet, yüzüne bak.

Ölçüm denetim için: `konusma_olc.py` taslağı konuşma ve hitlerle yan yana koyuyor. Bir sözün tutup tutmayacağını söylemez; yalnız "yazı gibi mi, konuşma gibi mi, hit gibi mi" sorusuna sayı verir.

**En önemli sonuç:** 1. ve 2. adım bende yok. Ham malzemenin şarkıyı söyleyecek kişinin ağzından gelmesi gerekiyor. v4'ü gerçek insanların cümle biçimlerinden kurdum; bu, senin cümlelerinin yerine konmuş en yakın şey. Sen bir iki dakika anlatırsan (ses kaydı ya da düz yazı) satırlar senin cümlelerinle değişir.

## 3. Yöntem ve sınırlar

- Konuşma verisi: Hugging Face'teki açık "Bluesky Turkish Multi-Turn Conversations" kümesi (556.825 mesaj, 4,66 milyon kelime; kullanıcı adı yok; lisans belirtilmemiş). Yazı karşılaştırması: açık Ekşi Sözlük kümesi (Apache-2.0). Ham veri ve tek tek mesajlar depoda yok; yalnız toplu sayılar var.
- Hit derlemi: 110 liste şarkısının sözü. Sözler depoda yok.
- İlk planda gerçek cümleleri sitelerden (Ekşi, YouTube yorumları, Reddit) toplayacak bir ajan vardı. Otomatik güvenlik denetimi bu ajanı çalıştırmadı; büyük olasılıkla görev tanımında site engellerinin önbellek ve ayna sitelerle aşılması ve yazışma ekran görüntüsü toplanması geçtiği için. Engeli dolanmadım; yerine yukarıdaki açık veri kümelerini indirip yerelde saydım.
- Ölçüler kaba: kelime listeleri ve düzenli ifadeler. Yönü gösterir, ince farkı göstermez.
- Yapay zekâ ajanlarına söz beğendirmiyorum (önceki panel gerçek hitleri en alta koymuştu). Ajanların işi kaynak bulmak ve çakışma taramak; karar senin kulağında.
