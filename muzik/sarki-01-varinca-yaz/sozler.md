# VARINCA YAZ — sözler v5

**Neden v5?** v4'e "sözler genel berbat" dedin, haklıydın. Bu kez sözü tek başıma yazıp beğenmedim; altı ayrı kontrolden geçirdim:
1. **Türkçe hit derlemi:** 110 şarkının sözünü ölçtüm (uyak, satır uzunluğu, kelime sayısı). Derlemde BLOK3, Emir Can İğrek, Zeynep Bastık, Çakal, Dedublüman ve listedeki diğer şarkılar var.
2. **İki kör test:** Bizim satırlar gerçek hit satırlarıyla karıştırıldı. Hangisinin yapay zekâ yazısı olduğunu bilmeyen bir ajan her satırı tek tek "insan / AI" diye ayırdı.
3. **Dinleyici paneli:** Beş farklı dinleyici tipi (Spotify'da liste dinleyen, TikTok'ta söz videosu çeken, gitar çalan vs.) taslağı okudu.
4. **İki A&R okuması:** Satır satır "kalsın / düzelt / çıkar".
5. **Rakip yazar:** Ayrı bir ajan aynı başlıkla, bizim taslağı görmeden sıfırdan söz yazdı. En iyi fikirleri (taksi, grup mesajı) ondan geldi.

**Dürüst not:** Bu ajanların hepsi de yapay zekâ. Gerçek dinleyicinin yerini tutmuyorlar. Asıl test senin ve arkadaşlarının kulağı.

**Hikâye, tek cümleyle:** Arkadaşlarla bir evde oturuyorsunuz. Kız erken kalkıyor, herkes "otur" diyor, sen taksisini çağırıyorsun. "Gitme" diyecekken ağzından "varınca yaz" çıkıyor. Kız yazmıyor. Sabaha karşı, ortak gruba "Vardım" attığını görüyorsun.

## Yazım ve söyleyiş

Sözler doğru yazımla yazılır: "bir şey", "diyecektim", "dakika". Spotify'daki söz metni de söz videosundaki yazı da böyle olacak.

Şarkıda ise ağızdan nasıl çıkıyorsa öyle söylenir. Melodi de söylenen heceye kurulur. Bu yüzden heceler yazıdan değil söyleyişten sayılıyor (`araclar/soylenis.py`):

| Yazılan | Söylenen | Hece |
|---|---|---|
| Gitme diyecektim ama | gitme **dicektim** ama | 7 (yazıda 8) |
| Yirmi dakikalık yol | yirmi **dakkalık** yol | 6 (yazıda 7) |
| Başka bir şey | başka **bi** şey | |
| Bir an "yazıyor" çıktı | **bi** an "**yazıyo**" çıktı | |

Rehber vokal de böyle söylüyor. Prova sayfası yazılışı gösterir, boyamayı söylenen heceye göre yapar.

Zaman damgaları `onizleme/orijinal_rehber_vokal.mp3`'e göre: 94 BPM, Sol minör, toplam 2:54.

---

**[GİRİŞ — 0:00]** *(sadece gitar)*

**[KITA 1 — 0:05]** *(alçak, anlatır gibi; parmakla gitar)*
Daha yeni geldik, "Ben kalkayım" dedin
Sabah işin varmış, peki dedim
Herkes "Otursana biraz" dedi
Taksini de ben çağırdım ya

**[NAKARAT ÖNCESİ — 0:25]** *(davul çekilir)*
Gitme diyecektim ama
Ağzımdan başka şey çıktı *(her şey susar)*

**[NAKARAT — 0:30]**
Varınca yaz demiştim
Hâlâ ses yok, daha varmadın?
Yirmi dakikalık yol, ben sabahladım
Yoksa vardın da bana mı yazmadın?

**[NAKARAT SONRASI — 0:51]** *(dördüncü ölçüde klarnet cevap verir)*
Varınca yaz, varınca yaz
Varınca yaz

**[KITA 2 — 1:01]**
Uyumuştur dedim, şarjı bitmiştir
Taksici yolu uzatmıştır
Meğer gruba "Vardım" atmışsın
Bir tek bana yazmamışsın, olsun

**[NAKARAT ÖNCESİ — 1:21]**
Gitme diyecektim ama
Ağzımdan başka şey çıktı

**[NAKARAT — 1:26]** *(aynı sözler; artık kızın vardığını biliyoruz, o yüzden daha kuru, sitemle)*
Varınca yaz demiştim
Hâlâ ses yok, daha varmadın?
Yirmi dakikalık yol, ben sabahladım
Yoksa vardın da bana mı yazmadın?

**[NAKARAT SONRASI — 1:47]**
Varınca yaz, varınca yaz
Bir "Vardım" yaz, o kadar

**[KÖPRÜ — 1:57]** *(sadece gitar ve ses)*
Kaç kere "Dön" yazıp sildim
Saat üç oldu, dört oldu
Bir an "yazıyor" çıktı, kayboldu
Sen de mi yazıp sildin yoksa? *(her şey susar)*

**[SON NAKARAT — 2:17]**
Varınca yaz demiştim
Hâlâ ses yok, daha varmadın?
Yirmi dakikalık yol, ben sabahladım
Yoksa vardın da bana mı yazmadın?

**[KAPANIŞ — 2:38]**
Varınca yaz demiştim
Bile bile "Vardın mı?" yazdım *(a cappella)*

**[ÇIKIŞ — 2:48]** *(girişteki gitar figürü)*

---

## Hikâye bölüm bölüm

- **Kıta 1, sahne:** Dört satırın dördü de olay; hiçbiri yorum değil. Herkes "otur" diyor, onu en çok isteyen kişi taksisini çağırıyor. Şarkının ironisi burada, ama söylenmiyor, gösteriliyor.
- **Nakarat öncesi:** "Gitme" kelimesi bütün şarkıda bir tek burada geçiyor. "Başka şey" ne? Cevabı bir sonraki satır: "Varınca yaz".
- **Nakarat:** Gece 2'de atılan mesajlar gibi: "Hâlâ ses yok, daha varmadın?" Sonra 20 dakikalık yol ile bütün gece yan yana gelir. Son satırda şüphe başlar.
- **Kıta 2, bahaneler:** "Uyumuştur", "bitmiştir", "uzatmıştır": insanın kendini avutmak için kurduğu cümleler. Sonra "meğer … atmışsın". Tahmin bilgiye dönüyor; Türkçenin kendi eki (-mış) hikâyeyi anlatıyor. Kız vardı, gruba yazdı, bir tek ona yazmadı. "Olsun" kırgın bir omuz silkme.
- **İkinci nakarat:** Aynı sözler ama anlamı değişti: artık "daha varmadın?" bir soru değil, sitem. Nakarat sonrası da sertleşiyor: "Bir 'Vardım' yaz, o kadar."
- **Köprü:** Kendisi de yazamadı. Saat ilerliyor, ekranda bir an "yazıyor" çıkıp kayboluyor. Son soru umut: "Sen de mi yazıp sildin yoksa?"
- **Kapanış:** "Dön" yazamadı; sonunda cevabını bildiği soruyu yazıyor: "Vardın mı?" Hem acıklı hem biraz komik, ve hikâye gerçekten bitiyor.

## Ajanların bulduğu "yapay zekâ kokusu" ve ne yaptık

| Ne ele veriyordu | Örnek (eski) | Ne yaptık |
|---|---|---|
| Düzgün zıtlık çiftleri (ben/sen, doğru/yanlış, gurur/korku) | "Bir beni doğru bildin, o da yanlışmış", "Ben de sustum, sen de sustun" | Hepsi çıktı. Yerine olay anlatan satırlar |
| Soyut isimler ve kendini analiz | "Gururdan mı, korkudan mı, bilemedim" | Çıktı. Duygu artık bir eylemle gösteriliyor: "Kaç kere 'Dön' yazıp sildim" |
| Konuşma dilinde olmayan bağdaşımlar | "Bir saatlik yolu bir ömür bekledim" (yol beklenmez, kişi beklenir), "Kime yazsam sana varıyor" | "Yirmi dakikalık yol, ben sabahladım" |
| İlk dinleyişte anlaşılmayan ya da mantığı tutmayan satırlar | "Montunu giydin…", kapanışta "Ben de bir yere varamadım" (kız varmıştı) | Her satır bir öncekinden çıkıyor; kapanış hikâyeyi bitiriyor |
| "Gitme"yi üç kez anlatmak | kıta 1, nakarat öncesi, köprü | Bir kez, nakarat öncesinde |
| Konuşma edatı yok | | "ya", "olsun", "o kadar", "yoksa", "meğer", "daha … ?" |
| Gençlerin demediği kelime | "kızlara 'Vardım' yazmışsın" (hem "yazmak" resmî kaçıyor, hem "başka kızlar" diye anlaşılabiliyor) | "gruba 'Vardım' atmışsın" |
| Anlam kayması | "Yirmi dakika yoldu" ("yolmak" diye duyulabiliyor) | "Yirmi dakikalık yol" |

**Kör test sonuçları, olduğu gibi:**
- **v4 ve ilk taslak:** 12 satırımızdan 10'u yapay zekâ diye yakalandı.
- **v5'in ilk hali:** 14'ün 14'ü yakalandı. Ama gerekçe değişti. Ajan, satırların kelime kelime kusursuz olduğunu söyledi. Ele verenler üç şeydi: aynı hikâyeyi anlatan 14 satırın yan yana durması, tırnak içi sözler ve tek tük kelime ("yazmak" yerine "atmak", "Ben kalkayım" yerine "Ben kaçar"). Kelime düzeltmelerinin çoğunu aldık (yukarıdaki tablo). Hikâyenin tutarlı olması ise testin bir zaafı, sözün değil. Gerçek satırların her biri başka bir şarkıdan geldiği için hikâye birliği taşımıyorlardı.

**A&R puanı (bağımsız okuma):** v5'in ilk haline 7/10 verdi, üç düzeltmeyle 8 dedi. O üç düzeltmeyi yaptık: kapanış, köprünün 2. ve 3. satırı, kıta 2'nin 2. satırı. "Ben kaçar" önerisini almadık; argo çabuk eskiyor, "Ben kalkayım" herkesin ağzında.

## Ölçümler (derlemin ortancasıyla)

| Ölçü | 110 hit (ortanca) | v4 | v5 |
|---|---|---|---|
| Satır başına hece | 9,9 | 10,4 | 8,9 |
| Satır başına kelime | 4,7 | 4,8 | 4,4 |
| Ardışık iki satırın hece farkı | 2,4 | 2,3 | 1,4 |
| Tam uyaklı satır oranı | %56 | %36 | %25 ⚠ |

**Uyak oranı düşük, bilerek.** Ölçüm sadece tam uyağı sayıyor; "dedim / çağırdım", "bitmiştir / uzatmıştır" gibi kulağa uyan ama harfi tutmayan çiftleri saymıyor. Uyağı artırmak için denediğimiz satırların bir kısmı ("Hâlâ yazmadın, demek varmadın", "Uyudun sandım, şarjın bitti sandım") kör testte "fazla düzgün" diye yakalandı. Bu şarkıda doğallığı uyağa tercih ettik. Nakaratta "varmadın / yazmadın" tam uyağı korundu.

## Senin hayatınla değişecek yerler

Hikâye hâlâ benim kurduğum hikâye. En samimi satır gerçekten yaşanmış olan; bu yüzden şunları sana soruyorum:
1. **Sahne:** Bir arkadaş evi mi, bir mekân mı? "Daha yeni geldik" doğru mu, yoksa gece uzun mu sürmüştü?
2. **Yol:** Gerçekte kaç dakikalık yoldu? Sayı değişebilir ("on beş" olmaz; Çağrı Sinci'nin "On Beş Dakika"sı var).
3. **Bahaneler:** Sen o gece kafandan ne geçirmiştin? "Uyumuştur, şarjı bitmiştir" yerine senin gerçek bahanen daha iyi olur.
4. **Grup:** Kızın "vardım" yazdığı yer bir arkadaş grubu muydu, story müydü, başka biri mi söyledi?

## Senin söyleyişin

Rehber vokaldeki kısaltmalar ("dicektim", "dakkalık", "bi", "yazıyo") benim tahminim. Senin ağzına nasıl geliyorsa öyle söyle. Farklıysa söyle, melodiyi senin hecene göre kaydırırım.

## Ses kayıtları (telefonla yeterli)

1. **Hikâye anlatma, 2–3 dakika:** Sözler değil; bir arkadaşına anlatır gibi gerçek bir ayrılık hikâyesi. Kendi kısaltmalarını, hitaplarını ve cümlelerini oradan alacağım. Bu dosya sadece sende ve bende kalır; herkese açık depoya konmaz.
2. **Ses aralığı:** "Aaa" diye en kalın sesinden en inceye kayarak çık, sonra geri in.
3. **Altyapı üstüne:** `onizleme/orijinal_altyapi.mp3` çalarken nakaratı söyle. Ya da gitarla `gitar.md`'deki akorları çalarak söyle. `araclar/perde_kontrol.py` ile hangi notada kaydığını, hangi hecede geciktiğini ölçerim.

## Not

Bu sözler yapay zekâyla birlikte yazılmış bir taslak. Yayından önce kendi kelimelerinle elden geçir ve her taslağı tarihli olarak `../yazarlik/` klasörüne koy. MESAM ve FSEK için yazarlık senin elinde olmalı.
