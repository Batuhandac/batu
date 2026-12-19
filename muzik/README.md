# Proje: Damar House

**Konsept:** Arabeskin kalbi, kulübün ritmi. Kırmızı ışıkta iki gerçek insan.
**Motto:** Ağlaya ağlaya dans.

**Not (v4):** İstediğin harmana göre (Emir Can, Zeynep Bastık, Çakal, BLOK3) ilk şarkı gitar merkezli kuruldu: tek gitarla çalınabiliyor, Spotify sürümü altına davul ve 808 ekliyor. Kulüp ritmi şarkı tutarsa remix olarak gelecek. Proje adı ve motto bu yöne hâlâ uyuyor mu, birlikte bakalım.
**Hedef:** Spotify Türkiye'de önce Top 200, sonra Top 50, ardından sahne davetleri. Strateji ve verinin tamamı: [`../reports/Türkiye Top 50 hızlı çıkış stratejisi.md`](../reports/Türkiye%20Top%2050%20hızlı%20çıkış%20stratejisi.md)

## Klasörler

| Klasör / dosya | İçerik |
|---|---|
| [`kurulum.md`](kurulum.md) | Bilgisayara ne kurulacak: ücretsizler önce |
| [`sarki-01-varinca-yaz/`](sarki-01-varinca-yaz/) | İlk single "VARINCA YAZ": sözler, özgünlük kontrolü, prodüksiyon planı, AI demo rehberi, MIDI, rehber vokal, önizlemeler ve prova sayfası |
| [`kancalar/`](kancalar/) | Kanca seçimi: neden hikâye değil tek cümle, üç kancanın demosu, 25 ilk hitin ortak özellikleri, söz yazarı teknikleri |
| [`sarki-02-utanmasam/`](sarki-02-utanmasam/) | "UTANMASAM" tam şarkı taslağı: sözler, akorlar (üç ton), özgünlük taraması, denetim raporu (`denetim.md`), MIDI, iki tonda önizleme |
| [`araclar/`](araclar/) | Taslak müziği, rehber vokali ve önizlemeleri üreten betikler; perde ölçer; sözü hitlerle (`soz_olc.py`) ve gerçek konuşmayla (`konusma_olc.py`) ölçen betikler; ikinci kulak ve ikinci okuyucu olarak Gemini'ye soru soran `gemini_sor.py`; BLOK3 / Çakal / Poizi çizgisindeki hype düzenini kuran `hype.py` ve onun sentez seslerini (808, davul, telli, pad, efekt, telefon sesleri) üreten `sesler.py`; rehbere ve senin kaydına aynı stüdyo işlemlerini uygulayan `studyo.py` (vokal sürme, doygunluk, satır sonu yankıları, son nakaratta çift kayıt, söz bandı oyuğu); notayı kâğıt üstünde ölçen `nota_olc.py`; vurguyu, nefesi, akoru ve ses aralığını denetleyen `denetim.py`; miksi 84 hit önizlemesiyle karşılaştıran `karisim_olc.py`; kayıtları kanallara ayırıp ölçen `dinle/` (vokalin altyapıya göre yerini 117 hitle karşılaştıran `dinle/vokal_olc.py`, hit vokallerinin perdesini ve rengini ölçen `dinle/vokal_perde.py` ve `dinle/vokal_bant.py` dahil); prova sayfasından ses ve hikâye gönderme kutusu ile gelen dosyayı açan betik (`prova_sayfasi/`) Çok tekrarlı kayıttan satır seçme (`kayit_sec.py`), yayın dosyası kontrolü (`teslim_kontrol.py`) ve kayıt için REAPER projeleri yazan `reaper_proje.py` ile kayıtta sözü karaoke gibi akıtan `reaper_karaoke.py`; hoparlörden mikrofona sızan altyapıyı silen `sizinti.py` (bilinen altyapıyla yankı giderme, isteğe bağlı Demucs ayrıştırma). |
| [`../research_notes/Yapanlar nasıl yapıyor/`](../research_notes/Yapanlar%20nas%C4%B1l%20yap%C4%B1yor/README.md) | Ersay Üner ve öteki yazarlar nasıl yazıyor, müziği kim yapıyor (künyeler, prodüktörler), hitler nasıl duyuluyor (81 şarkının ölçümü); v5 buna göre yapıldı. Yayından önce bakılacak 18 ölçüt ve iki yeni hit cetveli: `yayin_oncesi.md` |
| [`../research_notes/Önce konuşma/`](../research_notes/%C3%96nce%20konu%C5%9Fma/README.md) | İnsanlar nasıl ve ne konuşuyor, hitler konuşmadan nerede ayrılıyor, hit yazanlar kelimeyi nasıl buluyor; v4 sözü buna göre yazıldı |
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
| 7. Mix ve master | Ekip, gerekirse dışarıdan bir mühendis | Ana ve akustik master'ları |
| 8. Yayın | Distribütör + Spotify pitch (en geç 7 gün önce) | Cuma çıkışı |

## Şimdi: "Utanmasam" (16 Aralık akşamı)

İlk şarkının hikâyesi sarmadı; yön değişti. Listedeki hitler hikâye anlatmıyor, tek bir cümlenin etrafında dönüyor (`kancalar/README.md`). Yeni şarkı bu kurala göre kuruldu.

**17 Aralık:** Söz dördüncü kez yazıldı (v4). Bu kez önce araştırma yapıldı: gerçek konuşma nasıl, hitler ondan nerede ayrılıyor, hit yazanlar kelimeyi nasıl buluyor ([`../research_notes/Önce konuşma/`](../research_notes/%C3%96nce%20konu%C5%9Fma/README.md)). Sonuç: söz, sanatçının konuşurken ağzından çıkan cümlelerden toplanıyor. O yüzden listenin ilk maddesi artık şu:

**17 Aralık, ikinci tur:** Yalnız söze bakılmıştı; bu kez şarkıların sesi ölçüldü ve yapanların nasıl yaptığı araştırıldı ([`../research_notes/Yapanlar nasıl yapıyor/`](../research_notes/Yapanlar%20nas%C4%B1l%20yap%C4%B1yor/README.md)). Taslak v5 oldu: davul 2 ve 4'te, nakarat iki kat sık söyleniyor, çalgılar azaldı ve geriye çekildi. Söz aynı; nakarattan yalnız "kapına" çıktı.

**17 Aralık, üçüncü tur (v6):** v5'i dinleyip dört satır düzelttin ("Utanmasam sevicem", "ama bi' türlü geçmedi", "elimde telefonum", "şu tuşa") ve iki şey söyledin: "Utanmasam" çok tekrar ediyor, kıtalar TikTok için atlanmamalı. Dört satır aynen girdi, aynı mantık şarkının kalanına uygulandı: başlık 30 yerine 10 kez geçiyor, nakarat dört satır oldu, kıtalar uzadı ve her beyit tek başına kesilebiliyor. Ayrıntı: `sarki-02-utanmasam/sozler.md`.

**17 Aralık, dördüncü tur (v7):** v6 için iki şey söyledin: ne yaşadıkları ve neden utandığı belli değil; "-yom" diye söylemiyoruz. Poizi, BLOK3 ve Çakal'ın 34 ayrılık şarkısında bağlamın nasıl verildiğine baktım (`research_notes/Yapanlar nasıl yapıyor/baglam.md`): çoğu ne olduğunu tek düz cümleyle söylüyor, yanına somut bir ayrıntı koyuyor. Söze bu eklendi ("O gece 'arama' dedim, kapıyı çarpıp çıktım", "Küsünce hep sen arardın", "Tokan hâlâ bileğimde"), "-yom" söyleyişleri kalktı. Bu turda önizleme iki tonda: Sol ve Mi minör.

**17 Aralık, beşinci tur (v8):** v7 için "hikâye fazla özel; bölüm girişleri vurucu olsun; insanlar 'bunu bi' ben yaşadım' sansın, satırları story'ye yazabilsin" dedin. Aynı 34 şarkıya bu kez ayrıntının ne kadar özel olduğuna bakarak döndüm: ilişkinin süresini sayıyla söyleyen, sevgilinin adını veren yok; ayrıntılar herkeste olan şeyler (içki, sigara, fotoğraf). v7'nin özel satırları ("O gece…", "İki yıl", "Tokan…") çıktı; yerlerine herkesin kimseye söylemeden yaptığı şeyler geldi ("Engeli kaldırdım, belki yazarsın diye", "Sokağından geçiyorum, 'yolum düştü' diye", "Sen de bakıyor musun eski fotoğraflara?"). Her bölümün ilk satırı tek başına bir cümle.

**17 Aralık, yön kararı:** "Böyle amatör çok örnek vardır, onlardan olmak istemiyorum" dedin. Saydım (`kancalar/ilk_hitler.md`, ek): 13 hit adını toplam 738 sanatçı kullanmış, 699'u dinlenmiyor. Ayıran söz değil; söyleyenin kendi sesi ve hikâyesi, arka arkaya çıkan şarkılar, ödünç kitle. Robot sesle söz üstünde daha fazla tur atmak bunu değiştirmez. İki seçim yaptın: nakaratı sen söyleyeceksin, kıtalar senin gerçek hikâyenden yazılacak.

**17 Aralık, denetim (v9):** "Benim görmediğim yönler de olabilir; en ufak her şeye bak" dedin. v8 baştan sona denetlendi: üç ayrı okuyucu, on dört ölçüm (`sarki-02-utanmasam/denetim.md`). 21 kusur düzeltildi. Sözde beş yer değişti (saat söyleyen satır, nakaratla çelişen satır, kafiyesiz ikinci kıta, son nakaratta tek kelime); senin dört satırına dokunulmadı. Ezgide vurgular düzeldi ("ka-pı-NA", "HİÇ-bi' şey"), nefes yerleri açıldı, nakarat kıtanın üstüne çıktı. Mikste orta bant, genişlik ve nakaratın büyümesi hit bandına girdi; 4. vuruştaki trampet artık duyuluyor. Açık kalan üç şey sende: sesin, hikâyen, kulağın.

Nakaratın ezgisi biraz değişti; kayıttan önce yeni rehberle bir iki kez dinle (`sarki-02-utanmasam/gitar.md`, "v8'den farkı").

**18 Aralık, ilk kayıt:** Prova sayfasındaki "Sesini gönder" kutusundan ilk kayıt geldi (nakaratın ilk iki satırı). Tempo yerinde; melodi Mi minörün bir oktav altından söylenmiş, o yükseklik fazla kalın. Arası için sayfaya iki kalın ton eklendi (Do minör, La minör; `araclar/prova_sayfasi/README.md`). Kayıt, demo ve ölçümleri depoda değil, prova sayfasında.

**18 Aralık, v10:** Sayfadan yazdığın cümleyle nakaratın son iki satırı değişti: "Utanmasam sevicem seni eskisi gibi / Gözlerine bakıcam, hiçbi' şey olmamış gibi". İki satıra birer nota eklendi; rehber vokal dört tonda yeniden söylendi (390/390 nota). "Eskisi gibi" BLOK3'ün "Çok Güzel Gülüyorsun" nakaratında da geçiyor; gündelik söz olduğu için kaldı, yedeği `sarki-02-utanmasam/ozgunluk.md` onuncu turda.

**18 Aralık, stüdyo vokali:** "Altyapı baskın, ses stüdyoda kaydedilmiş gibi otursun" dedin. 117 hitin vokali ayrılıp ölçüldü; rehber nakaratta altyapının 3–3,5 dB altındaydı, hitlerde ortanca 2,5 dB altında. Artık 0,5–1,5 dB altında: hitlerin sesi önde olanlarının yeri. Rehbere ve senin kaydına aynı işlemler uygulanıyor (`araclar/studyo.py`): vokal sürme, iki kademe kompresör, hafif doygunluk, satır sonu yankıları, son nakaratta çift kayıt (kanca satırının altında değil). Altyapıda orta vokale bırakıldı, her nakarat bir öncekinden büyük. Ölçümler `sarki-02-utanmasam/denetim.md` §6c.

**18 Aralık, hype düzeni:** Gitar düzeni için "fena değil ama hype bu değil; tek gitar var, prodüksiyonlu bir iş lazım" dedin. BLOK3, Çakal ve Poizi'den 19 şarkı kanallarına ayrılıp ölçüldü (`research_notes/Yapanlar nasıl yapıyor/hype_olcumu.md`) ve altyapı baştan kuruldu (`araclar/hype.py`):
- Bölümlerin hızı davul kalıbıyla değişiyor: kıta 1 yarım zaman, nakarat düz, kıta 2 drill, köprü davulsuz.
- Çalgılar: naylon gitar, saz/kanun benzeri telli, pad, pizzicato, yaylı, koro, zil, piyano, klarnet.
- Şarkının imzası telefon sesleri.
- Her nakarat bir öncekinden büyük.
- Ölçüler hit bandında.
- Önizlemeler: `sarki-02-utanmasam/onizleme/hype_*`. Gitar düzeni de duruyor; prova sayfasında ikisi arasında geçiliyor.

**18 Aralık, kaydın üstünden:** Hype sürümünü kendi sesinle dinleyip altı not verdin; sonra "bundan sonra benim kaydım üstünden gidelim, beni yönlendir" dedin.
- Yankı hitlerin seviyesine indi: BLOK3/Çakal/Poizi'de ölçüldü, kuyruğu en çok sürekli eko büyütüyordu.
- Satırlar kendi bölümleri içinde eşitleniyor: "Her gece özledim" artık kısık başlamıyor.
- "Kafam güzel yine, elimde telefonum" senin önerinle tek nefes oldu (ezgi değişti).
- Girişin "telefonla kaydedilmiş" hali araştırıldı ve üç sürüm olarak denendi.
- Birkaç satırı yeniden söylediğinde o satırlar kaydına yerleşiyor (`araclar/vokal_isle.py --sadece / --yama`).
- Ne kaydedeceğin prova sayfasındaki "Kayıt listesi"nde.
- Ayrıntılar `sarki-02-utanmasam/denetim.md` §6f. Rehber önizlemeleri bu turda yeniden üretilmedi.

**18 Aralık, aranjman:** "Aranjörlüğü ayarla; ek alet, daha iyi beat, çıkarılacak bir şey var mı" dedin. Altyapıyı Gemini'ye dinlettim, her eleştirisini 19 hit önizlemesinin kanallarında ölçtüm.
- Eklenen: nakaratın kancasından türeyen bir riff (nakarat sonralarında ve kapanışta).
- Çıkarılan: klarnet, koro, saz tremolosu, zil arpeji, drill kalıbı.
- Baştan yapılan: kick, trampet, el çırpma, hi-hat. Hitlerde kick 20–40 ms'de sönüyor; bizimki 100 ms'den uzundu.
- 808 yukarı alındı: nakarat kökleri telefon hoparlörünün vermediği bölgedeydi.
- Davul 4–5 LU gerideydi, hit bandına geldi. Limitleyici her kick'te altyapıyı çökertiyordu; kalktı.
- Riff ölçümle doğrulanamadı; kalıp kalmayacağına sen karar vereceksin.
- Ayrıntı ve sayılar: `research_notes/Yapanlar nasıl yapıyor/hype_olcumu.md` §5, `sarki-02-utanmasam/denetim.md` §6g.

**18 Aralık, sözde "taşıyan şey":** "Emir Can'ın sözlerinde bir şey var, bizde de olabilir" dedin. Onun 12 sözü ile BLOK3, Çakal ve Poizi'nin 39 şarkısı okundu (`research_notes/Yapanlar nasıl yapıyor/tasiyan_sey.md`). Bizde eksik olan tek bir nesne ve alıntılanacak tek bir görüntü. Öneri: eski sevgili rehberde "Arama" diye kayıtlı; şarkı "'Arama' arıyor" diye biter. Söze girmedi, kararını bekliyor.

**18 Aralık, ikinci bakış:** "Fena fena iyi; daha iyisi nasıl olur bir bak" dedin. Aynı 19 hitte bu kez sesin genişliğini, "ş/s" sertliğini, sesin iniş çıkışını ve davulun susup girdiği yerleri ölçtüm.
- Sesin: nakaratta iki yana açıldı, "ş/s" yumuşadı, seviyesi sıkıştırıldı, kıtalarda altı kısıldı, üstü biraz açıldı.
- Altyapı: nakaratlarda davul ve 808 iki yerde bir vuruş susuyor; davul 3 dB geri; gitar ve pizzicato kick'e yer açıyor; nakaratta gitarın altı 808'e bırakıldı.
- Ölçüm karşılığı olmadan denenenler: gerçek el çırpması katmanı, riff'in sazında süslemeler. Kulağına bırakıldı.
- Karışımın 10 hit ölçüsünden 9'u bantta.
- Senden istenen: nakaratın iki ayrı kaydı daha (iki yana açılan ses şu an tek kaydının kopyası).
- Ayrıntı: `research_notes/Yapanlar nasıl yapıyor/hype_olcumu.md` §6, `sarki-02-utanmasam/denetim.md` §6h.

**19 Aralık, söyleyiş ve patlayıcı satır:** "Bazı kelimelerde sorun var, 'geçemeeem' gibi söylüyor; vokal koçları ne diyor, hitler nasıl yapıyor bak" dedin. 66 hit önizlemesinde 229 satır sonu hece hece ölçüldü.
- Hitler satır sonunu tutuyor (0,45 sn, vurgulu olsun olmasın) ama düz tutmuyor: uzun tutulan sonların %4'ü tek perdede, %39'unda ses sonda bir perde düşüyor.
- Sebebin bir kısmı işleme zincirindeydi: nakarattaki sert tune satır sonlarını düzleştiriyordu. Düzeltildi (`vokal_isle.py --son_serbest`).
- Kalanı söyleyiş: vurgusuz biten kelimelerde (geÇEmem, GEÇmedi, Gİbi) son hece düz tutuluyor. Prova sayfasında söyleyiş kâğıdı ve yeni kayıt planı var: bölüm bölüm, her bölüm dört beş tekrar.
- Patlayıcı satır için listedeki kalıplara bakıldı (tezat, çift anlam, soru, "ama" dönüşü) ve üç aday yazıldı; öneri "Son görülmen az önce / son görüşmemiz geçen sene". Söze konmadı, karar senin.
- Ayrıntı: `research_notes/Yapanlar nasıl yapıyor/dinleme_olcumu.md` §5.2, `patlayici_satir.md`, `sarki-02-utanmasam/denetim.md` §6i.

**19 Aralık (2), v11:** "Son görülmen"i seçtin; "Annem seni sordu"yu gülerek söylemek istediğini, hep aynı olunca şarkının sıradanlaşacağını yazdın; yayında tutması için ne gerektiğini sordun.
- Söz: ikinci nakarat öncesi "Son görülmen az önce / son görüşmemiz geçen sene" oldu (`sarki-02-utanmasam/sozler.md`). Başlık sorgusu bir düzeltme getirdi: 2026'da adı "Son Görülme" olan yirmi kadar küçük kayıt var; satırın kuruluşu bulunamadı (`ozgunluk.md`, on ikinci tur).
- Söyleyiş farkları: hitler cümleden cümleye hızı ve perdeyi değiştiriyor, ses düzeyini değil (29 önizleme). Kaynaklar "performans perdeden önce" diyor, ama belgelenmiş örneklerde bu anlar şarkı başına bir iki tane. Karar: her bölümde en çok bir an, gülüş bir kez, nakarat düz. Gülüşü otomatik sayma denemesi doğrulamadan geçemedi, kullanılmadı.
- Yayın: tek gün değil 8–12 hafta. Sıra ve bu şarkının üç satırı `sarki-02-utanmasam/yayin_plani.md`'de.
- Rehber önizlemeleri bu turda yeniden üretilmedi; ikinci nakarat öncesinde eski söz duyulur.
- Ayrıntı: `research_notes/Yapanlar nasıl yapıyor/soyleyis_farklari.md`, `sarki-02-utanmasam/denetim.md` §6j.

**19 Aralık (3), şarkıyı bitirmek:** "Önce şarkıyı bir tamamen bitirelim" dedin; kimlik ve çıkış sonraya kaldı.
- Şarkı donduruldu: söz v11, altyapı "fena fena iyi" dediğin düzen, riff kalıyor, giriş normal. "Arama" seçeneği kapandı. Hepsi tek cümleyle geri açılır.
- Tek eksik kayıt: yedi dosya, yaklaşık 40 dakika. İki kez baştan sona, beş bölüm dörder beşer tur (liste: `sarki-02-utanmasam/denetim.md` §6k; prova sayfasında işaretlenebilir liste ve her bölümü tur tur çalan düğmeler).
- Kayıt gelince çalışacak hat hazır ve eldeki kayıtla uçtan uca denendi: `araclar/kayit_sec.py` tekrarları bulur, önce sözü denetler, satır satır sıralar; yakın olanlar kulakla seçilir. `vokal_isle.py` konuşulan ve gülünen kelimeye akort uygulamıyor, nakaratta başka tekrarları çift ses yapıyor, satır öncesi nefesi koruyor.
- `araclar/teslim_kontrol.py` yayın dosyasını yazar ve ölçer (gerçek tepe, kodlanmış dosyada tepe, baş ve son, mono). Bugünkü karışımda iki ölçüt kaldı (gerçek tepe, sondaki sessizlik); yazılan dosyada ikisi de geçiyor.
- Düzeltme: tepe / ortalama hitlerde MP3 önizlemede, bizde WAV'da ölçülmüştü. Aynı biçimde ölçünce karışım hitlerden biraz gevşek çıktı; master ayarı buna göre sıkılaştı (`karisim_olc.py` `HIT_BICIMI=1`, `vokal_isle.py --master_db 3.5`).
- Ayrıntı: `sarki-02-utanmasam/denetim.md` §6k.

**19 Aralık (4), kayıtlar geldi:** on bir dosya gönderdin (biri boş); üç ayrı perdede söylemişsin: La minör, Do minör, Sol minör.
- Üçü de aynı düzenle karıştırıldı; altyapı üç perdede ayrı yazıldı (aynı aranjman). Prova sayfasında üçünün ilk dakikası yan yana duruyor; Do ve La'da şarkının tamamı var, Sol'de yalnız ilk dakika.
- **Senden tek kelime bekleniyor: La, Do ya da Sol.** Ölçümler en yüksek perdeyi gösteriyor (ses daha dolu, hitlerin çoğunun söylediği yere daha yakın); kalın söyleyen hit de var ama azınlık. Karar kulağında. Sol seçilirse şarkının ikinci yarısı o perdede kaydedilecek.
- Hit vokalleri hangi perdeden söylüyor ve vokalin rengi perdeye göre nasıl değişiyor, 82 hitte ölçüldü (`araclar/dinle/vokal_perde.py`, `araclar/dinle/vokal_bant.py`); karışımın vokal ayarı artık perdeye uygun hitlerle karşılaştırılıyor.
- Araçta düzeltilenler: yeni (daha parlak) kayıt aygıtına göre vokal EQ'su (`vokal_isle.py --eq`), uzatılan satır sonunun kesilmesi (`--kuyruk`), kendi ezgisiyle söylenen kıta notalarının gama çekilmesi (`--gam_cek`), seçicinin bir nakarattaki anlaşılmayan satırın yerine öbür nakarattaki net söylenişi koyması (`kayit_sec.py`).
- Kayıt için üç not: bu aygıt öncekinden net, bununla devam; satır başına dört beş tur gerekiyor (şimdi bir ile üç arası var); kulaklığın sesini kıs ve mikrofona yaklaş (altyapı sızıyor, düzey düşük).
- Ayrıntı: `sarki-02-utanmasam/denetim.md` §6l.

- [x] **Gemini bağlandı** (18 Aralık; AI Studio anahtarı, oturum ortamında ağ sırrı). İlk iş: rehberi dinletip sözü okuttum; bulgular ve ölçümle sonucu `sarki-02-utanmasam/denetim.md` §6b. Bir bulgu doğru çıktı ve düzeltildi (rehber vokal söz bandında altyapının altındaydı). Ücretsiz katmanda yalnız hızlı modeller açık; gönderilen içerik Google'ın ürün geliştirmesine girebiliyor, bu yüzden ses kaydın ve hikâyen sen demeden gönderilmez.
- [ ] **Perdeyi seç (sıradaki tek iş):** prova sayfasında üç perdeyi dinle, tek kelime söyle: La, Do ya da Sol. Kalan kayıt listesi seçime göre çıkacak.
- [x] ~~Bitiş kaydı:~~ 11 dosya geldi (19 Aralık; üç perdede). Eski liste La minörde yedi dosyaydı: TAM1, A, B, C, D, E, TAM2.
- [ ] **Ezgi için kulak kontrolü:** nakaratı mırıldanarak arat (Google "şarkı ara"); başka şarkı çıkarsa söyle.
- [x] ~~İkinci kayıt:~~ geldi (bütün şarkı, La minör). Eski madde: Do minör ve La minörü nakaratta dene, rahat olanında dört satırı açık sesle (mırıldanmadan) iki üç tur söyle, sayfadan gönder. `araclar/vokal_isle.py` hizalıyor, tonu buluyor, kayan notaları düzeltip altyapıyla karıştırıyor. Kayıt ve ondan çıkan dosyalar depoya girmez.
- [x] ~~Nakaratı telefona söyle (20 saniye).~~ İlk kayıt geldi.
- [ ] **Hikâyeni iki üç cümleyle anlat** (prova sayfasındaki "Hikâyeni yaz" kutusundan; metin depoya girmez): ne oldu, utanmasan ona ne derdin, onu hatırlatan saçma bir şey var mı? Kıtalar senin cümlelerinle yeniden yazılacak; nakarat kalıyor.
- [ ] Prova sayfasında tonları nakaratta dene, hangisi rahat söyle (Sol, Mi, Do ya da La minör).
- [ ] `sarki-02-utanmasam/sozler.md`'yi oku. Batan satırı söyle; yalnız onu değiştiririm. Bu turda benim yazdıklarım: "Kafam güzel yine", "Sizin ordan geçemem, yolumu değiştirdim", "canım yanıyor hâlâ", son nakarattaki "Hiç gitmemiş gibi".
- [ ] Gitarın varsa `sarki-02-utanmasam/gitar.md`: Mi minörde kapo yok, barre yok.

Aşağıdaki liste ilk şarkıya ait; "Utanmasam" tutarsa geçerliliğini yitirir.

## Bu hafta (16–21 Aralık)

- [ ] v5 sözlerini (`sarki-01-varinca-yaz/sozler.md`) oku. Sözler bu kez altı ajanlı kontrolden geçti; bulgular ve kör test sonuçları orada. "Senin hayatınla değişecek yerler"deki dört soruyu cevapla: sahne, yol kaç dakika, o gece kafandan geçen bahaneler, kızın "vardım"ı nereye yazdığı.
- [ ] Sözleri 3–5 arkadaşına, şarkı olduğunu söylemeden mesaj olarak at: "Bu satırlardan hangisi sana yapay geliyor?" Asıl kör test bu.
- [ ] `onizleme/prova.html` ile rehber vokali dinle, ritmi ondan öğren.
- [ ] Gitarın varsa `sarki-01-varinca-yaz/gitar.md`'yi aç: kapo 3, barre yok. Nakaratı (Em D C B7) çalarak söyle.
- [ ] `sarki-01-varinca-yaz/tiktok.md`'yi oku, `onizleme/tiktok/` kliplerini dinle. Altı andan hangisi sana en çok "bu ben" diyor?
- [ ] Telefona 2–3 dakika gerçek bir ayrılık hikâyesi anlat (söz değil, sohbet). Satırları senin cümlelerinle değiştireceğiz.
- [ ] `kurulum.md`'nin 1. bölümünü kur.
- [ ] Elektrocu arkadaşla konuş: tam olarak ne çalıyor, hangi programı kullanıyor?
- [ ] İsim kısa listesine bak ve oyla (aşağıda).

**Ses:** Bu adım öne alındı (yukarıda, 17 Aralık yön kararı). `araclar/vokal_isle.py` kaydı hizalar, tonunu bulur, doğal akort eder ve altyapıyla karıştırır; çıktıyı depo dışına yazar. Kancayı 3 tonda deneyeceğiz (şimdiki, −2, +2); gitarda sadece kapo değişir.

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
