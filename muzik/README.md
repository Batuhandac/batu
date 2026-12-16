# Proje: Damar House

**Konsept:** Arabeskin kalbi, kulübün ritmi. Kırmızı ışıkta iki gerçek insan.
**Motto:** Ağlaya ağlaya dans.
**Hedef:** Spotify Türkiye'de önce Top 200, sonra Top 50, ardından sahne davetleri. Strateji ve verinin tamamı: [`../reports/Türkiye Top 50 hızlı çıkış stratejisi.md`](../reports/Türkiye%20Top%2050%20hızlı%20çıkış%20stratejisi.md)

## Klasörler

| Klasör / dosya | İçerik |
|---|---|
| [`kurulum.md`](kurulum.md) | Bilgisayara ne kurulacak: ücretsizler önce |
| [`sarki-01-varinca-yaz/`](sarki-01-varinca-yaz/) | İlk single "VARINCA YAZ": sözler, özgünlük kontrolü, prodüksiyon planı, AI demo rehberi, MIDI, rehber vokal, önizlemeler ve prova sayfası |
| [`araclar/`](araclar/) | Taslak müziği, rehber vokali ve önizlemeleri üreten betikler; perde ölçer |
| [`../research_notes/Tek şarkı analizi/`](../research_notes/Tek%20şarkı%20analizi/) | Listedeki şarkıların söz, tempo ve yapı analizi; sanatçıların çıkış hikâyeleri. Sözler bu kurallara göre yazılıyor. |
| [`yazarlik/`](yazarlik/) | Tarihli söz taslakları, ses notları, prompt'lar. "AI mı?" sorusuna kanıt ve MESAM kaydı için |

## Her şarkının yolu: AI + insan

| Adım | Kim | Çıktı |
|---|---|---|
| 1. Söz | Birlikte: taslağı ben yazarım, gerçek hikâye ve son söz sende | `sozler.md` |
| 2. Rehber müzik | Ben: tempo, makam, akorlar, melodi, davul; MIDI ve önizleme | `midi/`, `onizleme/` |
| 3. AI demo | Sen: Suno ya da kendi sesinin ses dönüştürmeden geçmiş hali | 2–3 demo versiyonu |
| 4. Kanca testi | Sen: TikTok ve Reels'ta 7–15 saniyelik klipler, 18:00–21:00 arası | Kazanan kanca |
| 5. Gerçek prodüksiyon | Sen ve elektrocu arkadaş: FL Studio'da, MIDI'ler iskelet olarak | Proje dosyası |
| 6. Gerçek vokal | Sen ya da bulacağımız vokalist | Ham vokaller |
| 7. Mix ve master | Ekip, gerekirse dışarıdan bir mühendis | Orijinal ve kulüp master'ları |
| 8. Yayın | Distribütör + Spotify pitch (en geç 7 gün önce) | Cuma çıkışı |

## Bu hafta (16–21 Aralık)

- [ ] Yeni sözleri (`sarki-01-varinca-yaz/sozler.md`) oku. Sondaki beş soruyu kendi hayatınla cevapla.
- [ ] `sarki-01-varinca-yaz/tiktok.md`'yi oku, `onizleme/tiktok/` kliplerini dinle. TikTok'ta kullanılacak 4 andan hangisi sana en çok "bu ben" diyor?
- [ ] `onizleme/orijinal_rehber_vokal.mp3`'ü dinle, ritmi ondan öğren (prova sayfası da var).
- [ ] Telefona 2–3 dakika gerçek bir ayrılık hikâyesi anlat (söz değil, sohbet). Satırları senin cümlelerinle değiştireceğiz.

**Son aşama (ses):** Söz, müzik ve TikTok anları onaylanınca: `orijinal_altyapi.mp3` çalarken nakaratı telefona söyle, kaydı gönder. `araclar/vokal_isle.py` hizalar, tonunu bulur, doğal akort eder ve altyapıyla karıştırır. Kancayı 3 tonda deneyeceğiz (şimdiki, +2, +4).
- [ ] `kurulum.md`'nin 1. bölümünü kur.
- [ ] Elektrocu arkadaşla konuş: tam olarak ne çalıyor, hangi programı kullanıyor?
- [ ] İsim kısa listesine bak ve oyla (aşağıda).

## İsim adayları

Seçim kuralları:
- **Aramada tek sonuç:** Uydurma bir kelime en iyisi.
- **Kolay telaffuz.**
- **Konsepti anlatsın.**
- **Kullanılabilirlik:** Spotify, Instagram ve TikTok'ta boş olsun. TÜRKPATENT'te marka sorgusu yapılsın.

| Aday | Neden | Risk |
|---|---|---|
| **DERTPİST** | Dert ve pist bir kelimede. Uydurma olduğu için aramada tek sonuç çıkar. | Yazımı ilk duyuşta biraz düşündürür |
| KIRIK PİST | Görsel ve hikâyeli | Daha önce kullanılmış olabilir |
| DAMAR KULÜBÜ | Konsepti doğrudan söylüyor | "Damar" kelimesi aramada kalabalık |
| HİCAZ | Kısa, globalde de söylenebilir | Makam adı, aramada müzik dersleriyle karışır |

Son karar sizin. İsim de, yüz de, ses de insan kimliğinin parçası.

## Açık sorular

1. Bilgisayar Mac mi, Windows mu?
2. Mikrofon USB mi, XLR mi? Modeli ne?
3. Elektrocu arkadaş elektro bağlama mı çalıyor, yoksa elektronik müzik mi yapıyor? Elektro bağlama çalıyorsa bu konsepte birebir uyuyor.
4. Şarkı söyler misin? Ses testinden sonra karar verelim: ya sen, ya bulacağımız bir vokalist.
