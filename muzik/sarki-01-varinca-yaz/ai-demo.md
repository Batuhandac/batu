# AI ile vokalli demo: iki yol

Amaç **demo**: melodiyi, tonu ve vokal rengini denemek, şarkıyı kendimize ve olası bir vokaliste dinletmek. Yayına çıkacak vokalin gerçek bir insan olmasını öneriyoruz. Gerekçesi en altta.

## Yol A — Suno: hızlı fikir avı

Suno'nun **ücretli planı** ile çalış. Ücretsiz planın çıktısı ticari olarak kullanılamıyor.

1. Suno'da "Custom" modunu seç.
2. Lyrics alanına `sozler.md`'deki sözleri bölüm etiketleriyle yapıştır: `[Intro]`, `[Verse 1]`, `[Pre-Chorus]`, `[Chorus]`, `[Post-Chorus]`, `[Verse 2]`, `[Bridge]`, `[Final Chorus]`, `[Outro]`.
3. Style alanına aşağıdakilerden birini yaz (İngilizce yazmak daha iyi sonuç veriyor):

**Ana sürüm:**
```
Turkish acoustic pop, intimate male vocal, steel-string acoustic guitar strumming with percussive slaps, 94 bpm, G minor, harmonic minor lift in chorus, deep 808 sub, soft trap hats, short clarinet answer, close dry vocal, heartbreak
```

**Akustik:**
```
Turkish acoustic ballad, solo steel-string guitar, fingerpicking verses, strummed chorus, 94 bpm, G minor, intimate male vocal, room sound, no drums
```

**Hariç tut (Exclude):**
```
rap, english vocals, heavy autotune, female vocal, trap hi-hats
```

4. Her stilden **en az 10 versiyon** üret ve aşağıdaki listeyle puanla. En iyi 2–3'ünü sakla.
   - [ ] Kanca ilk 10 saniyede geliyor mu?
   - [ ] Nakaratı bir kez dinledikten sonra mırıldanabiliyor musun?
   - [ ] "Varınca yaz demiştim" satırını bir kez duyunca aklında kalıyor mu?
   - [ ] Türkçe telaffuz doğru mu, vurgular yerinde mi?
5. Beğendiğin melodik fikirleri **not et ve kendi sesinle telefona söyle**. Suno'nun bestesini olduğu gibi kullanma. MESAM, bestesi AI'a ait kısımların besteci payını bekletiyor. Melodiyi kendin söyleyip değiştirdiğinde yazarlık sende kalır.

Stil alanına sanatçı adı yazma. Suno bunu engelliyor, üstelik taklit riski de yaratıyor.

## Yol B — Bizim melodimiz, AI ses rengi: tam kontrol

Bu yolda melodi ve söz tamamen bizden gelir, AI yalnızca ses rengini değiştirir.

1. `onizleme/orijinal_rehber_vokal.mp3`'ü dinle. Rehber vokal hangi hecenin hangi notaya ve vuruşa düştüğünü gösteriyor.
2. `orijinal_altyapi.mp3`'ü kulaklıktan çalarken sözleri kendi sesinle kaydet. Mükemmel olması gerekmiyor, doğru melodi ve doğru telaffuz yeter.
3. Kaydı **ticari kullanım lisansı olan** bir ses dönüştürme servisinde, servisin kendi lisanslı ses kütüphanesinden bir sesle dönüştür. Kits.ai bu tür servislere bir örnek.
4. Sonuç: Melodi ve Türkçe telaffuz tamamen senin, ses rengi farklı. Demo için ideal.

**Asla** gerçek bir şarkıcının klonlanmış sesini kullanma. Müslüm Gürses gibi hayatını kaybetmiş bir şarkıcının sesi de buna dahil. Hem kişilik hakkı ihlali (TMK 24–25) hem de Spotify kuralı.

## Yayın vokali neden gerçek insan olmalı

- **Sahne:** Sahnede o sesi canlı söyleyecek biri gerekiyor. Playback ya da "AI'a dudak oynatma" Türkiye'de linç sebebi oldu (Nikbinler örneği).
- **Dinleyici:** Dinleyicilerin %54'ü sevdiği sanatçının ağırlıkla AI ile şarkı yapmasını kabul edilemez buluyor. Bu oran en olumsuz yaş grubunda daha yüksek, o grup da tam olarak Top 50'nin çekirdeği olan 18–24.
- **Telif:** Yazarlık ve telif insanda kalıyor.

**İzin verilen ara yol:** Kendi gerçek vokalin üzerinde perde düzeltme, çift kayıt (double) ve armoni için AI araçları kullanmak. Bu, %45'in "kabul edilebilir" dediği kullanım.

## Kayıt tut (yazarlık dosyası)

`yazarlik/` klasörüne her deneme için tarihli olarak şunları koy: söz taslakları, telefonda söylediğin ses notları, Suno'ya yazdığın prompt'lar, DAW proje dosyaları. "Bu AI mı?" tartışması çıkarsa 24–48 saat içinde göstereceğin kanıt bunlar.
