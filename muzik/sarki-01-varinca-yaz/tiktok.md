# VARINCA YAZ — TikTok planı

Dayanak: `research_notes/Tek şarkı analizi/tiktok.md` (2026 TikTok Türkiye, derinlemesine incelenen 22 şarkı, demomuzla ölçümlü karşılaştırma). Orada yazanı burada tekrar etmiyorum; burada sadece bu şarkıya uygulanışı var.

**Üç bulgu her şeyi belirliyor:**
1. 2026'da Türkçe şarkıları TikTok'ta dans değil **duygu** taşıyor: dizi edit'leri, kameraya söyleme ve cover'lar, söz klipleri, kanca satırının adını taşıyan DJ "TikTok remix"leri.
2. İnsanlar nakaratın tamamını değil **tek bir satırı** kullanıyor. Bu satır ortalama 4 kelime ve "sen"e yöneliyor: sitem, soru ya da itiraf.
3. Bir şarkıyı Spotify'a taşıyan şey TikTok'taki tek bir video değil. Taşıyan, **ikinci bir motor**: dizi edit dalgası, cover dalgası, remix'ler ya da resmi akustik sürüm.

---

## 1. Kullanılacak anlar

Zamanlar v4'e göre (94 BPM, 2:54). Klipler `onizleme/tiktok/` klasöründe; satırlara bağlı kesiliyor, sözler değişince `araclar/tiktok_klipleri.py` ile yeniden kesilir.

| # | An | Klip | Hangi video için |
|---|---|---|---|
| **1** | "Ağzımdan bi' tek bu çıktı:" → **her şey susar** → **"Varınca yaz demiştim / Hâlâ yazmadın, hiç mi varmadın?"** | 0:27,8–0:40,8 | Ana an. Kameraya söyleme, gitarla cover, söz klibi, dizi edit'i ("beklemek, dönmemek"), POV ve mizah |
| 2 | "Her şarkının sözünü yanlış bilirdin … **Bi' beni doğru bildin, o da yanlışmış**" | 1:01,2–1:21,6 | Söz klibi, hayal kırıklığı edit'leri. Kelime oyunu ekranda yazı olarak okununca çalışıyor |
| 3 | "Yoksa vardın da bana mı yazmadın?" → **"Varınca yaz, varınca yaz / Varınca yaz"** → klarnet | 0:45,8–1:01,2 | Herkesin birlikte söyleyeceği yer. DJ videoları, geçiş edit'leri, senin Mixtrack videoların, konserde seyirciye söyletilecek kısım |
| 4 | Köprü: "Kerem gördü, hiç bi' şey demedi / **Bi' beni doğru bildin, o da yanlışmış**" → sessizlik → son nakarat | 2:07,7–2:22,3 | Geçiş videosu: sessizlikte karanlık, son nakaratın vuruşunda ışık. "Önce / sonra" formatı |
| 5 | **"Varınca yaz demiştin / Ben hâlâ varamadım"** (müziksiz) | 2:37,9–2:51,8 | Hikâyenin sonu: ekranda tek harfin değiştiği an ("demiştim" → "demiştin"). Kapanış edit'leri, mektup ya da mesaj ekranı videoları |

Her anın bir rehber vokalli, bir de altyapı sürümü var. 1. anın ayrıca akustik sürümü var: kameraya söyleme ya da gitarla çalma videosunu bunun üstüne çekersin.

**Uyarı:** Klipteki vokal hâlâ makine sesi. Sadece yeri ve zamanlamayı göstermek için var. Asıl kliplerde senin sesin olacak.

## 2. Kanca satırı hitlerin ölçüsünü tutuyor mu?

| Ölçüt (tiktok.md §8–9) | Hitler | "Varınca yaz demiştim / Hâlâ yazmadın" | Durum |
|---|---|---|---|
| Kelime sayısı | 3–6, ortanca 4 | 3 + 2 | ✓ |
| Kime söyleniyor | 18 satırın ~12'si "sen"e | "yazmadın", "hiç mi varmadın?" | ✓ |
| Satırın türü | sitem, soru, itiraf, yalvarma | sitem, ardından soru | ✓ |
| Saniyede hece | ≤2,3 (`akis_tempo.md`) | 7 hece / 3,8 sn ≈ 1,8 | ✓ Ağızda rahat, dudak senkronu kolay |
| Sonda uzatılan hece (dudak senkronu için) | var | "demiş**tim**" ≈1 sn | ✓ |
| Satırın ilk geldiği an | ortanca 0:57 | 0:31 | ✓ Erken gelmesi iyi |
| TikTok'un varsayılan klibi | şarkının 29. saniyesinden başlar | 0:29'dan başlarsa "…bu çıktı:", sessizlik, 1,6 sn sonra kanca | ✓ Yine de dağıtıcıda **0:28** ayarla |
| Bağlamsız, ekranda yazı olarak okunuyor mu | gerekli | "Varınca yaz demiştim. Hâlâ yazmadın." Hikâyeyi bilmeyen de anlıyor | ✓ |
| Bir dizi karakterinin iç sesi olabilir mi | gerekli | bekleyen, dönmeyen biri | ✓ |
| **10 kişi testi**: klibi şarkıyı bilmeyen 10 kişiye dinlet; en az 6'sı satırı kelimesi kelimesine hatırlamalı | — | henüz yapılmadı | **Senin sesin gelince yapılacak** |

## 3. Bu satırın gizli gücü: herkes bu cümleyi kuruyor

"Varınca yaz" sadece ayrılık cümlesi değil. Anneler, kankalar, sevgililer her gün söylüyor. Satır bu yüzden iki ayrı kullanıma açık:

- **Hüzün (ana kullanım):** Gitti ve yazmadı. Dizi edit'i, kameraya söyleme, söz klibi.
- **Mizah ve POV (ikinci motor):** "POV: annen 'varınca yaz' dedi, sen 3 gün sonra hatırladın"; "kanka eve vardı mı acaba, 4 saattir ses yok"; "Varınca yaz demiştim. 2019'dan beri bekliyorum." Araştırmada bu tür videolar en az öngörülebilen ama tek tek en büyük erişimi yapan format (Döndüm moto-vlog'u 14M, meme'i 4,3M).

Sözlerde "son görülme", "mavi tik", "3'te uyandım" gibi klişeleri bilerek kullanmadık (`soz_zanaati.md`). Videolarda ise herkes kendi telefon ekranını kendisi koyar. Şarkı klişeye düşmeden klişe videoya ses olur.

"Varınca yaz" araması bugün yalnızca "Geceye Varınca" şarkılarını gösteriyor (`ozgunluk.md`). Yani bu ifade şu an boşta ve bizim olabilir.

## 4. Video fikirleri (araştırmada en çok erişimi yapan formatlar önce)

1. **Dizi edit'leri.** Görüntüyü biz paylaşmayız, çünkü telif sahibi dizi. Sesi edit hesaplarına göndeririz.
   - Araştırmada geçen diziler: Daha 17, Altı Üstü İstanbul, Taşacak Bu Deniz, Eşref Rüya, Veliaht, Sahipsizler, Uzak Şehir.
   - "Dönmeme, bekleme, ihanet" sahneleri için 1. ve 2. anlar uygun.
   - Bir edit 0,2–1,6M izlenme alıyor.
2. **Kameraya söyleme ve cover.** Kendin, arabanın ya da taksinin arka koltuğunda, sadece 1. anı söylersin. 2 hafta içinde 10'dan fazla farklı video çek: başka yer, başka ışık, başka ifade. Cover yapacaklar için akorlar basit: kapo 3, nakarat Em–D–C–B7, kıta Em–Bm7–Am. Barre yok (`gitar.md`). BLOK3'ün "KUSURA BAKMA"sında en büyük cover'lar 1,7–8,8M izlenme aldı; dört referans sanatçı içinde en büyük cover motoru bu. Akor kâğıdını videonun açıklamasına koy.
3. **Söz klibi.** Taksi camından akan şehir ışıkları ve ekranda iki satır yazı. Bu formatta satır ekranda yazı olarak görünüyor, bu yüzden 2. an da çok uygun.
4. **DJ videosu (senin Mixtrack'in).** 3. andaki tezahürat ("Varınca yaz" ×3) elle yapılan bir geçiş gibi çekilebilir: tezahüratta filtreyi kapat, klarnette aç. 4. andaki sessizlik de DJ'in "kesip bırakma" hareketi için hazır.
   - Türkiye'de "TikTok remix" adını **şarkıdan değil, kullanılan satırdan** alıyor. Örneğin "Varınca Yaz Demiştim (Remix)".
   - Bu işi yapan yapımcılar: Ferhat Güneş, Ali Güneş, Berat Can, Erdem Düzgün, Erhan Boraer, Mrc Music. Bir remix 0,1–2,9M izlenme alıyor.
5. **POV ve mizah.** 3. bölümdeki fikirler.
6. **Dans.** Örneklerin içinde sadece bir şarkı dansla tuttu. Zorlamıyoruz.

## 5. Yayın sırası

| Sıra | Ne | Ne zaman | Neden |
|---|---|---|---|
| a | Ana sürüm. Dağıtıcıda TikTok klip başlangıcı **0:28** | Çıkış günü | Varsayılan 0:29 da işe yarıyor, ama elle ayarlamak garanti. DistroKid, TuneCore ve RouteNote'ta bu ayar var; değişikliğin TikTok'a yansıması ~2 hafta sürüyor |
| b | **Akustik sürüm (gitar + ses)** | 2–4 hafta içinde. Kullanım başlarsa hemen | Bora Duran, Serkan Nişancı, Gökhan Namlı ve Zeki Arkun böyle yaptı; Zeynep Bastık'ın "Her Mevsim Yazım"ının da resmî akustiği var. Şarkı zaten gitarla kuruldu; taslağı `onizleme/akustik_altyapi.mp3` |
| c | Enstrümantal | Akustikle birlikte | Cover yapanlar için. AYRILIYORUZ'un enstrümantali TikTok'ta kullanıldı |
| d | Kanca adlı DJ remix | Kullanım başlayınca | Önce kendin yaparsın, sonra yukarıdaki yapımcılara teklif edersin |

**Düzeltme:** İlk raporda "ilk günden resmi sped-up sürüm" önermiştim. Veri bunu desteklemiyor.
- Spotify Türkiye'de sped-up ve slowed sürümlerin en iyisi 55. sırada kaldı ve 2 gün listede durdu.
- İncelenen 22 sanatçının hiçbiri resmi sped-up yayınlamamış.
- Sped-up ve slowed edit'leri hayranlar yapıyor. Biz bu dosyaları **içerik üreticilere doğrudan veririz** (TikTok'a ayrı ses olarak ya da Drive linkiyle). Spotify'a koymayız.

## 6. 12 haftalık tohumlama planı

| Hafta | Ne yapılır | Ölçüt |
|---|---|---|
| −3 … −1 | 1. anı akustik ya da kameraya söyleyerek paylaş, "nasıl buldunuz?" diye sor. 10'dan fazla farklı video. (Ahiyan'ın "Kralın Kızı"sı resmî çıkıştan 4 hafta önce bir hayran kanalında yayıldı ve 880 binden fazla izlendi; şarkı haftalık 1 numara oldu.) | Yorumlarda "ne zaman çıkıyor" soruları |
| 0 | Çıkış. Aynı gün: söz klibi, kameraya söyleme ve DJ videosu | Klip başlangıcının 0:28 olduğunu TikTok'ta kontrol et |
| 1–3 | Her gün 1–2 video. Şarkıyla yapılan **her** videoyu kendi hesabında paylaş: BLOK3, "VUR"u 1.500 takipçili bir hesaptan böyle itti, bir gecede ~200 hayran videosunu paylaştı. Şarkı 7 haftada 90. sıradan 7. sıraya çıktı. Dizi edit hesaplarına ses gönder, remix yapımcılarına yaz | **3. haftanın sonunda senin hesabın dışından en az 20 video.** Olmazsa reklama para harcamadan önce klip başlangıcını 3. ana (tezahürat, 0:46) ya da 2. ana (1:01) çek ve tohum satırını değiştir |
| 2–4 | Akustik sürüm ve enstrümantal | Hangi sürüm kullanılıyor? Kullanılanı çoğalt |
| 4–12 | Yavaş yükselişi normal say: yeni şarkıların listeye girmesi 6 gün ile 7 ay arasında sürdü. Umrumdışı ikinci dalgasında, 3 ay sonra 1 numara oldu | Her hafta: hangi satır, hangi sürüm, kaç video. Kullanım yükseldiği hafta akustik sürüm, remix ve cover teklifleri |

Takip: Spotify TR günlük listesi (kworb), TikTok ses sayfasındaki video sayısı, YouTube Shorts araması.

Bir hatırlatma (`sanatci_vakalari.md`): Örnek alınan çıkışların hiçbiri gerçekten sıfırdan değildi. Kırılma da çoğu zaman beklenen şarkıdan gelmedi; Zeki Arkun'un hiti, 7 hafta sonra keşfedilen bir albüm şarkısıydı. Öneri: ilkini yayınlamadan önce 4–6 şarkı bitmiş olsun. Bu şarkı tutarsa arkasından ikincisi hazır olmalı.

## 7. Senin sesin gelince (en son aşama)

- **Ton.** Hit erkek vokaller A3–E4 arasında söylüyor, en tepe notaları C4–E4. v4'te rehber vokalin ortancası Si♭3, nakaratın tepesi Mi♭4; yani zaten bu aralıkta. Kancayı 3 tonda kaydedersin (şimdiki, −2, +2), 10 kişiye "hangisi içten?" diye sorarız. Gitarda yalnız kapo değişir (`gitar.md`); altyapıyı her tonda yeniden üretebiliyorum (`uretim.py ... +2`).
- **Akort doğal kalacak.** `vokal_isle.py` artık sadece 25 centten fazla kayan notaları düzeltiyor. Düzelttiklerini de tam ortaya değil, ortanın 8 cent yakınına çekiyor. Notanın içindeki kayış, düşüş ve titreme kalıyor. Dokunulmayan notalar yeniden sentezlenmiyor, senin ham kaydın olarak kalıyor. Rapor "ızgarada kalan ses" oranını yazıyor; hedef %45–65, hitlerin ortancası %51, demomuz %77–82.
- **Nefes ve hırıltı kalacak.** Mikrofona yakın söyle. Kanca satırının altına çift ses koymuyoruz; çift ses sadece son nakaratta, kanca dışındaki satırlarda. Tepe kelimede sesin incelirse ya da çatlarsa o da kalsın: hitlerde duygu tam orada.
- **Ölçüt.** Kancada HNR ≤ 14 dB (hitler 8,8–13; demo 18). Temiz ve ham iki çekimi 10 kişiye "hangisi samimi?" diye sorarak karşılaştırırız.

## 8. Dosyalar

| Dosya | İçinde ne var |
|---|---|
| `onizleme/tiktok/1_varinca_yaz_demistim_vokal.mp3`, `_altyapi.mp3`, `_akustik.mp3` | 1. an. Akustik olanın üstüne kameraya söyleme ya da gitarla çalma videosu çekilir |
| `onizleme/tiktok/2_beni_dogru_bildin_vokal.mp3`, `_altyapi.mp3` | 2. an |
| `onizleme/tiktok/3_varinca_yaz_tezahurat_vokal.mp3`, `_altyapi.mp3` | 3. an, DJ ve birlikte söyleme videosu |
| `onizleme/tiktok/4_kopru_son_nakarat_vokal.mp3`, `_altyapi.mp3` | 4. an, geçiş videosu |
| `onizleme/tiktok/5_ben_hala_varamadim_vokal.mp3`, `_altyapi.mp3` | 5. an, kapanış videosu |
| `onizleme/tiktok/anlar.json` | Anların başlangıç ve süreleri (prova sayfasındaki TikTok düğmeleri bunu kullanıyor) |
| `onizleme/akustik_altyapi.mp3` | Akustik sürüm taslağı: gitarlar, akustik bas, klarnet, hafif yaylı; davul ve 808 yok |
| `gitar.md` | Akor kâğıdı: kapo 3, tutuşlar, tarama kalıpları, parmak tabları |
