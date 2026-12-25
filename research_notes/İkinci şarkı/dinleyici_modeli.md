# Dinleyici modeli: insan puanıyla eğitilmiş bir modelle hitleri ve taslağımızı kıyaslama (25 Aralık)

**Araç:** [audiobox-aesthetics](https://github.com/facebookresearch/audiobox-aesthetics) (Meta, CC BY 4.0). Dört puan verir: keyif, yapım kalitesi, karmaşıklık, kullanışlılık (1-10). Kod: `muzik/araclar/dinleyici_puani.py`.

**Veri:** liste şarkılarının 59 önizlemesi; ayrıca aynı kesitlerin vokalsiz hali (Demucs). Hepsi aynı ses yüksekliğine getirildi.

## Bulgular
1. **Hit tahmini yapmıyor.** Listedeki sırayla puan arasında ilişki yok (keyif −0,11; yapım kalitesi 0,22; karmaşıklık 0,01). 1. sıradaki şarkıyı 100. sıradakinden ayıramıyor. Yalnız kendi sürümlerimizi kıyaslamak için kullanılır.
2. **Müziğimiz hitlerden seyrek.** Vokalsiz karşılaştırmada karmaşıklık hit ortancası 6,09 (alt onda bir 5,70); bizim nakarat 5,57. Keyif puanı hitlerin %30'luk diliminde kalıyordu.
3. **En çok işe yarayan ek, satır aralarında yürüyen keman ezgisi.** Son nakaratta tek tek kapatıldığında keyif puanını en çok düşüren katman bu oldu (−0,23). Tef ve pizzicato neredeyse hiç etkilemedi.
4. **İki karşı ezgi birbirini yiyor.** Kemanla aynı anda çalan uzun klarnet notaları kapatılınca puan çok az arttı (+0,06; anlamlılık sınırının altında). Klarnet müzikal gerekçeyle geri çekildi: bir bölümde tek karşı ezgi olsun.
5. **Yeni düzenin müziği üç bölümde de eskisini geçti** (keyif +0,29, +0,24, +0,22; aynı pencereler). Seyreklik neredeyse değişmedi (+0,05 ile +0,17). Geçici robot ses eklenince fark kayboluyor; vokalli sonuç gerçek kayıtla yeniden ölçülmeli.

## Yöntem hatası (düzeltildi)
İlk ölçüm kısa kesitlerin sonunu sessizlikle dolduruyordu; bu, kısa kesitlerin puanını düşürüp "son nakarat en zayıf bölüm" gibi yanlış bir sonuç verdi. Pencereler artık sona dayanıyor. Yukarıdaki sayılar düzeltilmiş ölçümden; yalnız 3. ve 4. maddeler tek bir bölümde, master öncesi karışımda yapılan katman denemesinden.

## Sınırlar
- Model Türkçe pop için eğitilmedi; makam ve tavır hakkında bilgisi olduğunu gösteren bir şey yok.
- Demucs hitlerin arka vokalini müzik kanalına sızdırabilir; bu, hitlerin karmaşıklığını olduğundan yüksek gösterebilir.
- 0,1'in altındaki farklar anlamlı sayılmaz. Son karar kulakta.
