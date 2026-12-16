# VARINCA YAZ — prodüksiyon planı (v4 müziği, v5 sözleri)

v4'te iki büyük karar değişti. İkisi de `research_notes/Tek şarkı analizi/referans_harman.md`'deki analizden geliyor:
- **Tempo 122'den 94'e indi.** Emir Can, Zeynep Bastık ve BLOK3'ün en çok dinlenen şarkılarının neredeyse hepsi 86–102 BPM aralığında, düz çalıyor. 122 yarım tempo yalnızca Çakal'a uyuyordu.
- **Şarkı gitarın etrafında yeniden kuruldu.** Tek gitar ve tek sesle çalınabiliyor. Spotify sürümü aynı gitar düzeninin altına davul ve 808 ekliyor; akorları değiştirmiyor. Hem akustik hem prodüksiyonlu çalışan şarkılar böyle yapılmış ("KUSURA BAKMA", "Dargın", "Her Mevsim Yazım").

Kulüp (afro house) sürümü bu yüzden kaldırıldı. Şarkı tutarsa remix olarak ayrıca yapılır (`tiktok.md` §5).

## Temel kararlar

| | |
|---|---|
| Tempo | **94 BPM**, düz sekizlik. Prodüksiyonda hi-hat on altılık (188 hissi). |
| Ton | **Sol minör.** Gitarda **kapo 3** ile Em ailesi tutuşları (`gitar.md`). Ton değişirse sadece kapo değişir. |
| Kıta | Gm – Dm7 – Cm – Cm. Minör beşli (Dm7), BLOK3 rengi. |
| Nakarat | Gm – F – E♭ – D7. Endülüs dizisi, sonda majör beşli (D7): Emir Can / Zeynep'in Hicaz kalkışı. |
| Nakarat sonrası | E♭maj7 – Dm7 – E♭maj7 – D7, dördüncü ölçüde klarnet Hicaz cevabı. |
| Köprü | Cm – Gm – E♭maj7 – D – Cm – Gm – **A♭maj7** – D7. A♭maj7 (♭II) bir kez, arabesk rengi. |
| Süre | **2:54** (68 ölçü). BLOK3'ün şarkıları 2:29–3:06. |
| Vokal | Rehber vokal yazılan melodinin bir oktav altında: ortanca Si♭3, nakaratın tepesi Mi♭4. Hit erkek vokallerin tepe notaları Do4–Mi4. |

## Bölüm haritası

| Bölüm | Ölçü | Başlar | Gitar | Prodüksiyon |
|---|---|---|---|---|
| Giriş | 1–2 | 0:00 | kanca figürü (B telinde "va-rın-ca yaz"), sonra parmak | sadece gitar |
| Kıta 1 | 3–10 | 0:05 | parmak | 808 uzun notalar; kick ve el çırpma 5. ölçüden, hi-hat 7. ölçüden |
| Nakarat öncesi | 11–12 | 0:25 | tutuş, yarım tarama | kick yok; yaylı, yükselen hi-hat, rüzgâr efekti. "…bu çıktı:"dan sonra **her şey susar** |
| Nakarat | 13–20 | 0:31 | çift gitar, tok vuruşlu tarama | tam davul, on altılık hi-hat, 808, vuruş efekti; 1. satırın sonunda davul bir anlık susar |
| Nakarat sonrası | 21–24 | 0:51 | pop tarama | "Varınca yaz" ×3; dördüncü ölçüde klarnet |
| Kıta 2 | 25–32 | 1:01 | tek gitar tok tarama + parmak | kick, el çırpma, sekizlik hi-hat |
| Nakarat öncesi | 33–34 | 1:22 | | 1. gibi |
| Nakarat | 35–42 | 1:27 | | 1. gibi |
| Nakarat sonrası | 43–46 | 1:47 | | 1. gibi |
| Köprü | 47–54 | 1:57 | parmak, son iki ölçü tutuş | **davul yok**: gitar ve ses. "…o da yanlışmış"tan sonra her şey susar |
| Son nakarat | 55–62 | 2:18 | çift gitar + parmak | en dolu: yaylılar bir oktav yukarıda |
| Kapanış | 63–66 | 2:38 | yarım tarama 2 ölçü | "Ben hâlâ varamadım" **a cappella** |
| Çıkış | 67–68 | 2:48 | kanca figürü, Em tutuş | sadece gitar |

İlk vokal 0:05 (hitlerin ortancası 0:17), ilk nakarat 0:31 (hitlerin ortancası 0:32).

## Ses

**Bu sürümdeki sesler (`araclar/uretim.py`):**
- **Gitar:** FreePats çelik telli akustik gitar örnekleri. Gerçek tutuşlarla, tel tel çalınıyor (`araclar/gitar.py`): taramada teller 6–25 ms arayla vuruluyor, aynı telde yeni nota eskisini kesiyor, tok vuruş (chuck) ayrıca sentezleniyor. Nakaratta iki gitar sağa ve sola açılıyor.
- **Klarnet:** Sadece nakarat sonrasının 4. ölçüsünde bir Hicaz cevabı. Yatak yapmıyor.
- **Alt:** Prodüksiyonda 808 (akorun kök sesi), akustik sürümde parmakla çalınan bas gitar.
- **Davul:** Sentez kick, trampet ve hi-hat; el çırpma örnekten.
- **Oda:** Kendi ürettiğimiz bir oda yankısı (konvolüsyon, RT60 ≈ 1,1 sn). Vokalde ayrı bir plaka yankısı ve vuruşa oturan delay.

**Ölçülen denge (hit referanslarıyla):**

| | 90 Hz altı | 90–300 Hz | 4 kHz üstü | Hedef |
|---|---|---|---|---|
| Ana altyapı | 0,66 | 0,17 | 0,022 | hitlerin ortancası 0,62 / 0,26 / 0,014; prodüksiyonda 90 Hz altı 0,55–0,70 |
| Akustik sürüm | 0,12 | **0,54** | 0,022 | akustik referanslar: 90–300 Hz ≥ 0,5 |

**Susturma testi:** Sadece gitarlar + rehber vokal dinlendiğinde her nakarat kıtadan yüksek mi? Evet. Gitarlar nakaratta kıtaya göre 2–4 dB, son nakaratta yaklaşık 6 dB daha yüksek. Köprü en alçak yer.

**Kaçın:** Tanınan bir şarkıdan izinsiz sample almayın. Ünlü bir şarkıcının ses taklidini kullanmayın. Telifli bir loop'u değiştirmeden kullanmayın.

## Hedef ölçüler (mix ve master)

- **Ses yüksekliği:** Önizlemeler −11 LUFS, akustik sürüm −14 LUFS. Gerçek master'da −9/−10 LUFS; Spotify zaten yaklaşık −14 LUFS'a çeker.
- **Tepe değeri:** True peak ≤ −1 dBTP. Önizlemelerde −1,4 ile −3,0 dBTP arası.
- **Vokal:** Nakaratta vokal her şeyin önünde durur. Kick'e yer açmak için 808 ve yaylılar kick vurunca kısılır (sidechain).
- **Referans karşılaştırması:** Bir BLOK3, bir Emir Can ve bir Zeynep Bastık parçasıyla aynı ses seviyesinde A/B yapın. Referans parçalar sadece kulak içindir, projeye eklenmez.

## Bu sürümün sınırı

Önizlemelerde en ucuz duyulan şey rehber vokal: konuşma sentezinden nota nota üretildi, robotik. Sadece ritmi ve hece yerlerini göstermek için var. Asıl kalite iki şeyden gelecek:
1. **Senin sesin.** `vokal_isle.py` ile hizalanır ve doğal akort edilir.
2. **Gerçek gitar.** Bu düzeni gerçek bir gitarla kaydetmek (sen ya da bir gitarist) örnek tabanlı gitardan her zaman daha canlı olur. `gitar.md` bunun için yazıldı. Son mix ve master için bir mühendise para ayırmak da kaliteyi en çok artıracak harcama.

## Dosyalar

- **Önizlemeler (`onizleme/`):** Sadece fikir vermek için, hazır şarkı değil.
  - `orijinal_rehber_vokal.mp3`: Sözler rehber vokalle söyleniyor. **Ritmi ve hangi hecenin hangi vuruşa düştüğünü buradan öğren.** Perde ölçüldü: 336 notanın hepsi doğru perdede, ±50 cent içinde (`../araclar/perde_kontrol.py`).
  - `orijinal_altyapi.mp3`: Melodisiz altyapı. **Bunun üstüne telefona söyle**, sesini test et.
  - `akustik_altyapi.mp3`: Akustik sürüm taslağı (gitarlar, bas gitar, klarnet, hafif yaylı; davulsuz). Resmî sped-up yerine çıkacak ikinci sürüm budur (`tiktok.md` §5).
  - `tiktok/`: TikTok'ta kullanılacak 5 anın klipleri, vokalli ve altyapılı. Hangisinin ne için olduğu `tiktok.md`'de.
  - `prova.html`: Karaoke prova sayfası. Heceler vuruşla birlikte yanıyor, rehber vokal açılıp kapanabiliyor, TikTok anlarına tek tıkla gidiliyor.
- **`gitar.md`:** Akor kâğıdı. Kapo 3, tutuşlar, tarama kalıpları, parmak tabları, bölüm bölüm çalış.
- **`sozler.md`:** v5 sözleri, ajan kontrollerinin bulguları, her bölümün gerekçesi ve senin hayatınla değişecek yerler.
- **`tiktok.md`:** Hangi anlar kullanılacak, hangi videolar çekilecek, yayın sırası, 12 haftalık tohumlama planı.
- **`zamanlama_orijinal.json`:** Her hecenin saniye cinsinden başlangıcı, bitişi ve notası. Prova sayfası, klipler ve vokal işleme bu dosyayı kullanıyor.
- **MIDI (`midi/`):** DAW'a sürükle, her parçaya kendi sesini ata. `orijinal_melodi`, `_akor`, `_bas`, `_davul`, `_riff` ayrı ayrı; `_tum` hepsi bir arada, `_altyapi` melodisiz. Davul kanalı GM düzeninde (36 kick, 38 trampet, 39 el çırpma, 42 kapalı hi-hat).
- **Araçlar (`../araclar/`):**
  - `sarki01.py`: Sözler, melodi, akorlar, yapı ve hece eşlemesi. MIDI, zamanlama ve rehber vokal üretir.
  - `gitar.py`: Gitar çalma motoru: tutuşlar, kapo, tarama ve parmak kalıpları.
  - `oda.py`: Yankı için oda ve plaka dürtü tepkisi üretir.
  - `uretim.py`: Altyapıyı, rehberli mix'i ve akustik sürümü üretir. Son argüman olarak yarım ses verilirse (ör. `+2`) altyapıyı o tonda üretir. Örnekleri `ornekleri_indir.sh` indirir, lisanslar `../LISANSLAR.md`'de.
  - `tiktok_klipleri.py`: TikTok anlarını satırlara göre keser.
  - `prova_veri.py`: Prova sayfasının verisini üretir.
  - `perde_kontrol.py`: Rehber vokalin ya da senin kaydının perdesini notalarla karşılaştırır.
  - `vokal_isle.py`: Senin kaydını şarkıya hizalar, tonunu bulur, doğal akort eder (yalnızca belirgin kayan notalar), efekt verir, altyapıyı senin tonunda üretip karıştırır ve satır satır rapor yazar.

**Sıra:** `sarki01.py` → `uretim.py` → `tiktok_klipleri.py` → `prova_veri.py`.
