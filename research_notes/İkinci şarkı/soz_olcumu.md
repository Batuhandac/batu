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

## Kural

1. Nakaratta kimseye olay anlatma; karşındakine konuş. "-dı" ile biten satır üçte biri geçmesin.
2. Satır en az 4 kelime olsun, komşusuyla uyaklansın.
3. Bu ölçülerden geçmek iyi söz demek değil, bilinen hatayı tekrarlamamak demek.
