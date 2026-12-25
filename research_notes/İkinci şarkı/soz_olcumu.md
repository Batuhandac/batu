# Söz ölçümü: hit sözü nasıl kurulmuş, "AI kokan" taslak nerede ayrılıyor, tutan şarkıyı söz mü ayırıyor?

24 Aralık 2026. İki soru var:

1. Beğenilmeyen taslaklar sayıyla nerede hitlerden ayrılıyor?
2. Aynı sanatçının çok dinlenen şarkısı, az dinlenen şarkısından sözde nerede ayrılıyor?

## Kısa cevap

- **Hatayı sayı gösteriyor.** Beğenilmeyen taslakların ortak yanı, olayı geçmiş zamanla rapor etmeleri: satırların %39–81'i "-dı" ile bitiyor. Listedeki şarkılarda ortanca %8. Uyak da az: %21–43'e karşı %58.
- **Hiti sayı seçmiyor.** Aynı sanatçının şarkıları karşılaştırılınca, sözden ölçülen 19 özellik birlikte dinlenme farkının yaklaşık %1'ini açıklıyor. "Matematiksel olarak tutacak söz" diye bir şey bu veride yok.
- Kullanım: ölçü bir eleme aracı. Seçimi kulak ve gerçek dinleyici yapar.

## Veri

- **Liste:** Spotify Türkiye günlük (22 Aralık 2026) ve haftalık (17 Aralık 2026) ilk 200, [kworb.net](https://kworb.net/spotify/country/tr_daily.html). 222 şarkı; [lrclib.net](https://lrclib.net)'te sözü bulunan 216; Türkçe olan 206.
- **Sanatçılar:** listede en çok geçen 45 sanatçının kworb'daki 3.783 kaydı; 3.494'ünün sözü bulundu. Karşılaştırmaya, çıkış tarihi bilinen (iTunes), 2025 sonuna kadar çıkmış ve sanatçı başına en az 15 şarkısı olan 1.593 şarkı girdi (26 sanatçı).
- Söz metinleri depoda değil; burada yalnız toplu sayılar var.

## 1. Hitler ve taslaklar

| Ölçü | Hit %10 | Hit ortanca | Hit %90 | Beğenilmeyen taslaklar | Beğenilen Utanmasam |
|---|---|---|---|---|---|
| "-dı" ile biten satır, % | 0 | 8 | 33 | 39–81 | 16 |
| Uyaklı satır, % | 38 | 58 | 81 | 21–43 | 37 |
| Satır başına kelime | 3,4 | 4,8 | 5,9 | 3,1–4,7 | 4,9 |
| Satır başına hece | 7,7 | 10,7 | 13,4 | 7,4–10,3 | 11,6 |

Beğenilmeyenler altı taslak: "Tabii" v1–v4 ve Utanmasam'ın iki eski sürümü. "-dı" ölçüsü "şimdi", "kadın" gibi kelimeleri de sayıyor; bu hata iki tarafta da var.

## 2. Nakarat (206 şarkı, en çok kapsayan tekrar bloğu)

- Ortanca 4 satır, 20 kelime, 44 hece; 4 kez dönüyor.
- Süre ortanca 18 saniye, saniyede 2,4 hece (yarısı 2,0 ile 3,1 arasında; zamanı eşlenen 158 şarkı).
- %76'sında geçmiş zamanla biten satır hiç yok. Yaklaşık yarısında geniş zaman var (ilk sayımdaki %84 yanlıştı; ölçü "bir, her, kadar" gibi kelimeleri sayıyordu).
- %55'inde "sen", %88'inde "ben" var; %52'sinde ikisi birlikte. "Ben" ölçüsü "-ım" ekini de saydığı için üst sınırdır.
- %28'inde soru var, %54'ünde şarkının adı geçiyor.

## 3. Aynı sanatçı: tutan ve tutmayan

Yöntem: toplam dinlenmenin logaritması; sanatçı, çıkış yılı ve sanatçının yıllara göre eğilimi sabit tutuldu. Anlamlılık, ölçünün aynı sanatçı ve yıl içinde 400 kez karıştırılmasıyla sınandı; son sütun 19 ölçünün birlikte denenmesini hesaba katıyor.

| Ölçü | r | p (çoklu) |
|---|---|---|
| Satır sayısı | 0,13 | < 0,01 |
| Kelime sayısı | 0,11 | < 0,01 |
| Tekrar satır payı | 0,09 | 0,07 |
| Soru satırı | 0,07 | 0,40 |
| "-dı" satır sonu | −0,01 | 1,00 |
| Uyak | −0,01 | 1,00 |

- 19 ölçü birlikte, modelin görmediği sanatçılarda R² = 0,013.
- Satır sayısının etkisi zayıf ve şarkının süresinden gelebilir; süre bu veride yok.
- Sınırlar: dinlenme sayısı tanıtımı, listeye girmeyi ve iş birliğini de taşıyor. Sözü lrclib'de bulunmayan şarkılar eksik. Ölçüler anlamı ve ezgiyi görmüyor.

## 4. Aynı kelime nakaratta kaç kez dönüyor?

Aynı 206 şarkı; "bir, ben, sen, ne" gibi işlev kelimeleri sayılmadı.

| Ölçü | Hepsi (206) | 2025–26 çıkışlı (64) |
|---|---|---|
| Nakaratta en çok dönen kelime, ortanca | 2 kez | 2 kez |
| Aynısı, %90 | 3 kez | 3 kez |
| 5 ya da daha çok kez dönen nakarat | %1 (3 şarkı) | %0 |
| O kelimenin nakarattaki payı, ortanca | %8 | %7 |
| Aynı kelimeyle biten satır payı en az %75 | %5 | %2 |
| Bütün şarkıda en çok dönen kelime, ortanca | 8 kez | 6 kez |

- Güncel nakarat bir kelimeyi değil, satırı ya da bütün nakaratı tekrar ediyor (nakarat ortanca 4 kez dönüyor).
- Çıkış tarihi 107 şarkıda biliniyor; "2025–26" sütunu yalnız onlardan.
- Kural: kanca kelimesi nakaratta en çok 2–3 kez geçsin, en güçlü yerde dursun.

## 5. İnce detaylar: biçim, ritim, ağız

Sözü zamanlı olan 186 Türkçe şarkı (lrclib; satır bitişi yazmayan kayıtlarda süre heceden tahmin edildi):

| Ölçü | %10 | Ortanca | %90 |
|---|---|---|---|
| İlk söz, sn | 0,5 | 11,4 | 34,4 |
| Sözün kapladığı süre, % | 52 | 73 | 90 |
| Ortadaki en uzun sözsüz yer, sn | 0,3 | 12,2 | 30,8 |
| 6 saniyeden uzun sözsüz yer | 0 | 1 | 2 |
| Bütün şarkıda hece/sn | 1,2 | 2,0 | 3,9 |

- **Boş drop riski:** üç uzun sözsüz yer 186 şarkının %1'inde var. Drop'a kısa soru-cevap ya da herkesin bağırdığı bir laf konur.
- **Ritim:** 108–134 BPM'deki 30 hit önizlemesinde (demucs vokali) hece başlangıçlarının ortanca %31'i vuruşta, %28'i yarımda, %36'sı on altılıklarda. Cetvel nefes ve ünsüzleri de sayıyor; on altılık payı bu yüzden biraz yüksek olabilir. Düz sekizliklerle yazılmış ezgi aynı cetvelde %43 vuruşta, %17 on altılıkta çıktı ve mekanik duyuldu.
- **Ağız:** ıslıklı sesin (s, ş, z, ç, c, j) toplamı değil yan yana yığılması ağzı zorluyor. Art arda dört hecede 3 ya da daha çok ıslıklı ses, 915 nakarat satırının %14'ünde var (4 ve üstü %2). Rehber sesin yuttuğu satır bu gruptaydı.
- **Kalıp laf tuzağı:** "sormam bi' daha" İbrahim Tatlıses'in "Aramam"ında geçiyor. Gündelik görünen satır da aranmalı.

## 6. Karşı örnek: "Gonca Mualla" (Başar Keklik)

23 Ekim 2026'da çıktı. kworb haftalık Türkiye listesinde 5 Kasım'da 155., 17 Aralık'ta 28.; günlük listede 22 Aralık'ta 21. Yani ilk günden patlamadı, yedi haftada büyüdü.

- **Kalıp + değişen kelime:** her dört satırda bir soru aynı biçimde kapanıyor ("… adam öldürür mü?"), başındaki kelime altı kez değişiyor. Sonu aynı, başı farklı en az üç satır taşıyan şarkı 206 şarkının %11'i; en az beş satır taşıyan %1'i.
- **Soru:** satırların yaklaşık üçte biri soru; listenin ortancası %5.
- **Cetvele uymayan yanları:** ilk söz 34. saniyede, ortada 32 saniye sözsüz yer, 3:49 süre, neredeyse hiç konuşma kelimesi yok. §5'teki aralıklar sık görüleni anlatır, tutmanın şartı değildir.
- Neden yayıldığına dair doğrulanmış kaynak bulunamadı; yukarıdakiler sözün ve listenin ölçümüdür, sebep kanıtı değildir.

## Kural

1. Nakaratta kimseye olay anlatma; karşındakine konuş. "-dı" ile biten satır üçte biri geçmesin.
2. Satır en az 4 kelime olsun, komşusuyla uyaklansın.
3. Bu ölçülerden geçmek iyi söz demek değil, bilinen hatayı tekrarlamamak demek.
4. Kanca kelimesini her satırın sonuna koyma; nakaratta 2–3 kez yeter.
5. Altı saniyeden uzun sözsüz yer en çok iki olsun; drop'ta da insan sesi duyulsun.
6. Vurgulu heceyi arada vuruşun önüne al; bütün satırı düz sekizliklere dizme.
7. Islıklı sesleri yan yana yığma; satırı üç kez hızlı söyleyip takılan yeri değiştir.
8. Kanca satırı aynı kalsın ama önüne gelen söz her nakaratta değişsin; dinleyen kendi cümlesini koyabilsin.
