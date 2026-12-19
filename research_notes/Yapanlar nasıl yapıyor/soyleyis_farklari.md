# Söyleyiş farkları: gülerek, konuşur gibi söylemek her yerde mi?

19 Aralık 2026. Kullanıcı "Annem seni sordu dün, 'bilmem' dedim, bilmez miyim" satırını gülerek söylemek istedi ve "hep aynı olunca şarkı sıradanlaşır" dedi. Soru: bunu şarkının geneline yaymak doğru mu?

Kısa cevap: yön doğru, doz az. Her bölümde en çok bir an, her an başka türden, gülüş şarkıda bir kez, nakarat düz.

## 1. Ölçüm: hitlerde cümleden cümleye ne değişiyor

Yöntem: 66 hit önizlemesinin ayrılmış vokal kanalı, hece hece hizalanmış (`dinleme_olcumu.md` §5.2 ile aynı veri). Cümle = en az 0,30 saniyelik boşluklar arasındaki kesintisiz söyleme (en az üç hece). Her cümle için hız (hece/sn), ortanca perde ve düzey ölçüldü; şarkı başına cümleler arası yayılım hesaplandı. En az dört cümlesi olan 29 önizleme kaldı. Araç: `muzik/araclar/soyleyis_cesitlilik.py`.

| Ölçü | Ortanca (çeyrekler) |
|---|---|
| Hız: hızlı cümle / yavaş cümle (%90 / %10) | 1,4 kat (1,2–1,7) |
| Hız: değişim katsayısı | %14 (9–26) |
| Perde: cümle ortancalarının en yükseği − en alçağı | 5,9 yarım ses (3,1–9,8) |
| Perde: cümle ortancalarının standart sapması | 2,0 yarım ses (1,1–3,3) |
| Düzey: en yüksek cümle − en alçak cümle | 1,9 dB (1,5–4,1) |
| Cümle içi perde aralığı (%90 − %10) | 5,9 yarım ses (4,3–8,1) |

Okuma: yarım dakikalık bir kesitte hitler cümlenin hızını ve perdesini değiştiriyor; ses düzeyini değiştirmiyor (sıkıştırma düzeyi sabit tutuyor). Çeşitlilik bağırıp kısmaktan değil, hızdan ve perdeden geliyor.

Bizde (aynı araç, kullanıcının işlenmiş kaydı, 30 saniyelik kayan pencereler): üç ölçüde de hitlerin ortasının biraz altında, orta yarının içinde. En tekdüze yer birinci kıta (cümlelerin hızı neredeyse aynı); en değişken yer köprü ve son nakarat. Sayılar kullanıcının özel sayfasında.

Sınırlar:
- 29 şarkı; BLOK3, Çakal ve Poizi'den yalnız üçü kaldı, ayrı okunmadı.
- Önizlemeler 30 saniye ve çoğu nakarat çevresi; şarkının tamamındaki fark (kıta–nakarat) bu ölçüde yok.
- Cümle sınırı boşluğa göre konuyor; yankı kuyruğu boşlukları kapatınca cümleler uzuyor. Çiğ kayıtla işlenmiş kayıt bu yüzden farklı bölünüyor; karşılaştırma işlenmiş kayıtla yapıldı (hit kanalları da yankılı).

## 2. Sözlerde iz

İndirilmiş söz dosyalarında (kabaca 230 şarkı; aynı şarkının yinelenen kopyaları ada göre ayıklandı):

| İz | Şarkıların kaçında | Olanlarda |
|---|---|---|
| Parantez içi satır ya da kelime (arka ses, ad-lib) | %19 | ortanca 5 yer; parantezlerin çoğu tek kelime |
| Tırnak içinde söz (birinin ağzından aktarılan) | %22 | ortanca 2 satır |
| Yazıya geçmiş gülüş | hiçbirinde | |

"Utanmasam"da tırnak içinde beş kelime var ("gel", "geçti", "özledim", "bilmem", "naber"). Bu, listenin beşte dördünde hiç olmayan bir özellik ve söyleyiş farkı için hazır yerler. Yazılı gülüşün olmaması zayıf kanıt: söz siteleri gülüşü yazmaz.

## 3. Ölçülemeyen: gülüş sayacı doğrulamadan geçemedi

Hit vokal kanallarında gülüş, konuşma ve iç çekişi bir ses etiketleyiciyle (AudioSet sınıfları, 3 saniyelik pencere) saymak denendi. Sonuca güvenmeden önce sınandı: VocalSound veri kümesinden 12 gerçek gülüş ve 12 iç çekiş, hit vokal pencerelerine üç ayrı seviyede karıştırıldı.

| | Vokale karışmış, yakalanan | Tek başına, yakalanan |
|---|---|---|
| Gülüş | %6–8 | %33 |
| İç çekiş | %11–39 | %92 |

Sayaç şarkı söyleyen sesin içindeki gülüşü göremiyor. Taramanın sonucu ("55 önizlemenin birinde gülüş benzeri ses") bu yüzden kullanılmadı. Türkçe hitlerde gülüşün ne sıklıkta olduğu bilinmiyor. Sınama kayıtları yalnız sayacı denemek için indirildi; depoda ve şarkıda yok.

## 4. Kaynaklar

Sayfasında birebir bulunanlar (ikinci bir okumayla doğrulandı):

- Ramera Abraham, vokal prodüktörü: "I will always choose performance over pitch. Pitch can be tweaked, whereas once recorded, performance cannot." ([Sound On Sound, 2023](https://www.soundonsound.com/techniques/art-vocal-production))
- Cameron Gower Poole, vokal prodüktörü: "I think breaths are as important as words in a vocal performance."; aradığı vokal "on the brink of just falling apart". ([The Fader, 2025](https://thefader.com/2025/03/20/dua-lipa-caroline-polachek-raye-vocal-producer-interview))
- Billie Eilish, "bad guy": aradaki gülüş kayıt sırasında Finneas'ın bir sözüne gülmesi ("recorded by chance"); "duh" kelimesinin 34 ayrı kaydı var. ([BuzzFeed, 2019](https://www.buzzfeed.com/eleanorbate/billie-eilish-finneas-bad-guy-behind-the-scenes), Rolling Stone videosundan aktarım)
- Brett Manning, vokal koçu: süslemeler "when they are overused they may become predictable, uninteresting"; "Sometimes the listener desires a reprieve"; "try speaking the lyrics to your song"; sınama sorusu "natural or forced and contrived?" ([Singing Success, 2025](https://singingsuccess.com/affectations-to-style-when-is-it-too-much/))
- Splice (SAYANA): ad-lib'ler "typically recorded only once", "not supposed to be perfect—just unique"; yeri "especially during parts we've already heard before". ([Splice, 2024](https://splice.com/blog/vocal-layering-techniques/))
- Colin Munroe: Hot 100'de konuşur gibi söyleme "went from being present in 2.5% of songs to 5%" (2023'ten 2024'e), "typically used in combination with other delivery styles". Sayım yöntemi sayfada yok. ([Substack, 2025](https://colinmunroe.substack.com/p/talk-singing-in-2024))

Ajan raporunda geçen, ikinci kez doğrulanmayanlar (kullanılmadı): Kuk Harrell ("perfect imperfection"), Jay Moussa-Mann, Jack Antonoff, Lily Allen kaydı üstüne Blue May, Olivia Rodrigo ve Dan Nigro, TikTok'un 2025 yıl sonu açıklaması, Semrush'ın 300 kliplik sayımı, Abidin ve Kaye (2020), Bunsuz (2025) ve Aksın Çevik (2024) makaleleri.

Bulunamayanlar: BLOK3, Çakal, Poizi, Ahiyan, Emir Can İğrek, Zeynep Bastık ya da prodüktörlerinin şarkı içi gülüş, konuşma ya da nida üstüne bir açıklaması; viral kesitlerde konuşma ya da gülüş içeren anların payına dair veri; Türkiye'ye özel bir analiz.

Çelişen görüşler: "bad guy"daki gülüş tesadüf, aynı şarkının "duh"u 34 denemeden seçme. Splice boşlukları doldurmayı, Manning boşluk bırakmayı öneriyor.

## 5. Karar: "Utanmasam" için an haritası

Kurallar:
1. Her bölümde en çok bir an; art arda iki bölümde aynı türden an yok.
2. Gülüş şarkıda bir kez. İkinci kez gelirse numara olur.
3. Nakarat düz: birlikte söylenecek yer. Fark yalnız son nakaratta serbest.
4. An, satırla birlikte kaydedilir; sonradan eklenmez. Çok tekrar alınır, en az oynanmış olan seçilir. Tekrar aralarında kayıt kesilmez.
5. Her bölümün düz bir tekrarı da alınır; an zorlama durursa düz hâle dönülür.
6. İşlemde nefesler kesilmez, konuşur gibi söylenen kelimeye tune uygulanmaz.

| Yer | An | Gerekçe |
|---|---|---|
| Kıta 1, "geçti" | Konuşur gibi tek kelime | Tırnak içindeki söz başkasına söylenmiş; kıta ölçümde en tekdüze yer |
| Nakarat | Düz | Kanca |
| Kıta 2, "bilmez miyim" | Kısa nefes gülüşü | Kullanıcının fikri; satır kendi kendine gülüyor |
| Kıta 2, "Sen de bakıyor musun eski fotoğraflara?" | Gerçek soru, sonu yukarı | Şarkının tek sorusu |
| İkinci nakarat öncesi, "Son görülmen az önce / son görüşmemiz geçen sene" | Kuru, süssüz | Satırın kendisi an; müzik zaten susuyor |
| Köprü, "Büyük konuştum, haklıydın" | Kısık, yakın | İtiraf |
| Son nakarat | Serbest | Tekrar eden yerde fark aranır |

Bu harita bir öneri; ölçü kullanıcının kulağı ve kaydı.
