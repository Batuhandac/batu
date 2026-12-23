# Edebiyattan söze: gündelik dilli pop sözüne taşınabilecek teknikler

Tarih: 23 Aralık 2026. Bu dosyayı bir araştırma ajanı yazdı.

**Soru:** Türk ve dünya edebiyatından, usta şarkı sözü yazarlarından gündelik dilli bir pop sözüne hangi teknikler taşınabilir, nasıl taşınır?

**Hedef:** Spotify Türkiye ilk 50'ye girecek, konuşma dilinde, kasıntı olmayan ama "bunu nasıl yazmış" dedirten bir söz.

## Yöntem ve kurallar

- **Alıntı sınırı:** Her eserden (şarkı ya da şiir) dosyanın tamamında en çok **bir** satır veya dize var. Aynı eserin başka bir yerine değinmem gerektiğinde onu kendi sözlerimle anlattım ya da tek bir sözcüğünü andım. Aynı satıra ikinci kez başvururken "bkz." ile önceki maddeyi gösterdim.
- **Şarkı sözlerinin kaynağı:** lrclib. Bağlantılar `https://lrclib.net/api/get/<id>` biçiminde.
- **Şiir metinleri:** antoloji.com sayfaları ve aşağıda bağlantısı verilen PDF'ler.
- **Künyeler:** Söz yazarını bir kaynakta doğruladıysam "Söz: X" diye, kaynağıyla yazdım. Doğrulayamadıysam yalnız seslendireni yazıp **"künye doğrulanmadı"** diye işaretledim. Rap'te sözü genellikle rapçinin kendisi yazar, ama ben bunu tek tek doğrulamadım.
- **Kendi ölçümlerim:** Kaba düzenli ifade (regex) sayımları. Veri, önceki oturumda indirilen 62 güncel liste şarkısının sözleri; elle temizlemedim.
- **Okumalarım:** "Okumam" diye işaretli yorumlar benim çıkarımım. Teknik okumayı destekleyen ikincil bir kaynak bulamadım.

**Önceki notlarda olup burada tekrarlamadıklarım:**

- [`soz_zanaati.md`](../Tek%20%C5%9Fark%C4%B1%20analizi/soz_zanaati.md) ve [`patlayici_satir.md`](../Yapanlar%20nas%C4%B1l%20yap%C4%B1yor/patlayici_satir.md):
  - tezat, tevriye/cinas, istifham, "ama" dönüşü
  - kendini ele veren satır
  - genel kalıp bükme, genel somut nesne kuralı
  - yapay zekâ kokusu işaretleri: yazı dili biçimbilimi, kaçamak sözcükler, stok dekor, gece 3 saatleri, evrensel tez satırı, eşit satır boyu, yüzü olmayan sevgili, merkez/çerçeve yankısı
  - "kader/yazılmış" ve "ağlaya ağlaya" kalıpları
- [`konusma_dili.md`](../%C3%96nce%20konu%C5%9Fma/konusma_dili.md):
  - konuşmadaki kısalmalar (bi', -cem)
  - hitap sıklıkları ve konumları
  - onay ikilemeleri
  - devrik cümle
- [`soz_sureci.md`](../%C3%96nce%20konu%C5%9Fma/soz_sureci.md): Pattison'ın "abartılmış doğal konuşma" ilkesi ve odada teknik konuşmama kuralı, Swift'in kayıt yöntemi.
- [`soz_teknikleri.md`](../../muzik/kancalar/soz_teknikleri.md):
  - nakaratta patlamalı ünsüzler
  - redif ve ek kafiyesinin ucuzluğu
  - kulak kafiyesi
- Kardeş not [`carpan_satir.md`](carpan_satir.md):
  - Swift'in "fountain pen" tarifi
  - Pattison'ın satır yeri ilkesi ve nesne yazımı (object writing)
  - Tweedy'nin kelime merdiveni

  Burada bunları yalnız tekniğe dönüştürmek için, başka örneklerle andım.

---

## Özet (8 madde)

1. **En kolay taşınan teknik "şiire yakışmayan sözcük".** Orhan Veli, Garip önsözünde bunu programa koydu: "nasır" ve "Süleyman Efendi". Bugün aynı işi "antidepresan" ve "Berber Yasin" görüyor (§1.1, §1.2). Kural: bölümde bir tane olsun ve ciddi kullanılsın.
2. **Türkçede buzdağı fiilin içinde saklanır.** Nâzım'ın "çıkardılar"ı, Ahmed Arif'in "eskittim"i, Aysel Gürel'in "On ikisinde ana"sı durumu hiç adlandırmaz. Çatı, zaman eki ve sayı bağlamı taşır (§1.3, §4.1).
3. **En acı an en sıradan cümleyle söylenir.** Carver'ın "zararsız görünen diyalog" satırına "Peki, nasıl istersen öyle olsun" karşılık geliyor. Turgut Uyar'ın otobüs cümlesi de aynı türden (§1.4, §4.2).
4. **Liste + tek ünlem.** Cansever'in masası ile Duman'ın "Eyvallah"ı aynı iskelet: somut nesneler sayılır, sonra kısa bir kapanışla kesilir (§1.6).
5. **-mış, Türkçenin hazır "fark ettim" kipi.** Aşk şarkısında en güçlü olduğu yerler:
   - ani fark etme ("canavar benmişim")
   - beklentinin yıkılması ("sandım … -mış")
   - alay ("neymişsin be abi")

   En zayıf olduğu yer kader/yazılmış kalıbı (§5.5).
6. **Deyimi kırmanın Türkçede en az altı yolu var:**
   - ters çevirmek (Şımarık)
   - gerçek anlamına döndürmek (Umrumdışı)
   - kırpmak (Öyle Kolaysa)
   - iki iç sese bölmek (Çakal)
   - dize sonunda bölmek (Sıla)
   - iki kalıbı "ama" ile çarpıştırmak (Emir Can İğrek)

   Hepsinde ortak şart, dinleyicinin deyimi ilk iki sözcükten tanıması (§5.2).
7. **Ses: ünlü uyumu ek kafiyesini bedava yapıyor, o yüzden ucuz.** Değerli olan, kökte tek ses farkıyla anlamı çeviren çiftler: sessiz/sensiz, yaranır/yaramaz, gerçek/gerçekleş (§5.1, §5.6). Sayımımda m'li ikileme ("para mara") 62 güncel şarkının hiçbirinde gerçek bir örnek olarak geçmiyor. Taze bir alan, ama alaycı tınısı var (§5.3).
8. **Dünyanın ustaları aynı iki şeyi söylüyor: tek somut ayrıntı ve doğruluk.**
   - Cohen: "the sycamore"
   - Carver: "No tricks."
   - Pattison: yedi duyu
   - Hemingway: bilmeden atlarsan "a hole in the story"

   Türk usta söz yazarları buna prozodiyi ekliyor. Şeneş'e göre şarkı "o şarkıcının elbisesi"dir ve sözleri "mektup gibi" okunabilmelidir (§3.2).

---

## 1. Türk şiiri ve düzyazısı

### 1.1 Şiire yakışmayan sözcük (Orhan Veli, Garip)

- **Ne yapar:** Duyguyu, şiirde beklenmeyen bayağı bir sözcükle yere indirir; dinleyici "bu gerçek" der.
- **Kaynak:**
  - Garip önsözü (1941): "şairanenin aleyhinde bulunmak lâzım". Önsöz, "Nasır" ve "Süleyman Efendi" kelimelerinin şiire sokulmasını "hazmedemiyenler"le alay eder. Halkın sevdiği eserlerin "en kolay anlaşılanlar" olduğunu da söyler ([turkedebiyati.org](https://www.turkedebiyati.org/?p=26246)).
  - Şiirdeki karşılığı, Kitabe-i Seng-i Mezar: "Nasırdan çektiği kadar" ([antoloji](https://www.antoloji.com/kitabe-i-seng-i-mezar-siiri/)).
- **Pop örneği:** "Kesmiyo' ne ilaç ne antidepresan". Mabel Matiz & Mert Demir, "Antidepresan" (künye doğrulanmadı) ([lrclib 7977316](https://lrclib.net/api/get/7977316)). İlaç adı aşk acısının tam ortasında duruyor; kafiyesi de gündelik bir sözcük ("enteresan").
- **Kural:** Bir bölümde en çok bir tane "yakışmayan" sözcük kullan: ilaç, beden, belge, ev işi ya da esnaf adı. Yanındaki duygu satırı ciddi kalsın; sözcük espri için konmaz.
- **Kasıntı ya da yapay olur, eğer:**
  - Aynı satıra marka ve teknoloji adları yığılırsa "trend avcısı" metne döner.
  - Sözcük ironik tırnak içinde, göz kırparak kullanılırsa yapay zekâ metnine benzer.
  - Garip'in nasırı ciddidir; Süleyman Efendi gerçekten acı çeker.

### 1.2 Özel ad ve küçük adamın portresi (Sait Faik)

- **Ne yapar:** Kendinden söz etmeden, sokaktan bir tipin ayrıntısıyla dünyayı kurar. Özel ad (berber, balıkçı, kahveci) sahneyi gerçek yapar.
- **Kaynak:**
  - "Haritada Bir Nokta" (*Son Kuşlar*). İngilizcesi Daily Sabah'ta: "If I didn't write, I would go mad." Aynı yazı onun "a keen eye for capturing the nuances of everyday life" sahibi olduğunu, üslubunun "simple yet evocative and poetic" olduğunu ve giriş-gelişme-sonuç kalıbını bozduğunu söyler ([Daily Sabah](https://www.dailysabah.com/arts/portrait/everlasting-echoes-of-sait-faik-trailblazer-of-turkish-short-stories)).
  - Türkçe dize: "Yazmasam deli olacaktım." ([Atatürk Ansiklopedisi](https://ataturkansiklopedisi.gov.tr/bilgi/sait-faik-abasiyanik-1906-1954/)). Kip kullanımı için bkz. §5.1.
- **Pop örneği:** "Saçlarım Berber Yasin'den". Emir Can İğrek, "Fiyakalı" (künye doğrulanmadı) ([lrclib 37153321](https://lrclib.net/api/get/37153321)). Şarkı bir serseriyi "o" diye anlatırken bu satırda birden "ben"e geçiyor. Berberin adı, karakteri tek hamlede gerçek bir mahalleye yerleştiriyor.
- **Kural:** Karakterin hayatından bir esnaf ya da tanıdık adı koy (Berber Yasin, Kasap Ali). Ad uydurma gibi değil, söyleyenin bildiği biri gibi dursun.
- **Kasıntı ya da yapay olur, eğer:**
  - Ad yalnızca kafiye için seçilirse.
  - Şarkıda birden fazla özel ad olursa; o zaman isim listesine döner.
  - Ünlü adları (Müslüm, Gencebay) gönderme olarak kullanmak başka bir tekniktir (bkz. §3.5); portre değildir.

### 1.3 Bağlamı fiilin içine gömmek (Nâzım Hikmet, "Bugün Pazar")

- **Ne yapar:** Durumu adlandırmadan, durumun özneye ne yaptığını fiille söyler.
- **Kaynak:** "Bugün beni ilk defa güneşe çıkardılar." ([Poetry Inside Out PDF](https://ctgl.uiowa.edu/sites/ctgl.uiowa.edu/files/2026-06/Nazim-Hikmet_Bugun-Pazar.pdf)). Hapishane sözcüğü şiirde yok. Okumam:
  - "çıkardılar" ettirgen ve belirsiz öznelidir; kararı başkası verir.
  - "ilk defa" süreyi verir.
  - Okur gerisini kendisi kurar.
- **Pop örneği:** "Hasretinden prangalar eskittim". Söz Ahmed Arif'in şiiri, müzik ve seslendirme Ahmet Kaya, *Ağlama Bebeğim* (1985) ([Wikipedia](https://en.wikipedia.org/wiki/A%C4%9Flama_Bebe%C4%9Fim); [lrclib 10998268](https://lrclib.net/api/get/10998268)). Kaç yıl geçtiği söylenmiyor; yılları "eskittim" fiili ölçüyor.
- **Kural:** Ayrılık, hastane ya da taşınma gibi durumun adını koyma. Durumun bir eşyaya ya da bedene yaptığı tek şeyi fiille söyle (eskittim, söktüler, çıkardılar).
- **Kasıntı ya da yapay olur, eğer:**
  - Fiilin nesnesi ağır, edebî bir sözcükse (zindan, pranga, zemheri). Bugünün pop'unda bu eşya modern ve sıradan olmalı.
  - Hemen ardından açıklama gelirse ("çünkü sen gittin") buzdağı erir.

### 1.4 Hazır kamusal cümle + büyük istek (Turgut Uyar)

- **Ne yapar:** Herkesin ağzındaki küçük bir cümleyi büyük bir arzunun yanına koyar. İki ölçek birbirini büyütür.
- **Kaynak:** "Göğe Bakma Durağı": "İnecek var deriz otobüs durur ineriz" ([antoloji](https://www.antoloji.com/goge-bakma-duragi-siiri/)). Okumam: otobüs anonsu cümlesi, şiirin "göğe bakalım" çağrısının hemen yanında duruyor.
- **Pop örneği:** "Anasını sattığımın dünyası...". Serdar Ortaç, "Ben Adam Olmam" (künye doğrulanmadı) ([lrclib 2049977](https://lrclib.net/api/get/2049977)). Sokak ünlemi, aşkın kör ettiği bir anlatıcının bütün dünyaya bakışı oluyor.
- **Kural:** Bir kalıp cümleyi olduğu gibi al: anons, kasiyer, kargo, durak, hastane danışması ya da sokak ünlemi. Hemen yanına onunla ölçeği uymayan bir istek koy.
- **Kasıntı ya da yapay olur, eğer:**
  - İki ölçek aynı satırda açıklanırsa ("hayat da bir otobüs"); bu metafor açıklamasıdır.
  - Kalıp cümle güldürmek için seçilirse skeçe döner.

### 1.5 Alışılmamış bağdaştırma ve yasın ortasında konuşma ünlemi (Cemal Süreya)

- **Ne yapar:** Duygu adının yerine başka bir alandan somut bir sözcük koyar; gündelik ünlemi de yasın tam ortasına bırakır.
- **Kaynak:**
  - Gündoğdu (2010), Süreya'nın şiirinde "alışılmamış bağdaştırmalar"ın sık olduğunu gösteriyor. Örneklerin çoğu somut bir nesneyle beklenmedik bir fiil ya da sıfat ("Adını titizce saklayan bir sokak") ([Ç.Ü. SBE Dergisi PDF](https://dergipark.org.tr/en/download/article-file/50601)).
  - Dize, "Sizin Hiç Babanız Öldü Mü?": "Benim bir kere öldü, kör oldum." ([antoloji](https://www.antoloji.com/sizin-hic-babaniz-oldu-mu-siiri/)). Okumam: "bir kere" ölümü sayılabilir bir şey yapıyor. "Kör oldum" hem gündelik bir yemin ya da ünlem kalıbı, hem ağlamaktan kör olmak.
- **Pop örneği:** "İçimdeki zemberek kırıldı artık". Söz Nazan Öncel, "Dudu" (Tarkan) ([Vikipedi](https://tr.wikipedia.org/wiki/Dudu_(%C5%9Fark%C4%B1)); [lrclib 33020807](https://lrclib.net/api/get/33020807)). Saat mekanizmasının parçası iç dünyaya taşınıyor.
- **Kural:** Duygunun yerine başka bir alanın parça adını koy (zemberek, sigorta, conta). Sıfat ekleme. Bir bölümde tek bağdaştırma olsun.
- **Kasıntı ya da yapay olur, eğer:** İki soyut sözcük yan yana gelirse ("sessizliğin çığlığı", "yalnızlığın rengi"). Bu tam bir yapay zekâ imzasıdır; Süreya'nın örnekleri somuttur.

### 1.6 Nesne listesi + tek fiil + kapanış ünlemi (Edip Cansever)

- **Ne yapar:** Aynı fiil ya da ekle bir nesne listesi kurar, ritim oturunca kısa bir ünlemle keser.
- **Kaynak:** "Masa da Masaymış Ha" (*Dirlik Düzenlik*, 1954). Adam masaya anahtarlarını, çiçeği, sütü, yumurtayı, pencereden gelen ışığı tek tek "koydu"; şiir başlığındaki ünlemle kapanıyor: "Masa da masaymış ha" ([antoloji](https://www.antoloji.com/masa-da-masaymis-ha-siiri/); İngilizce çeviri: [Tillinghast PDF](https://hawksites.newpaltz.edu/fdc/files/2022/03/Sanver-Masa-Table-Mother-Lang-Day-2022.pdf)). Okumam: kapanışta -mış + "ha", konuşma dilinin şaşkınlık kalıbı (bkz. §5.5).
- **Pop örneği:** "Copuna sopasına". Duman, "Eyvallah" (künye doğrulanmadı) ([lrclib 10522715](https://lrclib.net/api/get/10522715)). Biber gazı, cop ve tekme aynı yönelme ekiyle sayılıyor; kapanış tek sözcük: "eyvallah", ironik bir kabul.
- **Kural:** 3 ile 6 arası somut nesneyi aynı ekle ya da aynı fiille sırala. Sonra tek, kısa bir ünlemle kes (eyvallah, peki, -mış ha).
- **Kasıntı ya da yapay olur, eğer:**
  - Liste soyutsa (umutlar, hayaller, acılar).
  - Her nesneye sıfat eklenirse.
  - Kapanış açıklama cümlesiyse ("işte hayat bu").

### 1.7 Kendini çürüten tanım, aynı sözcüğü iki hâlde döndürmek (Özdemir Asaf)

- **Ne yapar:** Önce bir tanım verir, sonra tanımı kendi mantığıyla çökertir. Ya da aynı kökü iki ekle döndürür.
- **Kaynak:** "Yalnızlık Paylaşılmaz": "Paylaşılsa yalnızlık olmaz." ([antoloji](https://www.antoloji.com/yalnizlik-paylasilmaz-siiri/)).
- **Pop örneği:** "Bilmez yüreğim, bilmez yüreğini". Sezen Aksu, "Vazgeçtim" (künye doğrulanmadı) ([lrclib 8304486](https://lrclib.net/api/get/8304486)). Fiil de ad da aynı; yalnız iyelik eki değişiyor (-im / -ini), anlam da onunla dönüyor.
- **Kural:** Kökü sabit tut, anlamı ekle çevir. Şarkıda bir kez kullan, tercihen nakaratın son satırında.
- **Kasıntı ya da yapay olur, eğer:** Bir sahneye bağlanmazsa. "Evrensel tez satırı" (önceki notlarda yapay zekâ işareti) en çok bu kalıpla üretilir ("aşk paylaşıldıkça çoğalır"). Sahnesiz kalırsa vecize gibi durur.

### 1.8 Ev içi nesne ve yumuşak dilbilgisi bükmesi (Didem Madak)

- **Ne yapar:** Duyguyu mutfak ve çamaşır gibi ev işiyle söyler; dilbilgisini hafifçe büker.
- **Kaynak:**
  - Günal (*Türk Dili*, Mayıs 2026), Madak'ın şiirlerinin kadının "gündelik ev içi yaşamından" imgelerle dolu olduğunu söyler: taş bezi, tahta kaşık, raflara dizilen reçeller. Makale ayrıca "gülümseten bir kara mizah ve ironi" görür ([TDK PDF](https://tdk.gov.tr/wp-content/uploads/2026/06/Erva-Betul-Gunal-_E_-YASAMIN-SIIRE-ETKISI-DIDEM-MADAK-ORNEGI_-14.pdf)).
  - Makalede aktarılan dize, "Ah'lar Ağacı": "Annem çok sevinmelerin kadınıydı." Okumam: "sevinme" çoğul yapılıp kişiye bağlanmış. Aynı şiirde konuşma dilinin "-diydi" biçimi de geçiyor ("sevindiydi").
- **Pop örneği:** "Bi' kahve yaptım, sen yoktun, içemedim". Poizi, "bi kahve yaptım" (künye doğrulanmadı) ([lrclib 40158033](https://lrclib.net/api/get/40158033)). Yokluk, onun için yapılmış bir ev işiyle anlatılıyor. Fiil zinciri kısa ve düz.
- **Kural:** Yokluğu, onun için hazırlanmış bir şeyle göster (iki bardak, ütülü gömlek). Fiil zinciri üç kısa yüklemi geçmesin.
- **Kasıntı ya da yapay olur, eğer:** Metafor zinciri kurulursa ("kalbimin rafları", "ruhumun çekmecesi"). Madak'ta bu bir kitap boyunca kurulur; tek şarkıda süse döner. Nesneyi metafora çevirmeden bırak.

### 1.9 Anafora: her dizeyi aynı kalıpla açmak (Birhan Keskin)

- **Ne yapar:** Her dizeyi aynı kalıpla açar. Ritmi kalıp kurar, anlamı doldurulan sözcük taşır.
- **Kaynak:** Kalafat (bianet): Keskin'in "Tespih" şiirinde "hemen her dize "Bu" ile başlıyor". Tekrar okuru "Ritme kaptırtıyor"; "dizeyi böyle devirip tekrarlamak sözünü çoğaltıyor şiirin" ([bianet](https://bianet.org/yazi/birhan-keskin-bir-aci-biber-172938)). Keskin'den dize alıntılamadım.
- **Pop örneği:** "Sus olsam kusur olsam". Bülent Ortaçgil, "Benimle Oynar mısın" (künye doğrulanmadı) ([lrclib 31391037](https://lrclib.net/api/get/31391037)). Her dize "-sam" kalıbıyla açılıyor; doldurulan sözcükler su ve ateşten sus, kusur ve küfüre doğru tuhaflaşıyor. "Sus" emir kipi burada ad gibi kullanılmış.
- **Kural:** Kalıbı sabit tut, doldurduğun sözcükler giderek tuhaflaşsın. Son dizede kalıbı kır (soruyla ya da kısalarak).
- **Kasıntı ya da yapay olur, eğer:** Doldurulan sözcükler aynı alandan ve aynı boyda olursa ("yıldız olsam, ay olsam, güneş olsam"). Bu, önceki notlardaki "eşit satır boyu" ve stok dekor sorununun ta kendisi.

### 1.10 Resmî ya da bilimsel söylemin parodisi (Oğuz Atay)

- **Ne yapar:** Bir kurumun dilini taklit ederek duyguyu sızdırır.
- **Kaynak:**
  - Tural (2016), *Tutunamayanlar*'ı parodi düzleminde okur; "Garip Yaratıklar Ansiklopedisinden" bölümünü ansiklopedi parodisi olarak inceler ([RumeliDE PDF](https://dergipark.org.tr/en/download/article-file/338479)).
  - Apaydın (2007), romanda roman önsözü, biyografi ve Kurtuluş Savaşı edebiyatı parodilerini, Selim'in "şarkı"larında da şiir üsluplarının parodisini gösterir ([Ç.Ü. SBE Dergisi PDF](https://dergipark.org.tr/en/download/article-file/50337)).
- **Pop örneği:** "Tahtı istemedim, geri yolla bi' zahmet". Nil Karaibrahimgil, "Peri" (künye doğrulanmadı) ([lrclib 6265116](https://lrclib.net/api/get/6265116)). Masal tahtı kargo iadesi diliyle geri gönderiliyor.
- **Kural:** Ayrılığı bir kurumun formu gibi konuş: iade, tutanak, ilan, fatura. Kurum dili eksiksiz olsun, duygu yalnız bir sözcükte sızsın.
- **Kasıntı ya da yapay olur, eğer:** Parodi dinleyicinin tanıdığı bir kalıba dayanmazsa ("aşk müdürlüğü", "kalp savcısı"). O zaman yalnız sevimli kalır. Yapay zekâ bu tekniği hazır "aşk mahkemesi" metaforlarına indirger.

---

## 2. Halk geleneği

### 2.1 Mâni: hazırlık dizesi önce, anlam sonda

- **Ne yapar:** İlk dizeler sesi ve sahneyi kurar, asıl söz son dizelere kalır.
- **Kaynak:** Vikipedi'ye göre ([Mâni (edebiyat)](https://tr.wikipedia.org/wiki/M%C3%A2ni_(edebiyat))):
  - Mâni "çoğunlukla 7 heceli dört mısralık" bir bentten oluşur ve *aaxa* diye kafiyelenir.
  - İlk iki mısra "hazırlık dizeleridir"; anlatılmak istenen son iki dizede verilir.
  - Kesik mânide kısa ilk dize yalnızca kafiyeyi hazırlar.
- **Pop örneği:** "A penceresi aralı". Sezen Aksu, "Kaçın Kurası" (künye doğrulanmadı) ([lrclib 2642458](https://lrclib.net/api/get/2642458)). Mâni gibi bir seslenme ("A …") ve bir sokak görüntüsü; asıl soru sonra geliyor.
- **Kural:**
  - Nakarattan önceki iki satıra anlam yükleme; onları sesle ve görüntüyle kur. Asıl cümle son satırda olsun.
  - Kafiyeyi 1., 2. ve 4. satıra koy, 3. satırı serbest bırak. Gündelik cümle o boşlukta rahat durur.
- **Kasıntı ya da yapay olur, eğer:** Hazırlık satırı dolgu gibi duyulursa ("gece gece, yollar yollar"). Mânide hazırlık bir görüntüdür, laf değil.

### 2.2 Türkü: sevgiliyi gündelik bir kusurla görmek

- **Ne yapar:** Övgüyü kusurlu, sıradan bir ayrıntıyla verir; övgü inandırıcı olur.
- **Kaynak:** "Kâtibim" (Üsküdar'a Gider İken). Yolda yağmur yağar; kâtibin setresi uzundur, eteği çamurludur ([Wikipedia](https://en.wikipedia.org/wiki/%C3%9Csk%C3%BCdar%27a_Gider_%C4%B0ken)). Okumam: övgü bir çamur lekesiyle birlikte geliyor.
- **Pop örneği:** "Ağlamış yine, rimelleri akıyor". Teoman, "İstanbul'da Sonbahar" (künye doğrulanmadı) ([lrclib 10635447](https://lrclib.net/api/get/10635447)). Şehir bir kadın gibi anlatılıyor ve en çok kusuruyla seviliyor; aynı bölümde şehrin biraz kilo aldığı da söyleniyor.
- **Kural:** Sevgiliyi ya da şehri överken bir kusur ayrıntısı koy: akan rimel, çamurlu paça, gazı bitmiş çakmak.
- **Kasıntı ya da yapay olur, eğer:** Kusur güzelleştirilirse ("gözyaşların inci gibi"). O zaman türkü değil divan şiiri olur. Ayrıntı sıradan kalmalı.

### 2.3 Mahlas: şarkının içinde kendi adını söylemek (Karacaoğlan)

- **Ne yapar:** Yazar adını şiirin içine imza gibi koyar.
- **Kaynak:**
  - Vikipedi'nin koşma maddesi, mahlasın dörtlüğün içinde geçtiğini Karacaoğlan dizesiyle gösterir ("Karac'oğlan bunu böyle söyledi"). Koşmanın genellikle 11'li hece ve *axax, bbbx* düzeninde olduğunu söyler ([Koşma (edebiyat)](https://tr.wikipedia.org/wiki/Ko%C5%9Fma_(edebiyat))).
  - Karacaoğlan "Çok yalın ve temiz bir Türkçe kullanır", "Doğa benzetmelerini sık sık kullanır" ([Vikipedi](https://tr.wikipedia.org/wiki/Karacao%C4%9Flan)).
  - Mahlasın halk şiirinde yerleşik olarak son dörtlükte olduğu bilgisini bu oturumda kaynakta doğrulayamadım.
- **Pop örneği:** "Aç beni, Zeki Arkun'u dinle". Zeki Arkun, "KISKANÇ" (künye doğrulanmadı) ([lrclib 39875316](https://lrclib.net/api/get/39875316)). Ad, bir eylemle birlikte geçiyor (aç, dinle); övünme değil, imza.
- **Kural:** Adını ya da lakabını bir kez, köprüde ya da son bölümde, bir fiille birlikte söyle.
- **Kasıntı ya da yapay olur, eğer:** Ad nakaratta tekrarlanırsa slogana döner. Rap dışındaki pop'ta dinleyici "kendini mi övüyor" diye uzaklaşabilir.

### 2.4 Tek uzun metafor ve yürüyen nakarat dizesi (Âşık Veysel)

- **Ne yapar:** Bütün şiiri tek bir metafor alanının sözcükleriyle kurar.
- **Kaynak:** "Uzun İnce Bir Yoldayım": "İki kapılı bir handa" ([antoloji](https://www.antoloji.com/uzun-ince-bir-yoldayim-siiri/)). Okumam:
  - Hayat yol, dünya iki kapılı han.
  - Her dörtlük aynı yürüme dizesiyle kapanır.
  - Metafor hiçbir yerde açıklanmaz.

  Vikipedi'ye göre Veysel'in "Türkçesi yalındır" ([Âşık Veysel](https://tr.wikipedia.org/wiki/%C3%82%C5%9F%C4%B1k_Veysel)).
- **Pop örneği:** "Bu şehirde çok silah patladı ama bi' tek senin gözlerine vuruldum". Era7capone & KERO, "DURULDUM" (künye doğrulanmadı) ([lrclib 16910030](https://lrclib.net/api/get/16910030)). Şarkı baştan sona suç alanının sözcükleriyle konuşuyor: karakol, mermi, plakasız araç. Kalıplaşmış "vurulmak" bu satırda gerçek anlamıyla patlıyor.
- **Kural:** Bir metafor alanı seç; bütün şarkı o alanın sözcükleriyle konuşsun. Alanın en kalıp sözcüğünü sona sakla ve orada iki anlamıyla kullan.
- **Kasıntı ya da yapay olur, eğer:**
  - Metaforun adı konursa ("hayat bir yolculuk"). Veysel "yoldayım" der, "hayat yoldur" demez.
  - Alan şarkı ortasında değişirse (suç → deniz → savaş).

---

## 3. Türk pop ustalarının şiirden aldıkları

### 3.1 Aysel Gürel: şairin öğüt parodisi

- **Kim:** Şair ve edebiyat öğretmeni, *Şiir ... Şimdi* kitabının yazarı. 20.000'den fazla söz bıraktı ([Vikipedi](https://tr.wikipedia.org/wiki/Aysel_G%C3%BCrel)). Önceki notta, "Firuze"nin ayrı bestelenmiş bir melodiye uydurulan ve uydurulurken değişen bir şiir olduğu kayıtlı.
- **Teknik:** Ahlak öğüdünü ya da atasözünü çocuk korkutmasına bağlamak.
- **Örnek:** "Sonra öcüler yer seni". Söz Aysel Gürel, müzik Onno Tunç, "Hadi Bakalım" ([Wikipedia listesi](https://en.wikipedia.org/wiki/List_of_songs_with_lyrics_by_Aysel_G%C3%BCrel); [lrclib 9769625](https://lrclib.net/api/get/9769625)). Okumam:
  - Önceki dize "eline, diline, beline sahip ol" öğüdünün kırpılmış hâli: "bel" düşmüş, "sahip" yerine "hâkim" gelmiş.
  - Ardından masal öcüsü geliyor.
- **Kural:** Bilinen bir öğüdü olduğu gibi başlat, sonuna çocukça bir tehdit ya da ödül ekle.
- **Kasıntı ya da yapay olur, eğer:** Öğüt bilinmiyorsa ya da tehdit "ders veren" bir sese dönüşürse.

### 3.2 Fikret Şeneş: prozodi, elbise, mektup

- **Kim:** Yabancı melodilere çeviri değil, yeni Türkçe söz yazdı (yaklaşık 300 eser) ([Bingöl 2026, OJOMUS](https://dergipark.org.tr/tr/download/article-file/5831797)).
- **İlkeleri:** Aynı makalenin aktardığı 2011 CNN Türk söyleşisinden:
  - "Ben her zaman önce sorarım: Şarkıyı kim söyleyecek?"
  - "bir şarkı, o şarkıcının elbisesi demektir"
  - "Prozodiyi mecburen bileceksin"
  - "Benim şarkılarımı alıp mektup gibi okuyabilirsiniz."

  Cumhuriyet'te (2015): "Bir şarkının kalıcı olması için şarkı sözünün çok samimi ve hakikaten yaşanmış olması lazım" ([Cumhuriyet](https://www.cumhuriyet.com.tr/haber/hos-gor-sen-217862)).
- **Örnek:** "Bugünü aslında nasıl sabırla bekledimdi". Söz Fikret Şeneş (Bingöl 2026), Ajda Pekkan, "Bambaşka Biri" ([lrclib 29955483](https://lrclib.net/api/get/29955483)). Okumam: yazı dilinde "beklemiştim" olacak yer, konuşmanın "-dimdi" biçimiyle melodiye oturtulmuş (bkz. §5.1).
- **Kural:** İki test uygula:
  - Mektup testi: sözü düzyazı gibi okuyunca bir insanın birine yazdığı mektup gibi duruyor mu?
  - Elbise testi: bu cümle bu sesin ağzına oturuyor mu?
- **Kasıntı ya da yapay olur, eğer:** Söz melodiye vurgu yanlış düşecek biçimde sıkıştırılırsa. Şeneş'e göre bu Türkçe şarkılarda çok olan bir kusur.

### 3.3 Ülkü Aker: konuşmadaki itirazı nakarat yapmak

- **Kim:** Aker'in sözleri "genellikle eğlenceli ve feminizm içerikli" ([Vikipedi](https://tr.wikipedia.org/wiki/%C3%9Clk%C3%BC_Aker)).
- **Örnek:** "Köle miyim sana ben sana ne sana ne". Söz Ülkü Aker (Vikipedi), Ajda Pekkan, "Sana Ne Kime Ne" ([lrclib 11009016](https://lrclib.net/api/get/11009016)). Gündelik bir itiraz kalıbı ("sana ne, kime ne") nakaratın kendisi oluyor.
- **Kural:** Kavgada gerçekten söylenen iki üç sözcüklük bir itirazı nakarat yap; çevresini o itiraza hak verdirecek ayrıntılarla doldur.
- **Kasıntı ya da yapay olur, eğer:** İtiraz kalıbı slogan gibi bağırılırsa, ya da metin "güçlü kadın" söylevine dönerse. Aker'de mizah bunu dengeler.

### 3.4 Aynı ustaların diğer taşıdıkları

Ayrıntıları ilgili maddelerde:

- Gürel'in "Ünzile"si buzdağı için (§4.1).
- Aker'in "Son Verdim Kalbimin İşine"si başka alanın sözlüğü için (§4.6).
- Sezen Aksu'nun Tarkan için yazdığı "Şımarık" atasözü çevirmek için (§5.2).
- Ahmed Arif'ten Ahmet Kaya'ya geçiş fiile gömülü bağlam için (§1.3).

### 3.5 Tazmin benzeri: başka bir şarkıyı adıyla alıntılamak

- **Ne yapar:** Başka bir şarkıyı ya da sanatçıyı adıyla ve sözüyle anar; o şarkının hafızası yeni şarkıya geçer.
- **Kaynak:** Divan şiirinde başka bir şairin dizesini kendi şiirine alma geleneği (tazmin). Bu oturumda tazminin tanımını kaynaktan doğrulayamadım (Vikipedi sayfası bulunamadı); terim yalnızca benzetme olarak kullanılıyor.
- **Örnek:** "'Geceler daha acımasız gündüzden', der Gencebay". Ezhel, "Geceler" (künye doğrulanmadı) ([lrclib 6153498](https://lrclib.net/api/get/6153498)).
- **Kural:** Alıntı, dinleyicinin hemen tanıyacağı tek bir cümle olsun ve sahibinin adı söylensin. Yeni şarkı alıntıya ya cevap versin ya karşı çıksın.
- **Kasıntı ya da yapay olur, eğer:** Alıntı yalnızca saygı duruşuysa. Ya da birden çok alıntı üst üste gelirse ve şarkı "playlist"e döner.

---

## 4. Dünya yazarları ve söz yazarları

### 4.1 Hemingway: buzdağı

- **Kaynak:** "I always try to write on the principle of the iceberg. There is seven-eighths of it underwater for every part that shows. Anything you know you can eliminate and it only strengthens your iceberg." Ve: "If a writer omits something because he does not know it then there is a hole in the story." (Paris Review, 1958) ([PDF](https://thresholdsarchive.org.uk/wp-content/uploads/2010/08/The-Art-of-Fiction-Hemingway.pdf)).
- **Türk örneği:** "On ikisinde ana". Söz Aysel Gürel, müzik Onno Tunç, Sezen Aksu, "Ünzile" ([Küre Ansiklopedi](https://kureansiklopedi.com/detay/unzile-song-e8ea2); [lrclib 2645510](https://lrclib.net/api/get/2645510)). Çocuk yaşta evlilik dört sözcükle, adı konmadan söyleniyor.
- **Kural:** Şarkının asıl olayını kendin için bir paragrafla yaz: kim, ne oldu, nerede. Sonra o paragrafı sil. Kalan satırlar o olayı bilen birinin satırları olsun.
- **Kasıntı ya da yapay olur, eğer:** Atlanan şey bilinmiyorsa. Hemingway'in "hole" dediği şey bu. Yapay zekâ muğlaklığı bilmeden atlar; dinleyici boşluğu sezer.

### 4.2 Carver: sıradan nesne, kesin dil, zararsız görünen diyalog

- **Kaynak:** "On Writing" (*Fires*) ([PDF](https://www.theshortstory.org.uk/writers/Essay-Carver-3.pdf)):
  - "It's possible, in a poem or a short story, to write about commonplace things and objects using commonplace but precise language… It is possible to write a line of seemingly innocuous dialogue and have it send a chill along the reader's spine"
  - "No tricks."
- **Türk örneği:** "Peki, nasıl istersen öyle olsun". Sezen Aksu, "Ben De Yoluma Giderim" (künye doğrulanmadı) ([lrclib 31468108](https://lrclib.net/api/get/31468108)). Ayrılığın en ağır yeri, kimsenin şiir sanmayacağı bir onay cümlesi.
- **Kural:** Şarkının en acı anını bir onay ya da nezaket cümlesiyle söylet: peki, tamam, iyi geceler, kapıyı çekersin.
- **Kasıntı ya da yapay olur, eğer:** Bu satırın çevresine kelime oyunu ya da iç kafiye yığılırsa ("No tricks"). Zararsız cümle süslenince zararsızlığı, dolayısıyla etkisi gider.

### 4.3 Çehov: tek parlayan ayrıntı

- **Kaynak:** Çehov'un 10 Mayıs 1886'da kardeşi Aleksandr'a yazdığı mektup: ay ışığını anlatma, değirmen bendinde parlayan kırık şişe camını göster. Bugün dolaşan "Don't tell me the moon is shining…" cümlesi, bu mektubun sonradan yapılmış bir özeti ([Quote Investigator](https://quoteinvestigator.com/2013/07/30/moon-glint/)). Carver da aynı denemede Çehov'un "…and suddenly everything became clear to him." parçasını anar (yukarıdaki PDF).
- **Türk örneği:** "Ben diyorum ki, 'Ulan, mosmor perde'". BLOK3, "Mosmor Perde" (künye doğrulanmadı) ([lrclib 29649775](https://lrclib.net/api/get/29649775)). Tek nesne, tek renk; şarkı ona geri dönüyor (şarkının evde yazıldığı bilgisi [`soz_sureci.md`](../%C3%96nce%20konu%C5%9Fma/soz_sureci.md)'de).
- **Kural:** Bir nesne + bir renk ya da duyu seç; nakaratta geri gelsin.
- **Kasıntı ya da yapay olur, eğer:** Ayrıntılar çoğalırsa (perde, mum, yağmur, kahve). Bu önceki notlardaki "stok dekor"dur. Bir ayrıntı parlar, beşi vitrin olur.

### 4.4 Leonard Cohen: özel ad ve doğruluk

- **Kaynak:** Zollo söyleşisi (1992) ([leonardcohenfiles](https://leonardcohenfiles.com/zollo.html)):
  - "You don't really want to say 'the tree,' you want to say 'the sycamore.'"
  - Şarkılar "have to resonate with the kind of truth that I can recognize".
  - "Anthem"in ilk hâlini söyleyemiyormuş, çünkü "there was a lie somewhere in there".
  - "Democracy" için "I've got about sixty" kıta yazmış.
  - Cohen'in tekniğinin kendi satırı: "There is a crack, a crack in everything" ([lrclib 7819508](https://lrclib.net/api/get/7819508)).
- **Türk örneği:** "Tövbe ettim gene bozuldu". MFÖ, "Mazeretim Var Asabiyim Ben" (künye doğrulanmadı) ([lrclib 41296470](https://lrclib.net/api/get/41296470)). Kutsal bir sözcük, bir alet arızalanır gibi "bozuluyor".
- **Kural:**
  - Genel adın (ağaç, şehir, içki) yerine türünü söyle.
  - Kutsal ya da büyük bir kavramı gündelik bir fiille kullan.
  - Söylerken yüzün kızarmıyorsa satır yalandır, at.
- **Kasıntı ya da yapay olur, eğer:**
  - Kutsal sözcükler atmosfer için yığılırsa.
  - Sycamore, Türkçede çınar yerine botanik bir ada dönüşürse. Tür adı konuşulan dilde var olmalı.

### 4.5 Bob Dylan: soruyla biten nakarat ve başkasının hikâyesini "ben" diye yazmak

- **Kaynak:**
  - Dylan *Chronicles*'ta bir albümü tamamen Çehov öykülerine dayandırdığını, eleştirmenlerin ise onu otobiyografik sandığını yazar: "critics thought it was autobiographical" ([NYRB](https://www.nybooks.com/articles/2005/03/10/i-is-someone-else/)).
  - Nakarat: "How does it feel?" ([lrclib 7470292](https://lrclib.net/api/get/7470292)).
- **Türk örneği:** "Bir kedim bile yok anlıyor musun". Sezen Aksu, "Gülümse" (künye doğrulanmadı) ([lrclib 2641748](https://lrclib.net/api/get/2641748)). Bölüm, cevabı beklenmeyen bir soru ekiyle kapanıyor.
- **Kural:**
  - Nakaratı ya da bölümü tek bir soruyla bitir, cevabını verme. "Anlıyor musun", "di mi" gibi soru ekleri gündelik dilin hazır aracı.
  - Gerçek bir kişinin hikâyesini "ben" diye yazmak serbest. Dinleyici onu senin sanar; bu bir avantajdır.
- **Kasıntı ya da yapay olur, eğer:** Soru zinciri kurulursa ("neden, niçin, nasıl?"). İstifham önceki notlarda var; buradaki kural tek soru.

### 4.6 Jimmy Webb ve Jeff Tweedy: meslek sözlüğüyle aşk

- **Kaynak:**
  - Webb, "Wichita Lineman"ı Oklahoma'da gördüğü bir hat işçisinden yazmış. "Then suddenly there's a guy at the top of one of the poles." "I never saw him again, but I never forgot him." ([MusicRadar](https://www.musicradar.com/artists/then-he-got-to-and-i-want-you-for-all-time-and-said-ultimately-wichita-lineman-is-about-an-ordinary-man-thinking-extraordinary-thoughts-jimmy-webb-says-that-hearing-billy-joel-deconstruct-the-lyrics-to-his-greatest-song-brought-him-to-tears)). Başlıktaki "ordinary man thinking extraordinary thoughts" sözü Billy Joel'in, Webb'in değil.
  - Teknik satır: "I hear you singing in the wire" ([lrclib 7754173](https://lrclib.net/api/get/7754173)). Aşk, işçinin aletinin içinden duyuluyor.
  - Tweedy'nin kelime merdiveni: bir meslekten on fiil, etrafta görülen on isim, sonra alışılmamış eşleşmeler. Tweedy: "I find it almost always works when I'm feeling a need to break out of my normal, well-worn paths of language." ([Austin Kleon](https://austinkleon.com/tag/verbs/)). Yayıncının alıntısında: "you have to focus on verbs over nouns" ([Penguin Random House](https://www.penguinrandomhouse.com/articles/how-to-write-one-song-excerpt/)).
  - Türk şiirindeki akrabası: "Ben sana mecburum bilemezsin" (Attilâ İlhan, "Ben Sana Mecburum") ([antoloji](https://www.antoloji.com/ben-sana-mecburum-siiri/)). Aşk "seviyorum"la değil, bir zorunluluk sözcüğüyle ilan ediliyor.
- **Türk örneği:** "Son verdim kalbimin işine". Söz Ülkü Aker (Vikipedi), Seyyal Taner ([lrclib 32625238](https://lrclib.net/api/get/32625238)). İşten çıkarma kalıbı kalbe uygulanıyor.
- **Kural:** Bir ilişki fiilini (sevmek, ayrılmak, beklemek) bir meslek ya da kurum kalıbıyla değiştir. Kalıp bozulmasın, yalnız nesnesi kalp ya da sen olsun. Fiil seç, isim değil (Tweedy).
- **Kasıntı ya da yapay olur, eğer:** Bir şarkıda birden çok meslek alanı karışırsa. Ya da meslek, anlatıcının hayatıyla bağı olmayan bir süs olarak seçilirse. Webb'in işçisi gerçekten görülmüş biri.

### 4.7 Joni Mitchell: karşı tarafın sözünü tırnakla alıp cevap vermek

- **Kaynak:**
  - Mitchell *Blue* dönemi için "I was opened up" ve "I don't want to develop too many defenses" diyor. Kristofferson ona "God, Joan, save something of yourself" demiş ([Jeffrey Pepper Rodgers](http://www.jeffreypepperrodgers.com/blog/joni-mitchell-songwriting-interview-blue)).
  - "A Case of You"da sevgilinin "kuzey yıldızı gibi sabitim" sözünü aktarıp cevap veriyor: "Constantly in the darkness" ([lrclib 320318](https://lrclib.net/api/get/320318)).
- **Türk örneği:** "'Olmaz' demeden, dinle beni bi'". Yüzyüzeyken Konuşuruz, "Dinle Beni Bi'" (künye doğrulanmadı) ([lrclib 7953167](https://lrclib.net/api/get/7953167)). Karşı tarafın vereceği cevap tırnakla önceden şarkıya alınıyor.
- **Kural:** Karşı tarafın tek sözcüklük ya da tek cümlelik sözünü tırnakla al ve ona cevap ver. En iyisi, onun sözcüğünü ters anlamda geri çevirmek (constant → constantly).
- **Kasıntı ya da yapay olur, eğer:** Alıntılanan söz uzunsa ya da iki taraf karşılıklı konuşturulursa; şarkı senaryoya döner.

### 4.8 Taylor Swift: kalemi seçmek, tek ayrıntıyı yıllara taşımak

- **Kaynak:**
  - NSAI konuşması (2022): "Fountain pen style means a modern storyline or references, with a poetic twist". "Quill" sözlerin dili "antiquated", "Glitter Gel Pen" ise "Frivolous, carefree, bouncy" ([The Line of Best Fit](https://thelineofbestfit.com/news/read-taylor-swifts-full-nsai-songwriter-artist-of-the-decade-award-speech)).
  - Ayrıntı satırı: "And I left my scarf there at your sister's house" ([lrclib 1752439](https://lrclib.net/api/get/1752439)). Atkı, sonraki dizelerde hâlâ sevgilinin çekmecesinde.
- **Türk örneği:** "Gömlekte kırışık çokken artık Prada'sı Zorlu'da stoklu". Era7capone, "SONBAHAR" (künye doğrulanmadı) ([lrclib 24906192](https://lrclib.net/api/get/24906192)). Bir yükseliş hikâyesi, bir giysi ve bir AVM adıyla tek satırda veriliyor. Fountain pen'in tarifine uyuyor: modern hikâye, gönderme.
- **Kural:**
  - Şarkıya başlamadan kalemini seç (eski/şiirsel, modern hikâye ya da oyuncu) ve karıştırma. Bu proje için hedef fountain pen.
  - Bir nesneyi zaman içinde iki kez göster: başta ve sonda.
- **Kasıntı ya da yapay olur, eğer:** Marka ya da yer adı hikâyeye değil statüye hizmet ederse. Ya da hiçbir değişimi göstermiyorsa.

### 4.9 Phoebe Bridgers: hüznün ortasında kendine şaka

- **Kaynak:** Arama özetleri (NPR sayfası 503 verdi):
  - Bridgers şaka şarkılar yazıp onlardan parça saklıyor.
  - Özgüllükte "accidental universal" buluyor ([American Songwriter](https://americansongwriter.com/phoebe-bridgers-if-its-not-good-i-just-wont-write-it/); [NPR](https://www.npr.org/2022/04/21/1094219286/phoebe-bridgers-makes-her-lyrics-specific-for-a-reason)).
  - Kendi satırı: "You gave me fifteen hundred to see your hypnotherapist" ([lrclib 7236285](https://lrclib.net/api/get/7236285)). Kesin bir para miktarı ve gülünç bir meslek, acı bir ilişkinin içinde.
- **Türk örneği:** "Açtım bazen ağzımı, çöp kutusu kapağı". Adamlar, "Koca Yaşlı Şişko Dünya" (künye doğrulanmadı) ([lrclib 9049376](https://lrclib.net/api/get/9049376)).
- **Kural:** Hüzünlü şarkıda bir satırı kendine gülmeye ayır. Şaka somut olsun: sayı, nesne, meslek.
- **Kasıntı ya da yapay olur, eğer:** Şaka nakarata çıkarsa şarkı komediye döner. Yapay zekâ şakası geneldir ("aşk bir şakaymış").

### 4.10 Frank Ocean: itirafı üçüncü bir kişiye yapmak

- **Kaynak:** "Bad Religion": "Be my shrink for the hour" ([lrclib 15426927](https://lrclib.net/api/get/15426927)). Anlatıcı karşılıksız aşkını sevgiliye değil taksi şoförüne anlatıyor; şoförün kendi tepkisi de sahneye giriyor.
- **Türk örneği:** "Hâkim bey, kes cezamı, söyle, ner'de yanlış yapmışım?". Poizi, "GÜVENMEDİN" (künye doğrulanmadı) ([lrclib 40040168](https://lrclib.net/api/get/40040168)).
- **Kural:** Sevgiliye değil, olaya tanık birine konuş: taksici, garson, kapıcı, eczacı, hâkim. İtiraf dolaylı olur.
- **Kasıntı ya da yapay olur, eğer:** Üçüncü kişi yalnız dinleyen bir kuklaysa. Ocean'da şoför konuşur; sahne o zaman canlanır.

### 4.11 Neruda: açılış dizesini tekrar edip her seferinde ilerlemek

- **Kaynak:** Poema 20 (*Veinte poemas de amor*): "Puedo escribir los versos más tristes esta noche." Bu açılış ilk üç kıtanın başında tekrar ediyor ([poemas-del-alma](https://www.poemas-del-alma.com/poema-20.htm)).
- **Türk örneği:** "İşte biz o gün tükeneceğiz". Sezen Aksu, "Tükeneceğiz" (künye doğrulanmadı) ([lrclib 31968827](https://lrclib.net/api/get/31968827)). Aynı çerçeve ilk seferde "düşüneceğiz" ile bitiyor, ikincide "tükeneceğiz" ile.
- **Kural:** Nakaratın iskeletini koru, son sözcüğü bir kez değiştir. Değişiklik hikâyenin ilerlediğini söylesin.
- **Kasıntı ya da yapay olur, eğer:** Her nakaratta değişirse dinleyici ezberleyemez. Hiç değişmezse de önceki notlardaki "merkez" sorunu çıkar.

### 4.12 Pat Pattison: nesne yazımı ve yedi duyu

- **Kaynak:** ([Writer's Digest](https://writersdigest.com/wd-books/writing-better-lyrics-excerpt))
  - "You arbitrarily pick an object—a real object—and focus your senses on it."
  - "Use all seven senses: sight, hearing, smell, taste, touch, organic, and kinesthetic." Organik duyu "awareness of inner bodily functions", kinestetik duyu "your sense of relation to the world around you".
  - Süre: "ten minutes and only ten minutes".
  - Sound On Sound'da: "the more specific you get, the more sense-bound you get, the more effective it is" ([Sound On Sound](https://www.soundonsound.com/techniques/pat-pattison-writing-better-lyrics)).
- **Türk örneği:** "Gidiyorum kokun hala üzerimde". Sezen Aksu, "Gidiyorum" (künye doğrulanmadı) ([lrclib 2641575](https://lrclib.net/api/get/2641575)). Koku duyusu, gitme anına bağlanmış.
- **Kural:** Yazmaya başlamadan önce 10 dakika tek nesne üzerine yaz. Şarkıya görme dışında en az bir duyu girsin: koku, ya da organik duyu (mide, boğaz).
- **Kasıntı ya da yapay olur, eğer:** Bütün duyular aynı satıra doldurulursa katalog olur.

---

## 5. Türkçeye özgü teknikler

### 5.1 Ekle anlam kaydırmak

Türkçede anlam çoğu zaman kökte değil ekte döner. Taşınabilir dört yol:

- **Aynı kökten iki ayrı sözcük:** "Ben gitgide gerçekleştim". Dirty, "İyileştim". Söz yazarı bir söz sitesinde Arda Tan olarak geçiyor; zayıf kaynak ([lyricsraag](https://lyricsraag.com/iyilestim-dirty-translation/)). lrclib'de bu şarkı yok. Okumam:
  - Önceki dize karşı tarafın "yalan olduğunu" söylüyor.
  - "Gerçek-leş-" hem "gerçek biri oldum" hem "(bir dilek) gerçekleşti" anlamını taşıyor.
  - Şarkı "-leş" ekini bir zincir hâlinde kullanıyor (hissizleştim, sessizleştim, keskinleştim). Zincirin çarpıcı halkası yalnız bu.
- **Tek kök, üç anlam:** "Aşkına yaranır, yaramaz". Zeki Arkun, "YARAMAZ" (künye doğrulanmadı) ([lrclib 40473830](https://lrclib.net/api/get/40473830)). Yaranmak (hoşa gitmeye çalışmak), yaramaz (işe yaramaz) ve yaramaz (haylaz) aynı satırda.
- **Kip ile itiraf:** "Yazmasam deli olacaktım." (Sait Faik, §1.2). Okumam: koşul (-sa) ve gelecekte-geçmiş (-acaktı) birlikte, duygu adı vermeden bir zorunluluk itiraf ediyor. Pop'ta "-sa … -ırdım / -acaktım" iskeleti gündelik ve hazır.
- **Konuşmanın birleşik geçmişi (-diydi / -dimdi):** "bekledimdi" (Şeneş, §3.2) ve Madak'ın "sevindiydi"si (§1.8). Yazı dilinin "-mıştım"ına göre daha sözlü, daha yerel.

**Kural:** Önce kökü seç, iki dizeyi o kökün iki ayrı ekiyle bağla. Kafiye ekte değil kökte olsun.

**Kasıntı ya da yapay olur, eğer:** Ek kafiyesi kullanılırsa; ünlü uyumu yüzünden bedavadır (bkz. §5.6, [`soz_teknikleri.md`](../../muzik/kancalar/soz_teknikleri.md)). Bir eki zincir hâlinde yığmak da liste gibi duyulur.

### 5.2 Deyimle çalışmanın Türkçe yolları

Önceki notlarda kalıp bükme genel olarak var. Burada altı ayrı mekanizma ve her biri için bir örnek:

| Yol | Satır | Kim / kaynak | Ne oluyor |
|---|---|---|---|
| Atasözünü ters çevirmek | "Yeni adet gelmiş eski köye vah" | Söz Sezen Aksu, "Şımarık" (Tarkan, 1997) ([Vikipedi](https://tr.wikipedia.org/wiki/%C5%9E%C4%B1mar%C4%B1k); [lrclib 7998040](https://lrclib.net/api/get/7998040)) | "Eski köye yeni âdet" çevriliyor; "-miş" duyum ve "vah" mahalle ağzı katıyor |
| Gerçek anlama döndürmek | "Yavrum, bu dertler benim, ben büyüttüm boy boy" | Mabel Matiz, "Umrumdışı" (künye doğrulanmadı) ([lrclib 36894329](https://lrclib.net/api/get/36894329)) | "Dert büyütmek" çocuk büyütmeye dönüyor; "yavrum" ve "boy boy" bunu destekliyor. Başlık da uydurma bir birleşik sözcük |
| Kırpmak / düzleştirmek | "Aynı tas ve hamam" | Mabel Matiz, "Öyle Kolaysa" (künye doğrulanmadı) ([lrclib 29956422](https://lrclib.net/api/get/29956422)) | "Eski tas eski hamam" tanınıyor ama "aynı" ve "ve" ile bıkkın bir sese düzleşiyor |
| İki iç sese bölmek | Bi' taraf "Et" diyo', "pes" | Çakal, "Susmam Lazım" (künye doğrulanmadı) ([lrclib 33021525](https://lrclib.net/api/get/33021525)) | "Pes etmek" iki iç sese ve ters sıraya bölünüyor; şarkı aynı şeyi "ter dökmek"le de yapıyor |
| Dize sonunda bölmek | "Bu vaziyetler hayra alamet" | Sıla, "Vaziyetler" (künye doğrulanmadı) ([lrclib 9825191](https://lrclib.net/api/get/9825191)) | Sonraki dize "değil" ile açılıyor; dinleyici önce olumluyu duyuyor, sonra yanıldığını anlıyor |
| İki kalıbı "ama" ile çarpıştırmak | "Gözüm görmesin ama tırnağın da kırılmasın" | Emir Can İğrek, "Tırnağın Kırılmasın" (künye doğrulanmadı) ([lrclib 14001418](https://lrclib.net/api/get/14001418)) | Uzaklaştırma kalıbı ile şefkat kalıbı aynı nefeste; satır kırgınlığı ve sevgiyi birlikte söylüyor |

Gürel'in öğüt kırpması da bu aileden (§3.1).

**Kural:** Dinleyici deyimi ilk iki sözcükten tanımalı. Bükülme son sözcükte ya da dize sonunda gelmeli. Bir şarkıda en çok iki deyim oyunu olsun.

**Kasıntı ya da yapay olur, eğer:**
- Yöresel ya da eskimiş bir deyim bükülürse; bükülme fark edilmez.
- Her satırda deyim oynanırsa "kelime oyunu şovu" olur.
- Bükülme deyimin anlamını değil yalnız sesini değiştirirse; o zaman kalambur olur, duygu kalmaz.

### 5.3 İkileme

- **Türleri ve işlevi:** Vikipedi'ye göre ikileme anlamı "pekiştirmek, güçlendirmek ve daha çekici hale getirmek" için kullanılır ([İkileme](https://tr.wikipedia.org/wiki/%C4%B0kileme)). Türleri:
  - aynı sözcüğün tekrarı (ağır ağır)
  - yakın ya da zıt anlamlı sözcükler (doğru dürüst, aşağı yukarı)
  - yansıma (fokur fokur)
  - "-m" ile kurulan (para mara)
  - anlamlı + anlamsız (eğri büğrü)
- **Sayımım:** 62 güncel liste şarkısının 38'inde en az bir aynı-sözcük tekrarı var (kaba regex; "Allah Allah" gibi ünlemler de dahil). "Ağlaya ağlaya" 2 şarkıda geçiyor ve önceki notta zaten kalıp olarak işaretli. M'li ikilemeye elle baktım: gerçek örnek **0**.
- **Taşınabilir yollar:**
  - **İkilemeyi bölmek:** "Ben deli dolu biriyim, ama şu an sadece doluyum". Sagopa Kajmer, "Galiba" (künye doğrulanmadı) ([lrclib 6219677](https://lrclib.net/api/get/6219677)). İkilemenin yarısı kendi başına kalınca "dolu" ağlamaya hazır anlamına kayıyor.
  - **İkilemeyi gerçek anlama döndürmek:** "Bırak ahım yerde kalsın boylu boyunca". Emir Can İğrek, "Boylu Boyunca" (künye doğrulanmadı) ([lrclib 32052704](https://lrclib.net/api/get/32052704)). "Ahı yerde kalmak" deyimi ile "boylu boyunca uzanmak" birleşiyor; ah, bir beden gibi yere seriliyor.
  - **Ad ikilemesinden zarf ve başlık:** "İşte kuzu kuzu geldim". Söz ve müzik Tarkan, "Kuzu Kuzu" ([Vikipedi](https://tr.wikipedia.org/wiki/Kuzu_Kuzu); [lrclib 2050690](https://lrclib.net/api/get/2050690)). Hayvan adı uysallık zarfına dönüyor ve şarkının adı oluyor.
  - **Pekiştirme sıfatı (mosmor, bembeyaz):** BLOK3'ün "mosmor"u (§4.3). Tek renk sözcüğü pekiştirilince nesne motif oluyor.
  - **M'li ikileme:** Grafikte yok, yani taze. Ama işlevi küçümseme ("ders mers"). Yalnız karşı tarafın büyük bir sözünü küçültürken kullan ("aşk maşk", "yemin memin"). Üzerine ciddi bir satır gelirse karşıtlık çalışır.
- **Kural:** İkilemeyi hazır kullanma. Ya böl, ya gerçek anlamına döndür, ya da tek bir nesneye bağla.
- **Kasıntı ya da yapay olur, eğer:** Hazır ikilemeler dolgu olarak kullanılırsa ("yavaş yavaş", "tek tek", "ağlaya ağlaya"). Konuşmadaki onay ikilemeleri ("yok yok", "tamam tamam") ise doğaldır ([`konusma_dili.md`](../%C3%96nce%20konu%C5%9Fma/konusma_dili.md)).

### 5.4 Hitap

Hitap sözcüklerinin konuşmadaki sıklığı ve satırdaki konumu [`konusma_dili.md`](../%C3%96nce%20konu%C5%9Fma/konusma_dili.md)'de var (gençlik derleminde *oğlum* 452 kez; konum: sonda %40). Burada edebî işlevleri:

- **Beklenmedik hitap sözcüğü:** "Ben senin hayatından gittim, oğlum". Sezen Aksu, "Sarı Odalar". Söz ve müziğin Aksu'ya ait olduğu bilgisi yalnız bir Vikipedi aynasında geçiyor, zayıf kaynak ([lrclib 42295665](https://lrclib.net/api/get/42295665)). Sevgiliye "oğlum" demek hem yukarıdan bakıyor hem çok yakın; ilişkinin güç dengesini tek sözcük söylüyor.
- **Adla hitap + kendini küçültme:** "Aysel git başımdan ben sana göre değilim" (Attilâ İlhan, "Aysel Git Başımdan") ([antoloji](https://www.antoloji.com/aysel-git-basimdan-siiri/)). Ad, emir ve kendini kötüleme bir arada; reddederken seviyor.
- **Kendi gönlüne hitap:** Sabahattin Ali'nin "Aldırma Gönül"ü. 1933'te Sinop Cezaevi'nde yazılmış, "Hapishane Şarkısı V" olarak anılıyor. 1976'da Kerem Güney bestelemiş, Edip Akbayram'ın sesiyle yaygınlaşmış ([bianet](https://bianet.org/yazi/aldirma-gonul-aldirma-185082)). Nakarat: "Aldırma gönül, aldırma". Pop örneği: "Arsız gönül iflah olmuyor". Athena, "Arsız Gönül" (künye doğrulanmadı) ([lrclib 11606612](https://lrclib.net/api/get/11606612)). Anlatıcı kendini ikiye bölüyor: konuşan ben ve söz dinlemeyen gönül.
- **Üçüncü kişiye hitap:** Poizi'nin "Hâkim bey"i (§4.10).

**Kural:** Hitap sözcüğü ilişkiye özgü olsun ve ilişkinin bir gerçeğini açığa çıkarsın: oğlum güç farkını, ad yakınlığı, gönül iç bölünmeyi gösterir. Satır sonuna koy.

**Kasıntı ya da yapay olur, eğer:**
- "Bebeğim, sevgilim, canım" her nakaratta tekrarlanırsa; bunlar dolgudur.
- Hitabın bu şarkıya özgü olup olmadığını sına: başka bir şarkıya aynen taşınabiliyorsa dolgudur.
- Önceki notlardaki "yüzü olmayan sevgili" sorununu hitap tek başına çözmez.

### 5.5 -mış: duyulan, fark edilen, kanıksanan

- **Dilbilim:**
  - Türkçede -mış, -dı ile aynı yuvadadır. Dolaylı kanıtı (çıkarım, duyum) ve yeni öğrenilen bilgiyi, şaşırmayı (mirativity) işaretler.
  - DeLancey (1997) Türkçeyi "information that is new to the speaker" için dilbilgisel bir kategori taşıyan diller arasında sayar.
  - Slobin ve Aksu'nun (1982) verisinden örnek: "Kızınız çok iyi piyano çalıyormuş" ([Wikipedia: Mirativity](https://en.wikipedia.org/wiki/Mirativity)).
- **Sayımım:** 62 güncel şarkının 36'sında en az bir -mış biçimi var (kaba regex). "Yazılmış/kader" türü önceki notta kalıp olarak işaretli.
- **Şarkıda beş taşınabilir kullanım:**

| Kullanım | Satır | Kim / kaynak |
|---|---|---|
| Ani fark etme (en güçlüsü) | "Anlayabildim, canavar benmişim" | Motive, "LACİVERT" (künye doğrulanmadı) ([lrclib 32179414](https://lrclib.net/api/get/32179414)) |
| Beklentinin yıkılması ("sandım … -mış") | "Avutur sandım yalnızlık, senden daha vefalıymış" | Zeki Arkun & Simge, "YENİ BİRİ" (künye doğrulanmadı) ([lrclib 42102022](https://lrclib.net/api/get/42102022)) |
| Öğrenilmiş kural, kanıksama | "Üzülmeden bitmezmiş" | Manifest, "Yaşanacaksa" (künye doğrulanmadı) ([lrclib 41857165](https://lrclib.net/api/get/41857165)); önceki dize "öğrettin" diye açılıyor |
| Alay, küçümseme | "Sen neymişsin be abi" | MFÖ, "Peki Peki Anladık" (künye doğrulanmadı) ([lrclib 12894850](https://lrclib.net/api/get/12894850)) |
| -mıştır: tahmin ve uzaklık | "Memleketime çoktan bahar gelmiştir" | Sezen Aksu, "Kutlama" (künye doğrulanmadı) ([lrclib 34319299](https://lrclib.net/api/get/34319299)) |

Edebiyattaki karşılığı Cansever'in "Masa da masaymış ha"sı (§1.6): -mış + "ha", şaşkın bir kabul.

**Kural:** -mış'ı bir şarkıda bir iki kez kullan; yüklemde ve satır sonunda olsun. "Meğer" eklemek gerekmez, ek tek başına yeter (Motive). "Sandım … -mış" iskeleti tek satırda bir hikâye kurar: beklenti ve yıkılış.

**Kasıntı ya da yapay olur, eğer:**
- "Kader yazılmış" türü hazır -mış kullanılırsa.
- Her satır -mış'la anlatılırsa masal anlatıcısının sesi çıkar.
- "Meğer" ile -mış her seferinde birlikte kullanılırsa pekiştirme fazlası olur.

### 5.6 Ses: ünlü uyumu, ünsüz örüntüsü, tek ses farkı

- **Ünlü uyumu ve kafiye:** Türkçede ekler kökün ünlüsüne uyar ([Korkmaz, TDK PDF](https://www.tdk.gov.tr/wp-content/uploads/2021/02/Zeynep-Korkmaz-_-TR-T%C3%9CRK%C3%87ES%C4%B0N%C4%B0N-SES-B%C4%B0LG%C4%B0S%C4%B0-%C3%9CZER%C4%B0NE-NOTLAR-2-13.pdf)). Bu yüzden aynı eki taşıyan iki sözcük neredeyse her zaman kafiyeli duyulur. Ek kafiyesi bedavadır, değeri düşüktür ([`soz_teknikleri.md`](../../muzik/kancalar/soz_teknikleri.md) satır 29).
- **Değerli kafiye, kökte tek ses farkı:** "Bizim iller sensiz". Barış Manço, "Gülpembe" (künye doğrulanmadı) ([lrclib 2050455](https://lrclib.net/api/get/2050455)). Bir önceki dize aynı kalıpla "sessiz" diye bitiyor. Tek ses farkı (s/n) anlamı "ses yok"tan "sen yok"a çeviriyor. "Yaranır/yaramaz" (§5.1) aynı ailedendir.
- **Ünsüz örüntüsü ve ad oyunu:** "Altına bez, al sana test, iki kere iki Ceza eder net". Ceza, "Suspus" (künye doğrulanmadı) ([lrclib 7175709](https://lrclib.net/api/get/7175709)). z, s ve t sesleri tekrar ediyor; "iki kere iki … eder" çarpım tablosu kalıbı rapçinin adıyla bitiyor. Hem mahlas (§2.3), hem kalıp, hem ses.
- **Kalın/ince ünlü:** Türkçe için ses sembolizmi çalışmaları var: büyüklük-küçüklük çağrışımı, Jespersen ve Sapir'in "mal/mil" deneyi ([Akyıldız Ay 2017, DergiPark](https://dergipark.org.tr/download/article-file/387765)). Ama şarkıda kalın ya da ince ünlülü dizelerin etkisini ölçen bir çalışma bulamadım. Okumam, doğrulanmadı: ünlü uyumu bütün sözcük grubunu kalın ya da ince yaptığı için, kalın ünlülü bir dizeden ince ünlülü bir dizeye geçiş kulakta tek sözcükten fazlasını değiştirir. Denenebilir, kural değildir.
- **Kural:** Kafiyeyi köke koy, ekleri ünlü uyumuna bırak. Nakaratta tek bir ünsüz ailesini tekrar et (s/z ya da p/t/k).
- **Kasıntı ya da yapay olur, eğer:**
  - Bütün satırlar aynı ekle biterse (-ım / -ım).
  - Aliterasyon zorlanırsa ("sessiz sokaklarda sensiz sabahlar"); dinleyici tekniği duyar.

---

## 6. Araç kutusu (14 araç)

| # | Araç | Kural (tek satır) | Kontrol sorusu |
|---|---|---|---|
| 1 | Nasır sözcüğü (§1.1) | Bölümde bir tane şiire yakışmayan sözcük olsun, ciddi kullanılsın | Bu bölümde şiirde görmeyi beklemediğim ama gerçekten söylenen bir sözcük var mı, ve onunla dalga geçiyor muyum? |
| 2 | Fiile gömülü buzdağı (§1.3, §4.1) | Durumu adlandırma; durumun eşyaya ya da bedene yaptığını tek fiille söyle | Olayın adını (ayrılık, hapis, hastane) silsem şarkı hâlâ anlaşılıyor mu, ve olayı ben biliyor muyum? |
| 3 | Zararsız cümle (§4.2) | En acı anı bir onay ya da nezaket cümlesiyle söylet | En önemli satırımı biri telefonda gerçekten söyleyebilir mi? |
| 4 | Liste + ünlem (§1.6) | 3 ile 6 somut nesneyi aynı ekle say, kısa bir ünlemle kes | Listede soyut ad var mı, kapanış bir şey açıklıyor mu? |
| 5 | Başka alanın sözlüğü (§4.6) | Aşkı bir meslek ya da kurum kalıbıyla söyle; kalıp bozulmasın, isim değil fiil seç | Şarkı tek bir alanın sözcükleriyle mi konuşuyor? |
| 6 | Tek parlayan ayrıntı (§4.3, §4.12) | Bir nesne + bir duyu seç, nakaratta geri gelsin; görme dışında bir duyu ekle | Kaç nesne var? Beşten fazlaysa hangisi kalacak? |
| 7 | Uzun metafor, sonda patlama (§2.4) | Tek metafor alanı seç, en kalıp sözcüğünü sona sakla | Metaforun adını bir yerde söylüyor muyum? |
| 8 | -mış ile fark etme (§5.5) | Bir iki kez, yüklemde, satır sonunda; "sandım … -mış" iskeletini dene | Bu -mış yeni bir şeyi mi fark ediyor, yoksa hazır bir kader cümlesi mi? |
| 9 | Deyim mekanizması (§5.2) | Deyim ilk iki sözcükte tanınsın, bükülme sonda gelsin; şarkıda en çok iki tane | Dinleyici orijinal deyimi ilk iki sözcükten tanır mı? |
| 10 | İkilemeyi aç (§5.3) | Hazır ikilemeyi böl, gerçek anlamına döndür ya da bir nesneye bağla | Bu ikilemeyi çıkarsam bir şey kaybolur mu? |
| 11 | İlişkiye özgü hitap (§5.4) | Hitap ilişkinin bir gerçeğini açsın ve satır sonunda dursun | Bu hitabı başka bir şarkıya aynen taşıyabilir miyim? (Taşıyabiliyorsam dolgu.) |
| 12 | Değişen nakarat (§4.11) | Nakarat iskeleti sabit, son sözcük bir kez değişsin | Son nakarat, ilkinden sonra hikâyenin ilerlediğini gösteriyor mu? |
| 13 | Kök kafiyesi (§5.1, §5.6) | Kafiyeyi köke koy; tek ses ya da tek ek farkıyla anlamı çevir | Kafiyem yalnız ekte mi? |
| 14 | Tanığa itiraf ya da kendine şaka (§4.9, §4.10) | Sevgili yerine tanık birine konuş ya da bir satırı kendine gülmeye ayır | Tanık bir şey yapıyor ya da söylüyor mu? Şaka somut mu ve nakarata sızdı mı? |

**Genel test (Carver ve Cohen):** Her satır için iki soru: "Bu bir numara mı?" ve "Bunu söylerken yüzüm kızarır mı?". Numaraysa ya da yüzün kızarmıyorsa at.

---

## 7. Doğrulanamayanlar ve bulunamayanlar

- **Sheila Davis:** Belirli, kaynaklı bir ilke bulamadım; dosyaya almadım.
- **Jimmy Webb, *Tunesmith*:** Kitabın içeriğini doğrulamadım. Yalnız MusicRadar söyleşisini kullandım.
- **Çehov'un ay ışığı maksimi:** Mektubun sonradan yapılmış bir özeti (QI). Mektup metnini Gutenberg ve archive.org'da bulamadım.
- **Özdemir Asaf'a atfedilen "Sana gitme demeyeceğim":** antoloji'de aynı başlıklı bir şiir Cevdet Ayvaz adıyla duruyor. Atıf belirsiz olduğu için kullanmadım.
- **Sait Faik, "Bir insanı sevmekle başlayacaktı her şey":** Bu tam biçimi doğrulayamadım; başlıklarda "başlar" biçimi geçiyor. Kullanmadım.
- **Mahlasın son dörtlükte olması:** Halk şiirinde yerleşik bir bilgi, ama bu oturumdaki kaynakta yok.
- **Tazmin tanımı:** Vikipedi sayfası bulunamadı. Terimi yalnız benzetme olarak kullandım.
- **Birhan Keskin:** Dize alıntılamadım; yalnız bianet'teki ikincil yazıyı kullandım.
- **Turgut Uyar, Cansever, Veysel ve Nâzım okumaları:** Benim teknik okumam. Bu teknikleri anlatan ikincil bir kaynak bulamadım (Uyar için yalnız felsefi okumalar var).
- **Phoebe Bridgers:** NPR sayfası 503 verdi; arama özetlerine dayandım.
- **Joni Mitchell'in 1979 Rolling Stone sözü** ("hardly a dishonest note"): İkinci elden geldiği için kullanmadım.
- **Künyeler:**
  - Doğrulananlar: Şımarık (söz Sezen Aksu), Kuzu Kuzu (Tarkan), Dudu (Nazan Öncel), Hadi Bakalım ve Ünzile (Aysel Gürel / Onno Tunç), Son Verdim Kalbimin İşine ve Sana Ne Kime Ne (Ülkü Aker), Bambaşka Biri (Fikret Şeneş), Hasretinden Prangalar Eskittim (Ahmed Arif / Ahmet Kaya).
  - Sarı Odalar (Sezen Aksu) ve İyileştim (Arda Tan) zayıf kaynaklı.
  - Geri kalan bütün pop ve rap örneklerinde söz yazarı doğrulanmadı; seslendirenden farklı olabilir.
- **Ölçümler:** -mış, ikileme ve m'li ikileme sayımları kaba düzenli ifade ile yapıldı. -mış ve ikileme sayıları yanlış pozitif içerebilir. M'li ikilemede bulunan tek eşleşmeye elle baktım ("mutsuz mutsuz"), m'li ikileme değil.

---

## 8. Kaynaklar

**Türk edebiyatı**

- Garip önsözü: https://www.turkedebiyati.org/?p=26246
- Orhan Veli, Kitabe-i Seng-i Mezar: https://www.antoloji.com/kitabe-i-seng-i-mezar-siiri/
- Nâzım Hikmet, Bugün Pazar: https://ctgl.uiowa.edu/sites/ctgl.uiowa.edu/files/2026-06/Nazim-Hikmet_Bugun-Pazar.pdf
- Turgut Uyar, Göğe Bakma Durağı: https://www.antoloji.com/goge-bakma-duragi-siiri/
- Cemal Süreya, Sizin Hiç Babanız Öldü Mü?: https://www.antoloji.com/sizin-hic-babaniz-oldu-mu-siiri/
- Gündoğdu 2010, Cemal Süreya'nın Şiirinde Sapmalar: https://dergipark.org.tr/en/download/article-file/50601
- Edip Cansever, Masa da Masaymış Ha: https://www.antoloji.com/masa-da-masaymis-ha-siiri/
- Cansever, Tillinghast çevirisi: https://hawksites.newpaltz.edu/fdc/files/2022/03/Sanver-Masa-Table-Mother-Lang-Day-2022.pdf
- Attilâ İlhan, Ben Sana Mecburum: https://www.antoloji.com/ben-sana-mecburum-siiri/
- Attilâ İlhan, Aysel Git Başımdan: https://www.antoloji.com/aysel-git-basimdan-siiri/
- Özdemir Asaf, Yalnızlık Paylaşılmaz: https://www.antoloji.com/yalnizlik-paylasilmaz-siiri/
- Didem Madak (Günal, Türk Dili, Mayıs 2026): https://tdk.gov.tr/wp-content/uploads/2026/06/Erva-Betul-Gunal-_E_-YASAMIN-SIIRE-ETKISI-DIDEM-MADAK-ORNEGI_-14.pdf
- Birhan Keskin (Kalafat, bianet): https://bianet.org/yazi/birhan-keskin-bir-aci-biber-172938
- Sait Faik (Daily Sabah): https://www.dailysabah.com/arts/portrait/everlasting-echoes-of-sait-faik-trailblazer-of-turkish-short-stories
- Sait Faik (Atatürk Ansiklopedisi): https://ataturkansiklopedisi.gov.tr/bilgi/sait-faik-abasiyanik-1906-1954/
- Sabahattin Ali, Aldırma Gönül (bianet): https://bianet.org/yazi/aldirma-gonul-aldirma-185082
- Oğuz Atay (Tural 2016): https://dergipark.org.tr/en/download/article-file/338479
- Oğuz Atay (Apaydın 2007): https://dergipark.org.tr/en/download/article-file/50337

**Halk geleneği**

- Mâni (edebiyat): https://tr.wikipedia.org/wiki/M%C3%A2ni_(edebiyat)
- Koşma (edebiyat): https://tr.wikipedia.org/wiki/Ko%C5%9Fma_(edebiyat)
- Karacaoğlan: https://tr.wikipedia.org/wiki/Karacao%C4%9Flan
- Âşık Veysel: https://tr.wikipedia.org/wiki/%C3%82%C5%9F%C4%B1k_Veysel
- Uzun İnce Bir Yoldayım: https://www.antoloji.com/uzun-ince-bir-yoldayim-siiri/
- Kâtibim: https://en.wikipedia.org/wiki/%C3%9Csk%C3%BCdar%27a_Gider_%C4%B0ken

**Türk pop ustaları ve künyeler**

- Aysel Gürel: https://tr.wikipedia.org/wiki/Aysel_G%C3%BCrel
- Aysel Gürel söz listesi: https://en.wikipedia.org/wiki/List_of_songs_with_lyrics_by_Aysel_G%C3%BCrel
- Ünzile: https://kureansiklopedi.com/detay/unzile-song-e8ea2
- Fikret Şeneş (Bingöl 2026): https://dergipark.org.tr/tr/download/article-file/5831797
- Fikret Şeneş (Cumhuriyet 2015): https://www.cumhuriyet.com.tr/haber/hos-gor-sen-217862
- Ülkü Aker: https://tr.wikipedia.org/wiki/%C3%9Clk%C3%BC_Aker
- Şımarık: https://tr.wikipedia.org/wiki/%C5%9E%C4%B1mar%C4%B1k
- Kuzu Kuzu: https://tr.wikipedia.org/wiki/Kuzu_Kuzu
- Dudu: https://tr.wikipedia.org/wiki/Dudu_(%C5%9Fark%C4%B1)
- Ağlama Bebeğim (Ahmet Kaya): https://en.wikipedia.org/wiki/A%C4%9Flama_Bebe%C4%9Fim
- Dirty, İyileştim: https://lyricsraag.com/iyilestim-dirty-translation/

**Dünya**

- Hemingway, Paris Review: https://thresholdsarchive.org.uk/wp-content/uploads/2010/08/The-Art-of-Fiction-Hemingway.pdf
- Carver, On Writing: https://www.theshortstory.org.uk/writers/Essay-Carver-3.pdf
- Çehov, ay ışığı mektubu: https://quoteinvestigator.com/2013/07/30/moon-glint/
- Cohen, Zollo söyleşisi: https://leonardcohenfiles.com/zollo.html
- Dylan, Chronicles (NYRB): https://www.nybooks.com/articles/2005/03/10/i-is-someone-else/
- Swift, NSAI konuşması: https://thelineofbestfit.com/news/read-taylor-swifts-full-nsai-songwriter-artist-of-the-decade-award-speech
- Joni Mitchell: http://www.jeffreypepperrodgers.com/blog/joni-mitchell-songwriting-interview-blue
- Bridgers (American Songwriter): https://americansongwriter.com/phoebe-bridgers-if-its-not-good-i-just-wont-write-it/
- Bridgers (NPR): https://www.npr.org/2022/04/21/1094219286/phoebe-bridgers-makes-her-lyrics-specific-for-a-reason
- Pattison (Writer's Digest): https://writersdigest.com/wd-books/writing-better-lyrics-excerpt
- Pattison (Sound On Sound): https://www.soundonsound.com/techniques/pat-pattison-writing-better-lyrics
- Tweedy (Austin Kleon): https://austinkleon.com/tag/verbs/
- Tweedy (Penguin Random House): https://www.penguinrandomhouse.com/articles/how-to-write-one-song-excerpt/
- Webb, Wichita Lineman: https://www.musicradar.com/artists/then-he-got-to-and-i-want-you-for-all-time-and-said-ultimately-wichita-lineman-is-about-an-ordinary-man-thinking-extraordinary-thoughts-jimmy-webb-says-that-hearing-billy-joel-deconstruct-the-lyrics-to-his-greatest-song-brought-him-to-tears
- Neruda, Poema 20: https://www.poemas-del-alma.com/poema-20.htm

**Dilbilim**

- Mirativity: https://en.wikipedia.org/wiki/Mirativity
- İkileme: https://tr.wikipedia.org/wiki/%C4%B0kileme
- Korkmaz, TDK ses bilgisi notları: https://www.tdk.gov.tr/wp-content/uploads/2021/02/Zeynep-Korkmaz-_-TR-T%C3%9CRK%C3%87ES%C4%B0N%C4%B0N-SES-B%C4%B0LG%C4%B0S%C4%B0-%C3%9CZER%C4%B0NE-NOTLAR-2-13.pdf
- Akyıldız Ay 2017, ses sembolizmi: https://dergipark.org.tr/download/article-file/387765

**Şarkı sözleri (lrclib, `https://lrclib.net/api/get/<id>`)**

7977316 · 37153321 · 10998268 · 2049977 · 33020807 · 10522715 · 8304486 · 40158033 · 31391037 · 6265116 · 2642458 · 10635447 · 39875316 · 16910030 · 9769625 · 29955483 · 11009016 · 6153498 · 2645510 · 31468108 · 29649775 · 7819508 · 41296470 · 7470292 · 2641748 · 7754173 · 32625238 · 320318 · 7953167 · 1752439 · 24906192 · 7236285 · 9049376 · 15426927 · 40040168 · 31968827 · 2641575 · 40473830 · 7998040 · 36894329 · 29956422 · 33021525 · 9825191 · 14001418 · 6219677 · 32052704 · 2050690 · 42295665 · 11606612 · 32179414 · 42102022 · 41857165 · 12894850 · 34319299 · 2050455 · 7175709
