# Prova sayfasından ses ve hikâye gönderme

Prova sayfasındaki "Sesini gönder" ve "Hikâyeni yaz" kutularının kaynağı ve gelen dosyayı açan betik.
Kayıtlar ve hikâye metni sayfanın kendi özel alanında durur; **bu depoya girmez**.

| Dosya | Ne yapar |
|---|---|
| `gonder.js` | Sayfaya gömülen betik. Seçilen ses dosyasını okur, base64 ile JSON parçalarına sarar (parça başına en çok 2,25 MB ham veri), her parçayı sayfanın alanına yükler, `gonderiler` koleksiyonuna bir dizin satırı yazar. Hikâye metni de aynı yoldan gider. |
| `gelen_coz.py` | Okunan parçaları sıraya dizer, birleştirir, sha256 ile denetler, dosyayı verilen klasöre yazar. |

## Neden böyle

- Sayfa mikrofonu açamıyor (görüntüleyici izin vermiyor); kayıt telefonun kendi kaydedicisiyle alınıp dosya olarak seçiliyor.
- Sayfanın alanı ses türlerini (m4a, mp3, wav) kabul etmiyor; kabul ettiği türlerden biri JSON. Ses bu yüzden JSON'a sarılıyor.
- 8 MB üstü dosyalar ve videolar tarayıcıda tek kanal 32 kHz WAV'a çevrilip öyle gönderiliyor (videodan yalnız ses gider). Çevrilemezse ve 30 MB altındaysa dosya olduğu gibi gider.
- Küçük parçalar 240 000 karaktere kadar rastgele dolguyla büyütülüyor: okuma aracı büyük çıktıyı dosyaya kaydediyor, küçük çıktıyı sohbete döküyor; ses verisinin sohbete dökülmemesi için.

## Gelen kaydı alma

1. `db_list` ile `gonderiler` koleksiyonunu oku: her satırda `tur` (`ses` ya da `hikaye`), `ad`, `boyut`, `sha256`, `parcalar` (varlık kimlikleri), `not`, `zaman` var. Hikâye metni satırın içinde (`metin`).
2. Her parça için `read_asset` (`max_bytes: 4194304`). Çıktı dosyaya kaydedilir; yolunu not et.
3. `python3 -I gelen_coz.py <depo dışı klasör> <kaydedilen çıktı>...` → dosya + "sha256 TAMAM".
4. `python3 ../vokal_isle.py <dosya> ../../sarki-02-utanmasam --cikti <depo dışı klasör> --klip ...`
   Melodi serbest söylendiyse otomatik hizalama yanlış nakarata oturabiliyor (ilk gerçek kayıtta son nakarata oturdu).
   O zaman kaydın hangi satırlar olduğunu yazıya dökerek bul, hece başlangıçlarını şarkı ızgarasıyla karşılaştır,
   `--kayma <sn> --ton <n>` ile elle ver. Başka nota söylenmiş yerlere dokunmamak için `--ust 180`;
   kalın ve boğuk kayıtta `--vokal_db 3`.
5. İşlenince satıra `durum: "alindi"` ve kısa bir `cevap` yaz (`db_write`, `merge`); sayfada "Claude aldı" ve cevap görünür.

## Denendi

Sahte depoyla tarayıcıda: küçük dosya (tek parça), 10 MB WAV (iki parça, biri hata verip kaldığı yerden sürdü), video (yalnız ses), hikâye, silme.
Gerçek görüntüleyicide yerel yedek servislerle: ses ve hikâye gönderildi, liste doldu.
Okuma yolu gerçek sayfada: 0,3 MB ve 3 MB'lık deneme parçaları yüklendi, okundu, sha256 birebir tuttu.
18 Aralık: ilk gerçek gönderim telefondan geldi (m4a, 205 KB, tek parça); sha256 tuttu, hikâye kutusu da çalıştı.

## Kalın tonlar (La minör, Do minör)

İlk kayıt Mi minörün bir oktav altında söylendi. Arası için iki ton prova sayfasına eklendi:
altyapı yukarı kaydırılıyor, rehber ses bir oktav aşağıdan söylüyor.

| Ton | `uretim.py` tonu | `sarkici.py` `TON` | Söylenen aralık |
|---|---|---|---|
| La minör | +2 (kapo 5) | −10 | Sol♯2–Sol3 |
| Do minör | +5 (kapo 8) | −7 | Si2–Si♭3 |

`perde_kontrol.py <zamanlama> <vokal> -1 0 <TON>` ikisinde de bütün notaları verdi (v9'da 385/385; nakaratın son iki satırı değişince v10'da 390/390). Dosyalar yalnız prova sayfasında;
ton seçilince `onizleme/` altına işlenecek.
