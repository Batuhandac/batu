# Yayından önce bakılacaklar: 18 ölçüt ve iki yeni hit cetveli

17 Aralık 2026. "Benim görmediğim yönler de olabilir" dedin. Bu not, bir şarkı yayına girmeden önce işin ehlinin baktığı ama bizim o güne kadar bakmadığımız şeylerin listesi. "Utanmasam"a uygulanışı: [`muzik/sarki-02-utanmasam/denetim.md`](../../muzik/sarki-02-utanmasam/denetim.md).

**Sınırlar.** Listeyi bir araştırma ajanı çıkardı. Kaynakların neredeyse hepsi Türkiye dışından. "Özet" yazanların sayfası açılmadı, yalnız arama sonucundaki özeti görüldü. Kaynakları ben yeniden açmadım; şarkıya uyguladığım her ölçütü ise kendi ölçümümle sınadım.

Etiketler: **kural** = platformun yazılı kuralı · **uygulama** = yerleşik stüdyo pratiği · **araştırma** = yayımlanmış çalışma · **görüş** = tek kişinin sözü.

## 1. Ölçütler

| # | Ölçüt | Hedef ya da bulgu | Tür | "Utanmasam"da durum |
|---|---|---|---|---|
| 1 | Ham vokal karışımdan önce temiz | 24 bit; ortalama −18 dBFS dolayı; kırpılmış örnek yok; oda sesi, nefes ve patlama sesi az [K1, K2] | uygulama | Kaydın gelince bakılacak |
| 2 | Kelime vurgusu ezgiyle uyumlu | Vurgulu hece güçlü vuruşta, daha uzun ya da daha tiz [K3]; hitler bunu bilerek de bozar | uygulama | Ölçüldü: 75 kelimenin 15'i işaretliydi, 4'ü kaldı (`araclar/denetim.py`) |
| 3 | Bölüm geçişinde enerji düşmüyor, özellikle ilk 30 saniyede | Dinlemelerin %24'ü ilk 5, %35'i ilk 30 saniyede atlanıyor [K4]; atlama bölüm sınırından birkaç saniye sonra artıyor [K5]; dinleme 30 saniyede sayılıyor [K6] | araştırma (2014 ve 2018, dünya geneli), kural | Açılış −12,8, kıta −12,6, nakarat −11,5 LUFS: düşüş yok |
| 4 | Nakarat kıtadan ölçülebilir biçimde "daha fazla" | Nakaratlar daha yüksek, daha parlak, biraz daha tiz [K7]; büyüklük için yayımlanmış hedef yok | araştırma | +0,3 LU'dan +1,1 LU'ya; parlaklık 1,3 kat; ezgi 2,1 yarım ses yukarıda |
| 5 | Kanca kısa, tekrarlanan bir motif | Akılda kalan bölümlerde vokal önde, ezgi tekrarlı ve alışılmış kalıplardan [K8, K9] | araştırma (küçük etkiler; Hollanda ve Birleşik Krallık) | Nakaratın 8 ölçüsünden 4'ü birebir tekrar (1 ve 5, 4 ve 8) |
| 6 | Söz karışımın içinde anlaşılıyor | Dinleyici satırı yazar, doğru kelime sayılır; konuşma tanıma bir ön gösterge [K10, K11]; ünsüzler, eşlik düzeyi ve yankı belirleyici [K12] | araştırma (geçme notu yok) | Rehber seste yapıldı; asıl sınama senin kaydınla |
| 7 | Telefon hoparlöründe ve kulaklıkta çalışıyor | Küçük hoparlörü 500 Hz–4 kHz taşır; bas armoniklerle, kick tıkıyla duyulur [K13] | uygulama | 300–2000 Hz payı 0,15–0,19'dan 0,23'e (hitlerde 0,19–0,36) |
| 8 | Mono toplamda bozulmuyor; genişlik hitler gibi | Bağıntı sıfırın üstünde; alt uç mono [K14, K15] | uygulama | Mono kayıp −0,26 dB; yan / orta −12,1 dB (ikisi de bantta) |
| 9 | Master yüksekliği ve tepe bir karar | Spotify −14 LUFS'ta çalıyor, tepe için −1 dBTP öneriyor [K16]; bir mühendisin ölçtüğü 54 hit ortalama −8,3 LUFS [K15]; "bütün şarkının yüksekliği sonuçtur, hedef değil" [K17] | kural, tek örneklem, görüş | Önizleme −12 LUFS; karar prodüktörün |
| 10 | Sıkıştırılmış dosyada kırpma yok | En az 1 dB pay; kodlanmış dosyada yeniden ölç [K18, K19] | kural önerisi | Master aşamasında |
| 11 | Teslim dosyası kurala uygun | FLAC ya da WAV; 44,1 kHz ve üstü; 24 bit; MP3'ten çevrilmemiş [K18, K20] | kural | Önizlemeler MP3; yayın dosyası ayrı üretilecek |
| 12 | Baş, son ve ek yerleri temiz | Uzun sessizlik reddedilebiliyor [K21]; ek yerinde tık yok | kural (dağıtıcıya göre değişir) | İlk söz 0,5 saniyede; sonda 6 saniye çınlama |
| 13 | Kısa video penceresi tek başına duruyor | TikTok seçilen yerden bir dakika alıyor, varsayılan 0:29 [K22] | dağıtıcının aktardığı kural | 0:29 kelimenin ortasına düşüyor; 0:36 seçilmeli |
| 14 | Yalnız söz değil, ezgi ve akor da taranmış | Yayıncılar müzikologa baktırıyor [K24]; güvenli nota sayısı diye bir şey yok | uygulama | **Açık.** Mırıldanarak arama ve bir müzisyenin kulağı gerekiyor |
| 15 | Kayıtta herkese açık hazır döngü yok | YouTube içerik tanıma bunları kabul etmiyor [K25] | kural | Hazır döngü yok; bütün notalar betikten. Örnek ses dosyalarının lisansları `muzik/LISANSLAR.md`'de |
| 16 | Küfür ve argo bilinçli bir seçim | RTÜK Spotify'a "argo ve küfürlü" içerik yüzünden ceza kesti [K26] | düzenleyici işlemi (Türkiye) | Küfür yok. "Kafam güzel" içki ima ediyor |
| 17 | 808, gitar ve vokal aynı akortta; alt oktav duyuluyor | | uygulama (kaynak bulunamadı) | 808 notaları akor kökünden üretiliyor |
| 18 | "S" ve patlama sesleri kontrol altında | "S" çoğunlukla 4–10 kHz; fazla bastırınca peltek duyulur [K27] | uygulama | Kaydın gelince bakılacak |

## 2. Sık tekrarlanan ama kanıtı zayıf "kurallar"

- **"Master −14 LUFS olmalı."** Spotify'ın kendi önerisi; ölçülen hitler bundan yaklaşık 6 LU yüksek [K15]. İkisinden birinin dinlenmeyi değiştirdiğine dair kanıt bulunamadı.
- **"Davulu insanlaştır."** İki çalışmada tam ızgaradaki kalıplar en çok beğenildi, birinde fark çıkmadı [K28, K29].
- **"TikTok −14 LUFS'a çeker."** Yalnız satıcı yazılarında; TikTok'un belgesi ya da bağımsız ölçüm yok.
- **"Şu ses özellikleri TikTok'ta tutar."** Ses özelliklerini ayıran hakemli çalışma bulunamadı [K30].
- **"Akor sürprizi hit yapar."** Tek ekip; 1958–1991 arası 732 şarkı [K31].
- **Atlama yüzdeleri.** 2014 verisi, dünya geneli; Türkiye için veri yok.

Türkiye'ye özgü kanıt yalnız iki maddede var: vurgu (notlarımızdaki kaynaklar) ve RTÜK kararı.

## 3. İki yeni hit cetveli (bu turda bizim ölçtüğümüz)

Türkiye için yayımlanmış sayı olmadığından iki cetveli kendi verimizden çıkardık. Ham veri (indirilmiş önizlemeler ve sözler) depoya girmez; aşağıda yalnız toplu sayılar var.

**Karışım: 84 liste şarkısının 30 saniyelik önizlemesi** (`muzik/araclar/karisim_olc.py` aynı ölçüleri bizim kayda uygular):

| Ölçü | Ortanca (çeyrekler) | Nasıl |
|---|---|---|
| 3 saniyelik yükseklik aralığı (LU) | 1,5 (0,8–2,4) | Birer saniye kayan 3 saniyelik pencerelerde yükseklik; %95 ile %10 farkı |
| Tepe / ortalama (dB) | 12,2 (11,1–13,5) | En yüksek örnek bölü ortalama güç |
| 90 Hz altı pay | 0,41 (0,31–0,55) | Enerjinin bantlara dağılımı |
| 90–300 Hz pay | 0,23 (0,17–0,30) | |
| 300–2000 Hz pay | 0,26 (0,19–0,36) | |
| 2–6 kHz pay | 0,04 (0,02–0,06) | |
| 6–16 kHz pay | 0,02 (0,01–0,03) | |
| Ağırlık merkezi (Hz) | 564 (448–764) | |
| Yan / orta (dB) | −10,3 (−12,3 – −8,1) | (Sol − sağ) bölü (sol + sağ) |
| Mono toplamda kayıp (dB) | −0,39 (−0,62 – −0,25) | |

Sınır: önizlemeler sıkıştırılmış dosyalar ve çoğunlukla nakarattan; kıta için cetvel değil.

**Kafiye: 110 liste şarkısının sözü.** Bir satırın son hecesinin ünlüsü ve ardındaki sesler başka bir satırınkiyle aynıysa "kafiyeli" sayıldı; art arda yinelenen aynı satır bir kez sayıldı.

| Ölçü | Ortanca (çeyrekler) |
|---|---|
| Sonraki iki satırdan biriyle kafiyeli satır % | 46 (37–61) |
| Aynısı, son kelime farklıyken % | 39 (27–53) |
| Hemen sonraki satırla kafiyeli % | 28 (13–44) |

Okuma: hit sözlerinde satırların yarıya yakını yakındaki bir satıra ses olarak bağlanıyor; bunların çoğu aynı kelimenin tekrarı değil, başka bir kelime. Sınır: yalnız son hece; yarım kafiye ve iç kafiye sayılmıyor.

## 4. Kaynaklar

"Özet" = sayfa açılmadı, yalnız arama özeti görüldü.

- K1 https://www.soundonsound.com/sound-advice/q-should-gain-stage-6dbfs-or-18dbfs
- K2 https://www.soundonsound.com/techniques/better-vocals-home-studio
- K3 https://www.patpattison.com/perfect-match (özet)
- K4 https://musicmachinery.com/2014/05/02/the-skip/
- K5 https://pmc.ncbi.nlm.nih.gov/articles/PMC7526936/
- K6 https://support.spotify.com/us/artists/article/how-we-count-streams/ (özet)
- K7 https://archives.ismir.net/ismir2013/paper/000180.pdf
- K8 https://archives.ismir.net/ismir2015/paper/000148.pdf
- K9 https://www.apa.org/news/press/releases/2016/11/earworms (özet)
- K10 https://pmc.ncbi.nlm.nih.gov/articles/PMC12861282/
- K11 https://eprints.whiterose.ac.uk/id/eprint/241368/ (özet)
- K12 https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2014.00809/full
- K13 https://www.soundonsound.com/techniques/mixing-mobile
- K14 https://www.izotope.com/en/learn/mono-vs-stereo (özet)
- K15 https://www.izotope.com/en/learn/mastering-trends
- K16 https://support.spotify.com/us/artists/article/loudness-normalization/
- K17 https://www.soundonsound.com/techniques/ian-shepherd-loudness-dynamics
- K18 https://www.apple.com/itunes/docs/apple-digital-masters.pdf
- K19 https://www.izotope.com/en/learn/avoid-artifacts-with-clip-free-compression-in-rx-7
- K20 https://support.spotify.com/us/artists/article/audio-file-formats/
- K21 https://wiki.freshtunes.com/en/freshtunes/creating-managing-release/audio-file-req (özet)
- K22 https://routenote.com/blog/change-the-start-time-on-tiktok/
- K24 Billboard, yayın öncesi müzikolog incelemeleri üzerine haber (özet; sayfa otomatik erişime kapalı, açılmadı)
- K25 https://support.google.com/youtube/answer/2605065
- K26 https://www.forbes.com.tr/ekonomi/rtuk-ten-spotify-a-para-cezasi
- K27 https://www.soundonsound.com/techniques/managing-sibilance (özet)
- K28, K29 Davul mikro zamanlaması üzerine dinleyici çalışmaları (özet; ajanın raporunda bağlantıları eksikti)
- K30 TikTok ve Spotify listelerini karşılaştıran 2026 tarihli çalışma (ajanın raporunda bağlantısı eksikti)
- K31 Billboard şarkılarında akor sürprizi çalışması (özet; ajanın raporunda bağlantısı eksikti)
