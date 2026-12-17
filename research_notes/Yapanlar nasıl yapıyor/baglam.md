# Bağlam: Poizi, BLOK3 ve Çakal ne yaşandığını nasıl anlatıyor

17 Aralık 2026. Soru senin: "Ne yaşamışlar, neden utanıyor, bir bağlamı yok gibi. Poizi, BLOK3, Çakal'a bak bu konuda."

**Kısa cevap.** Bu şarkılar hikâye anlatmıyor; ama neredeyse hepsi ne olduğunu ve kimin suçlu olduğunu tek bir düz cümleyle söylüyor, yanına da bir iki somut ayrıntı koyuyor. Bizim taslakta o cümle hiç yoktu.

## Ne yapıldı

Üç sanatçının 40 şarkısının sözünü okudum (16'sı önceki turlarda indirilen liste hitleri, kalanı lrclib'den; Deezer'da en çok dinlenenlerinden seçildi). 34'ü ilişki ve ayrılık şarkısı: BLOK3 16, Poizi 16, Çakal 2. Çakal'ın okunan öteki şarkıları eğlence ve hayat şarkısı; onlar sayıma girmedi.

Her şarkı için aynı soruları sordum: ne olduğu düz cümleyle söyleniyor mu, kim suçlu, ortak geçmişten somut bir ayrıntı var mı, şimdiki zamandan bir sahne var mı, başka biri (anne, arkadaş, "herkes") geçiyor mu, arayamıyor ya da dönemiyorsa nedeni söyleniyor mu, bu bilgi nakaratta mı kıtada mı, kaç satır tutuyor.

Sözler depoya girmedi; burada yalnız sayılar ve örnek olarak tek satırlar var. Kodlama: `muzik/araclar/baglam_kod.py`.

## Bulgular

| Soru | 34 şarkıda |
|---|---|
| Ne olduğu düz bir cümleyle söyleniyor | 29 (%85) |
| Suçlu karşı taraf (o gitti, yalan söyledi, sevmedi) | 23 (%68) |
| Suçlu belli değil ya da "kader" | 6 (%18) |
| Suçlu söyleyenin kendisi | 5 (%15) |
| Ortak geçmişten somut bir ayrıntı var | 20 (%59) |
| Şimdiki zamandan bir sahne var (eşya, yer, saat) | 19 (%56) |
| Başka biri geçiyor (anne, baba, arkadaş, "herkes") | 19 (%56) |
| Bu üç ayrıntıdan en az biri var | 31 (%91) |
| Arayamıyor ya da dönemiyor; nedeni de söylenmiş | 12 şarkının 11'i |
| Bağlam nakaratta da var | 17 (%50) |
| Bağlam taşıyan satır sayısı (ortanca, çeyrekler) | 6 (4–8); ayrı satırların %30'u (%25–35) |

Ortak geçmişten ayrıntının türü (20 şarkı): belirli bir gece ya da olay 8, eskiden söylenen bir söz 5, fotoğraf 3, yer 2, ev 1, süre 1.

## Nasıl söylüyorlar

1. **Hüküm cümlesi, olay anlatısı değil.** Ne olduğunu baştan sona sırayla anlatan yalnız üç şarkı var (BLOK3 "aklına ben gelicem", Çakal "Mahvettim", BLOK3 "Mosmor Perde"nin girişi). Kalanı tek satırda hükmü veriyor. Örnek: BLOK3, "Sebebi Yar": "Giden sendin ama biten bendim".
2. **Suç çoğunlukla karşı tarafta.** Söyleyenin kendini suçladığı beş şarkı var: BLOK3 "Kusura Bakma" ve "Keşke", Poizi "PERDE" ve "Y", Çakal "Mahvettim". Bizim konuya (özleyip söyleyememek) en yakın olanlar da bunlar. "Kusura Bakma"da neden tek satır: "Galiba bilememişim senin kıymetini".
3. **Engelin nedeni hemen yanında.** Arayamayan ya da dönemeyen 12 şarkının 11'i nedenini aynı satırda ya da bir sonrakinde söylüyor: gurur (5), güvensizlik (4), "aramız bozuk", "hiç sevmedin". Örnek: Poizi, "PARE PARE": "Soramam, aramız bozuldu".
4. **Geçmiş, küçük bir kanıtla geliyor.** "Çok mutluyduk" gibi genel cümle yok denecek kadar az. Onun yerine o ilişkiden kalma bir söz tırnak içinde, bir fotoğraf, belirli bir gece ("o gece") ya da bir yer var.
5. **Başka insanlar tanık.** Şarkıların yarıdan fazlasında anne, baba, arkadaşlar ya da "herkes" geçiyor; çoğu kez soran ya da gören onlar.
6. **Yarısında bağlam nakaratın içinde.** Öteki yarısında nakarat yalnız duyguyu söylüyor, bağlamı kıta taşıyor.

## Bizim taslak

| Soru | v6 | v7 |
|---|---|---|
| Ne olduğu düz cümleyle söyleniyor mu | Hayır | Evet: "O gece 'arama' dedim, kapıyı çarpıp çıktım" |
| Kim suçlu | Belli değil | Söyleyen: "Büyük konuştum, haklıydın" |
| Neden arayamıyor | Söylenmiyor | "Arama" diyen kendisi; çocuklara "geçti" demiş |
| Ortak geçmişten ayrıntı | Yalnız "Çok güzeldik be" | "O gece", "Küsünce hep sen arardın", "İki yıl", "Tokan hâlâ bileğimde" |
| Şimdiden sahne | Var (saat üç, telefon) | Aynı |
| Başka biri | Var (çocuklar, anne) | Aynı; anne artık "seni" soruyor |
| Bağlam satırı | 18 ayrı satırın 4'ü | 18 ayrı satırın 7'si (%39; hitlerde %25–35, biraz üstünde) |

Kurulan bağlam bir cümle: iki yıllık ilişkide küsünce hep kız arardı; son kavgada "arama" deyip kapıyı çarpan oğlan, bu sefer kız aramadı; büyük konuştuğu için aramaya utanıyor.

Kendini suçlayan anlatı bu üç sanatçıda azınlıkta (%15). Yine de onu seçtim, çünkü "utanmak" ancak öyle anlam kazanıyor ve aynı duyguyu taşıyan "Kusura Bakma" da bu yoldan gidiyor. Bağlam gerçek hayatından farklıysa (süre, kim aradı, ne dendi) söyle, satırlar ona göre değişir. Baktığımız 25 liste şarkısının 23'ünü söyleyenin kendisi yazmış (`yazar_zihniyeti.md`); söz, söyleyenin başından geçene yakın oluyor.

## Ek (v8): ayrıntı ne kadar özel?

v7'yi dinleyen kullanıcı "hikâye fazla özel, iki yıl falan" dedi. Aynı 34 şarkıya bu kez şu soruyla döndüm: somut ayrıntı var, ama ne kadar kişiye özel? Sayım kelime kalıplarıyla yapıldı (`muzik/araclar/baglam_evrensel.py`), eşleşen satırları tek tek okuyup yanlış eşleşmeleri çıkardım.

| 34 ayrılık şarkısında | Kaç şarkı |
|---|---|
| İlişkinin süresi sayıyla söyleniyor ("iki yıl" gibi) | 0 |
| Ayrılıktan beri geçen süre sayıyla ("dört gün olmuş") | 1 |
| Süre sayısız geçiyor ("yıllar", "aylar", "onca yıl") | 5 |
| Sevgilinin adı (sık kullanılan 44 kadın adıyla arandı) | 0 |
| Şehir ya da semt adı | 2 (ikisi de İstanbul) |
| Saat ("saat üç" gibi) | 0 |
| İçki | 6 |
| Sigara | 5 |
| Fotoğraf | 4 |
| Telefon, mesaj, ekran, engel kelimeleri | 0 |
| "Aramak" (aramadın, arar mısın) | 5 |

İlk söylenen satıra da baktım (yapımcı etiketi ve "yeah" gibi girişler sayılmadı; 31 şarkı kaldı): hiçbirinde sayı, ad ya da yer yok; birinde eşya var (kahve); 18'i doğrudan "sen"e sesleniyor, kalanı söyleyenin hâlini anlatan bir cümle.

Daha geniş derlemde (87 liste şarkısı) telefon, mesaj ve ekran kelimeleri 6 şarkıda geçiyor; saat söyleyen şarkı yok.

**Okuma.** Bu şarkılarda ayrıntı somut ama herkeste olan şeylerden seçiliyor; dinleyeni dışarıda bırakacak sayı, ad ve yer yok denecek kadar az. v7'de "20 şarkıda ortak geçmişten somut ayrıntı var" bulgusunu "özel ayrıntı koy" diye uyguladım ("iki yıl", "tokan", "o gece kapıyı çarpıp çıktım"); yanlış olan buydu.

**v8'de ne yapıldı.** Süre, toka ve o gecenin anlatımı çıktı. Yerlerine herkesin yapabileceği şeyler geldi: engeli kaldırmak, yazıp silmek, sokağından geçmek, eski fotoğraflara bakmak. Neden utandığı hâlâ söyleniyor (engeli koyan kendisi; "Büyük konuştum, haklıydın"), ama tek bir olaya bağlı değil.

**Sayımla çelişen iki yer.** Taslakta beş satır telefonun etrafında ve bir satırda saat söyleniyor ("Saat üç"); üç sanatçı ikisini de yapmıyor. Telefon satırlarının ikisi kullanıcının kendi düzeltmesi; "bi' ben yapıyorum" denen şeylerin çoğu da bugün telefonda yaşanıyor. Bilerek bırakıldı, `sozler.md`'de açık soru olarak duruyor.

## Sınırlar

- Kodlamayı tek kişi (ben) okuyarak yaptı; "somut ayrıntı" ile "genel cümle" arasındaki sınır yer yer yoruma açık. Sayıları kesin ölçü gibi değil, eğilim gibi oku.
- Sözler lrclib'deki kullanıcı girişlerinden; yazım ve satır bölme hataları olabilir.
- Üç sanatçı, 34 şarkı. Çakal'dan yalnız iki ayrılık şarkısı var; bulgu esas olarak BLOK3 ve Poizi'yi anlatıyor.
- Bağlamın olması şarkıyı tutturmaz; yalnız bu şarkıların ortak yaptığı şeyi gösterir.
- Ekteki sayım kelime kalıbına dayanıyor: kalıba girmeyen bir söyleyiş (örneğin içkiyi adını anmadan anlatan bir satır) sayılmamış olabilir. "Sevgilinin adı yok" yalnız aranan 44 ad için geçerli.
