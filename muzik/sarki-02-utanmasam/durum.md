# Utanmasam: nerede kaldık

23 Aralık 2026. Şarkı **askıda**: ikinci şarkı bitince ikisi aynı anda yayınlanacak. Belki yayından önce bir tur daha düzeltilir.
Son dinlenen ve "genel olarak iyi" denen sürüm: **v19**.

## v19'da olan

- Düzen: 2. nakarattan sonra 8 ölçülük klarnet solosu (Türk klarneti üslubunda, süsler çeşitli, sonu kalın perdede, köprüdeki "Büyük konuştum"a bağlanıyor). Şarkı yaklaşık 3:24.
- Altyapı: sade/akustik sürüm, kısa telefon sonu (iki titreşim, açılış; "Alo?" yeri boş).
- Karışım: nakarat sonrası ve kapanıştaki "Ah"lar kısıldı; ses ve müzik aynı kısa odadan geçiyor, üstüne hafif karışım sıkıştırması. İlk 22 saniyenin sesi olduğu gibi bırakıldı.
- Yayın ölçüleri teslim kontrolünden geçti (`araclar/teslim_kontrol.py`).

## Yayından önce açık işler

1. **"Alo?" kaydı** (iyileşince): 5 deneme, ağızdan 30 cm, aralarda 2 sn. Gelince telefon sonuna yerleşecek.
2. **Ritim:** bazı yerlerde ses vuruştan bağımsız, düz yazı gibi akıyor. Otomatik düzeltme denendi, uygulanmadı: ses çok bağlı söylendiği için hece başları güvenilir ölçülemedi (üç yöntem birbirini tutmadı). Kullanıcı yerlerin saniyelerini verecek, tek tek elle düzeltilecek.
3. İsteğe bağlı tekrar kayıtlar: "Bi' utanmasam" girişi, "Sen de bakıyor musun", "Büyük konuştum", "Kapına gelicem".
4. Söz soruları: "arıycam" mı "arıcam" mı; 19. satır "geçen sene" mi "geçen gece" mi; "gibiii" uzatması.
5. `yayin_plani.md` içindeki zamanlar solodan önceki düzene göre: 2:18'den sonrası yaklaşık 20 sn ileri kayacak.
6. Enstrümantal (sahne, TikTok) son altyapıdan yeniden çıkarılacak; daha önce gönderilenlerde baştaki cızırtı var.
7. Dağıtıcı yapay zekâ kullanımını sorarsa doğru cevap verilecek: söz ve müzik düzenlemesi yapay zekâ yardımıyla yapıldı, vokal sanatçının kendi sesi (akort ve zamanlama düzeltmeli).
8. Künye: örnek kaynakları ve atıf zorunlulukları `../LISANSLAR.md`'de.

## Dosyalar

Ses kayıtları, vokal, altyapı ve karışım reçeteleri çalışma klasöründe; depo herkese açık olduğu için depoya girmez. Kod `muzik/araclar` altında (`hype.py`, `klarnet_turk.py`, `teslim_kontrol.py` …).
