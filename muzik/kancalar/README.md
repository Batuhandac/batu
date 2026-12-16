# Kanca seçimi (v6): hikâye değil, tek cümle

"Varınca Yaz" sarmadı. Sözü kıtalarda bir hikâye anlatıyordu (parti → taksi → yazmadı → grupta "vardım"), sen de hikâyenin kendisini beğenmedin. Bu klasör bir sonraki adımı tutuyor: önce nakaratı (kancayı) seçiyoruz, şarkıyı sonra onun etrafına kuruyoruz.

Dinleme sayfası (karşılaştırmalı, söz akışlı): "Kanca seçimi" artifact'i. Demolar `demo/` klasöründe.

## Veri: Türkçe hitler hikâye anlatmıyor

Spotify Türkiye günlük listesinin ilk 60 şarkısının sözlerine baktım (14 Aralık 2026, 56 şarkının sözü bulundu):

| Ölçü | Hitler (medyan) | Bizim v5 |
|---|---|---|
| Geçmiş zamanlı anlatı satırları | %39 | %86 |
| Kanca satırının tekrarı | ~4 kez | 3 |

- **Kanca tek bir duygu cümlesi.** "Sen"e ya da "ben"e söyleniyor, şimdiki zamanda, emir ya da soru kipinde. Birine atılabilir, story altına yazılabilir. Örnekler: "Kusura bakma, özledim ama söyleyemiyorum", "Döndüm yine sana, sana", "Sensiz daha iyi", "Bu gece bensiz uyuyamadın di mi".
- **Başlık kancanın kendisi.** 1–4 kelime, şarkıda 4–10 kez geçiyor, çoğu zaman ikileniyor ("sana, sana", "geri ver, geri ver").
- **İmgeler beden ve duygu dilinde, deyimli.** Göz, kalp, yara, uykusuz gece. Taksi, telefon gibi somut eşya az.
- **Çelişki satırı sık.** "Rüya gibiydin, kâbuslarım oldun" gibi, ama ilk duyuşta anlaşılıyor.

## Nasıl seçildi

1. **Fikir üretimi.** İki ajan ayrı açılardan kanca fikri üretti: biri derlemdeki hitlerden yola çıktı, biri sokak ağzından. Ben de dört fikir ekledim. Toplam 30'dan fazla adaydan 16'sı ve karşılaştırma için şimdiki "Varınca Yaz" nakaratı kısa listeye girdi.
2. **Başlık taraması** (lrclib ve web araması):

   | Başlık | Durum |
   |---|---|
   | Canın Sağ Olsun | Semicenk & Rast hiti, elendi |
   | Biz Neyiz? | Melis Fis'te aynı ad, aynı tema |
   | Kolay Gelsin | Ceza'da ve Erdem Kınay ft. Bengü'de aynı ad var |
   | Neyse | UZI & Dardan'da aynı ad var |
   | Hayırdır | Birçok şarkıda var |
   | Utanmasam, İlk Ben Yazmam, Dön Demiyorum, Gitsene | Boş |

3. **Kör panel.** 17 adayın her biri başlık + 3 satır olarak, gerçek hitlerden 12 kancayla karıştırıldı. Üç farklı okuyucu, kimin hangisi olduğunu bilmeden puan verdi: 19 yaşında TikTok'çu bir erkek, 23 yaşında story'ye şarkı koyan bir kadın ve bir label A&R'ı. Sorular: kaydırmayı durdurur mu, birine atar mı, akılda kalır mı, ne kadar yapay kokuyor. Sonuçlar `panel_sonuc.json` dosyasında (sadece başlık ve puan; gerçek şarkıların sözü depoya konmadı).

| Sıra | Kanca | Ortalama | 19 y. erkek / 23 y. kadın / A&R | Yapaylık (düşük iyi) |
|---|---|---|---|---|
| 1 | Kolay Gelsin | 7.9 | 7.0 / 8.0 / 8.7 | 4.7 |
| 2 | Biz Neyiz? | 7.7 | 8.3 / 7.7 / 7.0 | 4.3 |
| 3 | Utanmasam | 7.6 | 6.0 / 8.7 / 8.0 | **2.3** |
| 5 | Varınca Yaz (şimdiki) | 7.4 | 8.0 / 5.7 / 8.7 | 4.0 |
| 6 | İlk Ben Yazmam | 7.3 | 8.0 / 7.3 / 6.7 | 4.0 |
| — | Gerçek hitlerin ortalaması | 4.1 | | 3.5 |

**Dürüst not:**
- **Kâğıt üstünde okumak hit olup olmayacağını söylemiyor.** BLOK3'ün gerçek hitleri "Kusura Bakma" (3.2) ve "Kırgınım" (2.4) en alttan çıktı. Gerçek hitleri melodi, tekrar ve ses taşıyor; o yüzden bu panel sadece eleme içindi. Bizim kancalar kâğıtta "zekice" durduğu için öne çıkıyor; bu tek başına iyi bir işaret değil.
- **Okuyucular yapay zekâ ajanları.** Asıl test senin kulağın, sonra da sözü başlığını söylemeden 3–5 arkadaşına atmak.
- **"Varınca Yaz" nakaratı kâğıtta kötü değil.** Seni sarmayan şey kıtalardaki hikâyeydi; yeni şarkıda kıtalar hikâye olmayacak.

## Demodaki üç kanca

Hepsi aynı altyapının ilk nakaratı ve nakarat sonrası, toplam 12 ölçü (Gm F Eb D7 ×2, sonra Ebmaj7 Dm7 Ebmaj7 D7). Melodiler `kancalar_v6.json` dosyasında. Biçim `sarki01.py` ile aynı: notalar yazılan oktavda, rehber ses bir oktav aşağıdan söylüyor. Söylenen hâl köşeli parantezde.

**1. Utanmasam** (önerim). Başlık boşta; panelde en az yapay duran söz bu; A&R "genç erkek sanatçıya biçilmiş" dedi.

| Satır | Söylenen hâl |
|---|---|
| Utanmasam "dön" diyeceğim | [diycem] |
| Gururum var, bir de sen varsın | [bi' de] |
| Utanmasam, utanmasam | |
| Utanmasam ağlayacağım | [ağlıycam] |
| *Ama utanıyorum işte* | [utanıyom] |
| *Sen de biraz utan be* | |

Son satırda kırılgan ses tavra dönüyor. TikTok'ta ikinci bir kanca olarak kullanılabilir.

**2. Kolay Gelsin.** Panelde birinci, hazır bir TikTok biçimi var. Riski: aynı adda iki şarkı var, "fazla hesaplı" bulan okuyucu da oldu.

| Satır | Söylenen hâl |
|---|---|
| Beni unutacakmışsın, kolay gelsin | [unutcakmışsın] |
| Kolay gelsin, kolay gelsin | |
| Ben de denedim, bilirim, olmuyor | [olmuyo] |
| Kolay gelmiyor ama… kolay gelsin | [gelmiyo] |
| *Sen de dene bakalım* | |
| *Kolay gelsin* | |

**3. İlk Ben Yazmam.** İnatlaşmanın kendisi. "Varınca Yaz"daki telefon dünyasını hikâyesiz devam ettiriyor.

| Satır | Söylenen hâl |
|---|---|
| İlk ben yazmam, biliyorsun | [biliyosun] |
| Sen de yazmazsın, biliyorum | [biliyom] |
| İkimiz de bekliyoruz | [bekliyoz] |
| İkimiz de uyumuyoruz | [uyumuyoz] |
| *Çevrim içisin, görüyorum* | [görüyom] |
| *Ben de, ben de* | |

## Rehber ses

`araclar/sarkici.py` (Piper Türkçe erkek sesi + WORLD vokoder) MBROLA'nın yerine geçiyor. Ölçümler:

- **Perde.** Demodaki 146 notanın 145'i ±50 cent içinde, biri sessiz kalan kısa bir hece. Tam şarkıda 302 notanın 297'si içinde; kalan 5'i ünsüzler arasındaki kısa "ı"lar.
- **Anlaşılırlık.** Konuşma tanımayla (Whisper small) satır satır ölçtüm. Uzun notalarda "nınını" titremesi ve "gel"in g'sinin kaybolması bulundu ve düzeltildi. Ama bu ölçü şarkıda gürültülü: insan kulağı daha iyi anlıyor, makine bazı satırları hâlâ karıştırıyor.
- **Lisans.** Ses modeli ticari olmayan kullanım için (CC BY-NC-SA 4.0), yani sadece prova. Son vokal senin sesin olacak. Ayrıntı: `../LISANSLAR.md`.

Demoları yeniden üretmek için:

```
python3 araclar/uretim.py sarki-01-varinca-yaz /tmp/gecici <ornekler>      # altyapı (bir kez)
python3 araclar/kanca_demo.py kancalar/kancalar_v6.json /tmp/gecici kancalar/demo
```

## Sıradaki

Sen bir kanca seçince kıtaları yazacağım. Hikâye anlatmayacaklar; aynı cümlenin etrafında dönen, şimdiki zamanda anlar olacaklar. Sonra tam şarkı, akorlar, TikTok anları ve kendi sesinle kayıt gelecek. Hiçbiri sarmazsa listede 14 aday daha var.
