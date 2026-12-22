"""Senin ses kaydını şarkıya oturtur: hizalar, akort eder, efekt verir, altyapıyla karıştırır.

Kullanım:
  python3 vokal_isle.py <kayit.(m4a|mp3|wav|...)> <sarki_klasoru> --ornekler KLASOR [--tmp KLASOR]
                        [--esik 25] [--kalan 8] [--sertlik 0] [--zaman] [--ton N] [--ad ornek] [--cikti KLASOR] [--klip]
                        [--kayma SN] [--ust 350] [--vokal_db 0]

Ne yapar:
  1. Kaydı şarkının zaman çizelgesine hizalar (kayda ne zaman bastığın önemli değil).
  2. Hangi tonda söylediğini bulur. Farklı bir tonda söylediysen altyapıyı senin tonuna kaydırır.
  3. Akort, varsayılan olarak doğal (tiktok.md §7: hit vokallerin %51'i ızgarada, demomuz %77-82):
     yalnızca --esik centten fazla kaymış notalar düzeltilir ve onlar da tam ortaya değil --kalan cent
     yakınına çekilir. Nota içindeki kayış, düşüş, titreme korunur; dokunulmayan notalar senin gerçek
     kaydındır (yeniden sentezlenmez). --sertlik 1 bilerek "autotune efekti" ister.
  4. --zaman verilirse satır satır zamanlamayı da düzeltir (geç ya da erken girdiğin satırları kaydırır).
  5. Rehber sesle aynı stüdyo işlemleri (studyo.py): vokal sürme, kompresör, EQ, paralel doygunluk, reverb, delay,
     satır sonu yankı atışları; ses varken altyapının ortasında söz bandı (1-4 kHz) 3 dB iner. Çift ses yalnızca son
     nakaratta ve kanca satırlarının ("Utanmasam ...") altında değil. Gürültü azaltma hafif: nefes ve hırıltı kalır.
     Altyapı uretim.py'nin gerçek enstrümanlı altyapısıdır; farklı tonda söylediysen o tonda yeniden üretilir.
  6. Satır satır rapor yazar: hangi satırda geç kaldın, hangi notalarda detone oldun.
  18 Aralık (2), kullanıcının notlarından: yankı hitlerin seviyesine indi (kısa plaka; sürekli eko kapalı; telefonun oda
  kuyruğu cümle sonlarında kısılır: --oda_kes). --satir_esitle / --hece_esitle satırları kendi bölümü içinde eşitler, kısık
  başlayan ve sonu erken sönen heceleri açar. --satir 'V2c:sert=0.75,ust=800,db=1.5' tek satıra özel akort ve ses.
  --telefon 'P1' satırı telefon hattından duyurur; --sesli_not 'Açılış/C1,Açılış/C2' telefona alınmış sesli not gibi.
Yeniden kayıt (yalnız birkaç satır):
  1. python3 vokal_isle.py yeni.m4a <sarki> ... --sadece V1c,V1d --lead_kaydet <depo_disi>/yama1.wav
     (kaydı ne zaman başlattığın önemli değil: hizalama yalnız bu satırlara bakar)
  2. ana kaydı yeniden işle: ... --yama <depo_disi>/yama1.wav=V1c,V1d  (ses seviyesi yerine geçtiği satırlara eşitlenir)
  Melodi sonradan değiştiyse eski kayıt --zamanlama <eski zamanlama.json> ile işlenir.
  Satır adı her yerde kod (V1c), 'Bölüm/kod' ya da '#sıra' (0'dan; '#20' ikinci nakaratın ilk satırı) olabilir.
Birden çok tekrar (19 Aralık 3): tekrarları kayit_sec.py bulur, satır satır sıralar ve buradaki komutları yazar.
  --konusma 'V2b:bilmez miyim;V1b:geçti'  bu hecelerde akort yok (konuşulan, gülünen kelime olduğu gibi kalır)
  --cift_gercek sol.wav,sag.wav           nakaratta yapay çift ses yerine başka tekrarların kaydı (--lead_kaydet çıktıları)
Çıktı: <cikti>/<ad>.mp3 ve <cikti>/<ad>_rapor.md. --cikti verilmezse --tmp klasörüne yazılır: ses kaydı ve ondan
       üretilen her şey depo dışında kalmalı (depo herkese açık). --klip yalnız söylediğin yeri verir (ör. tek nakarat).
Gerekenler: pip install pyworld pedalboard noisereduce pyloudnorm mido soundfile scipy; apt install ffmpeg fluidsynth
            (altyapı için uretim.py ve ornekleri_indir.sh)
Sonra kontrol: rapor ızgarada kalan ses oranını yazar; hedef %45-65 (hit aralığı).
"""
import argparse, json, math, os, subprocess
import numpy as np
import pyworld as pw, pyloudnorm as pyln, noisereduce as nr, soundfile as sf
from scipy.signal import correlate, resample_poly, find_peaks
from scipy.ndimage import uniform_filter1d
import oda, studyo   # rehber sesle aynı stüdyo işlemleri (vokal sürme, doygunluk, çift kayıt, yankı atışları, oyuk)
from pedalboard import (Pedalboard, HighpassFilter, LowpassFilter, Compressor, PeakFilter, HighShelfFilter,
                        LowShelfFilter, Delay, Limiter, Distortion)

ap = argparse.ArgumentParser()
ap.add_argument("kayit"); ap.add_argument("sarki")
ap.add_argument("--tmp", default="/tmp")
ap.add_argument("--ornekler", required=True, help="ornekleri_indir.sh'in indirdiği klasör")
ap.add_argument("--esik", type=float, default=25, help="bu kadar centten az kaymış notalara dokunma")
ap.add_argument("--kalan", type=float, default=8, help="düzeltilen notayı ortadan bu kadar cent uzakta bırak")
ap.add_argument("--sertlik", type=float, default=0.0, help="0 doğal; 1 tam autotune efekti (her notaya uygulanır)")
ap.add_argument("--sertlik_nakarat", type=float, default=None, help="yalnız nakaratlarda bu sertlik (ör. 0,9: Çakal'daki gibi belirgin autotune; kıtalar --sertlik ile doğal kalır)")
ap.add_argument("--yanki_lu", type=float, default=15.0, help="plaka yankısı kuru sesin kaç LU altında (telefon kaydı zaten odalı)")
ap.add_argument("--gecikme_lu", type=float, default=None, help="sürekli dörtlük gecikme kaç LU altında (verilmezse kapalı: önceki hecelerin ekosu cümle sonlarını ıslatıyordu)")
ap.add_argument("--atis_lu", type=float, default=18.0, help="satır sonu yankı atışları kuru sesin kaç LU altında (eskiden 12)")
ap.add_argument("--altyapi", default=None, help="hazır altyapı wav'ı (ör. hype.py'nin <gecici>/hype_altyapi_ton+2.wav'ı); verilmezse uretim.py'ninki")
ap.add_argument("--zaman", action="store_true")
ap.add_argument("--ton", type=int, default=None)
ap.add_argument("--ad", default="senin_sesin_ornek")
ap.add_argument("--cikti", default=None, help="çıktı klasörü; verilmezse --tmp (depo dışı)")
ap.add_argument("--klip", action="store_true", help="yalnız söylenen bölgeyi ver (iki ölçü önce, bir ölçü sonra)")
ap.add_argument("--on_ek", type=float, default=0.0, help="21 Aralık (7): altyapının girişi uzatıldı: vokal bu kadar saniye geç başlar (kayıt, satır zamanları ve --sus eski zamanda kalır; yalnız karışımda kaydırılır). Altyapı yeni zamanda verilir")
ap.add_argument("--kayma", type=float, default=None,
                help="kaydın 0. saniyesi şarkının kaçıncı saniyesi (elle hizalama; olduğu gibi kullanılır). "
                     "Melodiyi serbest söylediysen otomatik hizalama yanlış nakarata oturabilir")
ap.add_argument("--ust", type=float, default=350, help="bu kadar centten fazla kayan notaya dokunma (başka nota söylenmiş say)")
ap.add_argument("--surucu", type=float, default=0.0, help="vokal sürme gücü (0 kapalı, 1 tam). Telefon kaydı zaten seviyeli (otomatik kazanç); ilk kayıtta sürme oynaklığı hit bandının (2,2-4,2 dB) üstüne çıkardı. Stüdyo kaydında 0,5 dene")
ap.add_argument("--soz_db", type=float, default=0.0, help="söz bandını (1,4 ve 3,2 kHz) bu kadar dB aç, 250 Hz altını o kadar kıs (kalın, alçak kayıtta 2-3; kontrol: söz bandında vokal hitlerde altyapının ortanca 3,6 dB üstünde)")
ap.add_argument("--oyuk", type=float, default=3.0, help="ses varken altyapının ortasında 1-4 kHz'i bu kadar dB indir")
ap.add_argument("--vokal_db", type=float, default=0.0, help="vokali bu kadar dB aç (eksi: kıs). Temel: altyapının 2,5 LU üstü, rehberle aynı. Kontrol: vokal − geri kalan hitlerde -4,8 … -0,9 dB (araclar/dinle/vokal_olc.py)")
ap.add_argument("--satir", default="", help="satıra özel ayar: 'V2c:sert=0.75,ust=800,db=1.5;V2d:...'. Anahtar satırın kodu "
                "(V2c) ya da 'Bölüm/kod' (Açılış/C1). sert: o satırda autotune sertliği, ust: dokunulmayan sapma sınırı (cent), "
                "db: o satırın sesi; atis=0: o satırın sonunda yankı atışı yok; govde / tiz / son_db: zincirden sonra o satırda 200 Hz gövde, 4,5 kHz üstü ve son ses (dB; ör. ince "
                "kalan açılışı dolgunlaştırıp müziğin içine almak için). Ör. kıtada melodiyi düz söylediğin satırlar yazılı melodiye çekilir")
ap.add_argument("--satir_esitle", type=float, default=0.0, help="satırların seviyesini birbirine bu oranda yaklaştır (0 kapalı, 0,7 öneri; en çok ±4 dB)")
ap.add_argument("--yama_disi_sus", action="store_true", help="yamaların kapladığı yerin dışında ana kaydı sustur (bütün satırlar yamadan gelince: "
               "ana kayıt yalnız seviye ve renk ölçüsü olur, satır aralarındaki sesi karışıma girmez)")
ap.add_argument("--nefes_kis", type=float, default=0.0, help="perdesiz duraklardaki nefesleri bu kadar dB kıs (0: kapalı; 9 öneri; studyo.nefes_kis)")
ap.add_argument("--nefes_arasi", type=float, default=0.0, help="yalnız satır aralarında ve satır başının önünde, daha gevşek tanıyıcıyla bulunan nefesleri "
                "bu kadar dB kıs (0: kapalı; 18 öneri). 21 Aralık: kullanıcı \"Engeli'den önce nefesim duyuluyor\" dedi; sıkı tanıyıcı Windows "
                "kaydında nefeslerin çoğunu kaçırıyordu, gevşek tanıyıcı da satır içinde nefesli heceyi nefes sanıyordu")
ap.add_argument("--oda_kes", type=float, default=10.0, help="cümle sonlarında kaydın kendi oda yankısını bu kadar dB kıs (telefon kaydı için 10; stüdyo kaydında 0; studyo.kuyruk_kes)")
ap.add_argument("--hece_esitle", type=float, default=0.0, help="satır içinde zayıf başlayan/erken sönen heceleri bu oranda aç (0 kapalı, 0,8 öneri; en çok +8 dB)")
ap.add_argument("--telefon", default="", help="telefon hattından duyulan satırlar (dar bant), virgülle: ör. 'P1' (rehberdeki 'Adın ekranda')")
ap.add_argument("--sesli_not", default="", help="telefonla alınmış sesli not gibi duyulan satırlar, virgülle: ör. 'Açılış/C1' ya da 'Açılış/C1,Açılış/C2'. "
                "Yankı almaz; altında kaydın kendi hışırtısı")
ap.add_argument("--zamanlama", default=None, help="hece zamanlaması (verilmezse <sarki>/zamanlama_orijinal.json). Melodi sonradan "
                "değiştiyse eski kayıt eski zamanlamayla işlenir")
ap.add_argument("--sadece", default="", help="kayıtta yalnız bu satırlar var (yeniden kayıt / yama): 'V1c,V1d'. Hizalama ve akort "
                "yalnız bunlara bakar, geri kalan sessiz bırakılır. --lead_kaydet ile birlikte kullan")
ap.add_argument("--lead_kaydet", default=None, help="akortlu, şarkı zamanına yerleşmiş ham vokali (efektsiz) bu wav'a yaz: başka bir "
                "çalıştırmada --yama ile kullanılır")
ap.add_argument("--perde_onar", action="store_true", help="WORLD'den önce perde izini onar (studyo.perde_onar): oktav kaçırmaları ortancaya, satır sonunda hırıltıya düşen kareler son sağlam perdeye")
ap.add_argument("--sinirlayici", action="store_true", help="son katta yumuşak kırpma yerine ileri bakışlı tepe sınırlayıcı (studyo.sinirla; 20 Aralık: kırpmanın tiz bozulması kullanıcıya 'cızırtı' olarak duyuldu). Bununla --master_db 2,5 öneri")
ap.add_argument("--master_db", type=float, default=1.5, help="son kat: karışım -14 LUFS'a getirildikten sonra yumuşak kırpmaya bu kadar dB "
                "itilir (çıkış -12 LUFS'u geçmez). 1,5 ile tepe/ortalama WAV'da bantta ama hit önizlemeleri gibi 96k MP3'e kodlanınca "
                "14,4 dB (hitler 11,1-13,5); 3,5 ile 13,5. Kırpma artığı nakaratta -35 dB'den -26 dB'ye çıkar: kulakla onaylanmalı")
ap.add_argument("--nefes", type=float, default=0.0, help="yama ve --sadece pencereleri satırdan bu kadar sn önce başlar (0: eski "
                "davranış, 0,15 sn). Satır öncesi nefes yamayla birlikte gelir; önceki satırın kuyruğuna en az 0,2 sn kalır. Öneri 0,45")
ap.add_argument("--son_uzat", type=float, default=0.0, help="22 Aralık: şarkının sonu bu kadar sn uzar (kapanışta son sözden sonra çalan çalar ton kesilmesin)")
ap.add_argument("--kuyruk", type=float, default=0.35, help="yama ve --sadece pencereleri yazılı satır sonundan bu kadar sn sonra kapanır (0,35: eski "
                "davranış). Uzatılan son hece yazılı notadan uzun sürer; 0,35'te 'telefonumm'un sonu kesiliyordu. Seçme akışında 0,9; "
                "sonraki satırın nefesine girmez")
ap.add_argument("--yalniz_lead", action="store_true", help="--lead_kaydet yazıldıktan sonra dur: stüdyo işlemleri, altyapı ve karışım "
                "yapılmaz (çok tekrarlı kayıtta her tekrar için bir kez çalışır; kayit_sec.py bunu kullanır)")
ap.add_argument("--yama_sessiz", type=float, default=8.0, help="ana kayıtta yamanın yerindeki satırlar şarkının ortanca satırından bu kadar dB "
                "kısıksa (orada söylenmemiş) yama onlara değil bölümün öbür satırlarına, yoksa bütün şarkıya eşitlenir")
ap.add_argument("--yama_renk", type=float, default=0.0, help="yamanın rengini ana kayda eşitle (stüdyodaki EQ Match): ortalama "
                "tayflar 1/3 oktav yumuşatılıp karşılaştırılır, fark en çok bu kadar dB düzeltilir (0 kapalı; başka aygıtla "
                "alınmış kayıttan yama için 6 öneri)")
ap.add_argument("--yama", action="append", default=[], help="'DOSYA=V1c,V1d': ana kayıttaki bu satırların yerine --lead_kaydet ile "
                "yazılmış yeni kaydı koy (ses seviyesi ana kayda eşitlenir). Birden çok verilebilir")
ap.add_argument("--hava", type=float, default=0.0, help="6,5 kHz üstünü bu kadar dB aç (ıslık kesiciden önce; telefon kaydında 3). Kontrol: vokal kanalında 6-10 kHz payı hitlerde 0,02 (0,02-0,03), 10 kHz üstü 0,01")
ap.add_argument("--sik", type=float, default=0.0, help="vokal veriyolu sıkıştırması: tepeden bu kadar dB yumuşak kırpma ile birlikte 4:1 kompresör (0 kapalı; 2,5 öneri; studyo.sikistir)")
ap.add_argument("--sik_esik", type=float, default=-28.0, help="--sik kompresörünün eşiği, tepeye göre dB (21 Aralık saflık ölçüsü: Windows kaydında -20 öneri; -28 her şeyi sıkıştırıp nefesi ve odayı açıyordu)")
ap.add_argument("--sik_oran", type=float, default=4.0, help="--sik kompresörünün oranı (öneri 3)")
ap.add_argument("--sik_atak", type=float, default=5.0, help="--sik kompresörünün atağı, ms (öneri 10: ünsüz başları ezilmesin)")
ap.add_argument("--sik_birak", type=float, default=120.0, help="--sik kompresörünün bırakışı, ms (öneri 150)")
ap.add_argument("--k1_esik", type=float, default=-22.0, help="zincirin ilk kompresörünün eşiği, dBFS (öneri -18)")
ap.add_argument("--k1_oran", type=float, default=3.5, help="zincirin ilk kompresörünün oranı (öneri 2,5)")
ap.add_argument("--k1_atak", type=float, default=5.0, help="zincirin ilk kompresörünün atağı, ms (öneri 10)")
ap.add_argument("--surucu_perde", action="store_true", help="vokal sürücü yalnız perdeli yerden ölçer; uzun perdesiz yerde (nefes, durak) yükseltmez (studyo.surucu ses=)")
ap.add_argument("--hava_son", type=float, default=0.0, help="nefes kısıcılardan SONRA 10 kHz üstünü bu kadar dB aç (öneri 3,5). --hava ıslık kesiciden önce; o konumda nefeslerin ağırlık merkezini 4,2/4,8 kHz sınırının üstüne itip nefes_bul'u kaçırtıyordu")
ap.add_argument("--cift_gercek_db", type=float, default=0.0, help="gerçek çift sesin (--cift_gercek) yapay çift sese göre ek kazancı, dB (öneri -3)")
ap.add_argument("--cift_hpf", type=float, default=150.0, help="gerçek çift sesin alt kesimi, Hz (öneri 200: çift ses gövdeyi bulandırmasın)")
ap.add_argument("--yerlestir", default="eski", choices=["eski", "yeni"], help="21 Aralık: --zaman satır yerleştirme. eski: boşluk ortasında 15 ms doğrusal (ağırlık toplamı sınırda 2: +6 dB, 30 ms); yeni: kaymaları farklı komşularda en sessiz 10 ms'de 40 ms eş-güç geçiş, aynı kaymada ek yok; --sadece dışı satırlar komşunun kaymasını alır")
ap.add_argument("--nefes_zarf", type=float, default=0.0, help="21 Aralık: ölçülen satır zamanlarıyla satır arası nefes zarfı, dB (24 öneri; 0 kapalı). Zincirden SONRA, nefes_kis'in ardından; --nefes_arasi 0 ile kullan")
ap.add_argument("--nefes_zarf_uzun", type=float, default=40.0, help="önceki sesten 1,2 sn'den uzun sonra başlayan satırın önü, dB")
ap.add_argument("--yama_gecis", type=float, default=0.0, help="21 Aralık: yamalar satır başına tek dosya, dosya değişimi boşluğun kısılmış ortasında bu kadar sn eş-güç geçiş (0,12 öneri; 0: eski pencere karışımı). Ana kayıt karışmaz")
ap.add_argument("--kenar_yumusak", action="store_true", help="21 Aralık: nefes_kis kenarı 60 ms dB-kosinüs, kuyruk_kes kazancı 90 ms Hann (eski: 20 ms doğrusal, 30 ms kutu)")
ap.add_argument("--dogal_zaman", action="store_true", help="--zaman olmadan: satırlar kaydırılmaz, söylendiği yerde kalır (21 Aralık: kullanıcı 'duruşlarım, "
                "uzatmalarım güzeldi' dedi). Satır pencereleri (çift ses, atış, eşitleme, nefes zarfı) her satırın kendi dosyasındaki "
                "perde kaymasıyla söylendiği yere taşınır (--lead_kaydet yanına yazılan .json'dan); satır sonu ölçülen ses sonuna uzar")
ap.add_argument("--sus", default=None, help="'a-b[:rampa[:dB]];...' (sn): zincirden sonra bu aralıklar kısılır (öntanımlı rampa 0,03 sn, 30 dB); "
                "kuru ses, gerçek çift sesler, yankı ve atışlar hepsi (elle işaretlenen nefes/yutkunma; uzun rampayla satır sonu sönümü)")
ap.add_argument("--nefes_koru", action="store_true", help="nefes_kis perdeli (sesli) yerlere dokunmaz; ölçülen satır sonu kesintisiz süren uzun ünlüye kadar uzar (kalın seste uzun ünlü nefes ya da kuyruk sanılıyordu)")
ap.add_argument("--pencere_olc", action="store_true", help="21 Aralık: çift ses, gerçek çift ses ve atış pencereleri ölçülen ses sonunda kapanır, kenarlar uzun (eski: yazılı sonda, 20-50 ms)")
ap.add_argument("--kapi", type=float, default=0.0, help="aşağı genişletici derinliği, dB (0 kapalı; 8 öneri; studyo.genislet): sıkıştırmanın duraklarda yükselttiği oda gürültüsünü indirir")
ap.add_argument("--islik", type=float, default=7.0, help="ıslık kesici derinliği, dB (0 kapalı; studyo.sibilant). Kontrol: vokal kanalında 3-6 kHz payı hitlerde 0,02 (0,01-0,04)")
ap.add_argument("--kita_alt", type=float, default=0.0, help="kıta satırlarında 240 Hz altını bu kadar dB kıs (alçaktan söylenen kıtada 3-4). Kontrol: vokal kanalında 250 Hz altı pay hitlerde 0,12 (0,08-0,27)")
ap.add_argument("--cift_nakarat", type=float, default=None, help="iki yana çift ses, nakarat ve nakarat sonrasında (kazanç; 0,45 öneri). Verilmezse eski davranış: yalnız son nakaratta, kanca satırları hariç. "
                "Kontrol: vokal kanalında yan/orta hitlerde -12,1 dB (-13,2 … -10,2), sol-sağ ilintisi 0,88")
ap.add_argument("--cift_kita", type=float, default=0.0, help="--cift_nakarat verildiğinde öbür bölümlerdeki çift ses kazancı (0,2 öneri; açılış ve kapanış tek kalır)")
ap.add_argument("--son_serbest", type=float, default=0.0, help="satır sonu notalarında (ardından en az 0,2 sn boşluk olan nota) sert akort yazılı notaya "
                "düzleştirmez; söylediğin perde gamın en yakın basamağına oturur (60 ms'den kısa oynamalar sayılmaz): sonda yaptığın düşüş "
                "basamak olarak kalır. 0 kapalı, 1 tam. Kontrol: hitlerde duraklamadan önceki uzun hecelerin yalnız %4'ü düz (dinleme_olcumu.md §5.2)")
ap.add_argument("--konusma", default="", help="akort uygulanmayacak heceler: 'V2b:bilmez miyim;V1b:geçti' (satırdaki kelime) ya da "
                "'#15:11-14' (satırın 11.-14. heceleri). Konuşur gibi ya da gülerek söylenen yer yazılı notaya çekilmez")
ap.add_argument("--cift_hizala", type=float, default=0.0, help="--cift_gercek kayıtlarını ana sese hizala (stüdyodaki VocAlign): "
                "çift sesin ana sesten en çok kaç sn kayık aranacağı; 0 = hizalama yok (eski davranış), öneri 0,2")
ap.add_argument("--cift_gercek", default=None, help="'sol.wav,sag.wav' (ya da tek dosya): nakarat satırlarında yapay çift ses yerine bu "
                "kayıtlar iki yana (--lead_kaydet çıktısı; --cift_nakarat kazancıyla). Dosyada sesi olmayan satırda yapay çift ses kalır")
ap.add_argument("--gam_cek", type=float, default=0.0, help="yazılı notadan --ust'ten fazla ayrılan (başka nota söylenmiş) kıta notalarını gamın en yakın "
                "sesine bu oranda çek (0 kapalı: nota olduğu gibi kalır; 0,8 öneri). Konuşur gibi söylenen kıtada notaların bir bölümü "
                "yazılı ezgiden ayrılır; onlar akortsuz kalınca altyapıyla sürtüşür")
ap.add_argument("--eq", default="", help="vokal kanalına ek ton ayarı: 'Hz:dB:Q;...' (ör. '3000:-5:1;700:1.5:0.8'). Kayıt cihazı değişince "
                "zincirin parlaklığı da değişir (zincir ilk telefon kaydına göre kuruldu); kontrol: dinle/vokal_bant.py ile vokal "
                "kanalının bant payları aynı perdeden söyleyen hitlerle karşılaştırılır")
ap.add_argument("--dokum", default=None, help="perde dökümü (.npz) buraya yazılır: f0, düzeltme, hizalama; depo dışı bir yol ver")
ap.add_argument("--akort", default="eski", choices=["eski", "dogal"], help="dogal: notanın merkezini (kendi notan) gama/yazılı notaya taşır, nota içi oynama ve geçişler kalır")
ap.add_argument("--d_guc_kita", type=float, default=1.0); ap.add_argument("--d_guc_nak", type=float, default=1.0)
ap.add_argument("--d_kalan", type=float, default=3.0); ap.add_argument("--d_hiz", type=int, default=10)
ap.add_argument("--d_drift", type=float, default=0.8); ap.add_argument("--d_drift_max", type=float, default=0.3)
ap.add_argument("--d_titreme_kita", type=float, default=0.65); ap.add_argument("--d_titreme_nak", type=float, default=0.7)
ap.add_argument("--d_yakin", type=float, default=70.0); ap.add_argument("--d_tavan", type=float, default=250.0)
ap.add_argument("--d_bekle", type=int, default=12)
ap.add_argument("--kaydirici", default="world", choices=["world", "psola"], help="perde kaydırıcı: world (eski) ya da psola (Praat overlap-add, göreli)")
A = ap.parse_args()

FS, FP, HOP = 44100, 5.0, 0.01           # örnekleme, WORLD çerçevesi (ms), hizalama çerçevesi (sn)
HERE = os.path.dirname(os.path.abspath(__file__))
Z = json.load(open(A.zamanlama or os.path.join(A.sarki, "zamanlama_orijinal.json"), encoding="utf-8"))
BEAT = 60 / Z["bpm"]

def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(FS), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)

# ---------- 1. Kayıt: temizle, perde çıkar ----------
x = load(A.kayit)
x = x / (np.max(np.abs(x)) + 1e-9) * 0.9
x = nr.reduce_noise(y=x, sr=FS, stationary=True, prop_decrease=0.4)   # yalnız oda uğultusu; nefes kalsın
x16 = resample_poly(x, 160, 441)
f0, tpos = pw.harvest(x16, 16000, f0_floor=65, f0_ceil=900, frame_period=FP)
if A.perde_onar:                                                              # 20 Aralık: harvest'in oktav kaçırmaları ve hırıltılı satır sonları
    f0, n_on = studyo.perde_onar(f0, FP); print(f"perde onarıldı: {n_on} kare / {int((f0 > 0).sum())}")   # yanlış perdeyle sentez "cızırtı" yapıyordu
sp = pw.cheaptrick(x, f0, tpos, FS)
apr = pw.d4c(x, f0, tpos, FS)
st = np.where(f0 > 0, 12 * np.log2(np.maximum(f0, 1) / 440) + 69, np.nan)   # yarım ses cinsinden
k = int(round(HOP * 1000 / FP))
su = st[::k]; vu = (~np.isnan(su)).astype(float)                            # 10 ms çerçeve

def _eslesir(spec, sec, key, sira=None):
    return spec == key or spec == f"{sec}/{key}" or (sira is not None and spec == f"#{sira}")
SATIR = {}                                                                   # --satir: kod -> {sert, ust, db}
for parca in filter(None, (t.strip() for t in A.satir.split(";"))):
    k, _, v = parca.partition(":")
    SATIR[k.strip()] = {a.strip(): float(b) for a, b in (kv.split("=") for kv in v.split(",") if "=" in kv)}
def satir_ayar(li, ad, varsayilan):
    l = Z["satirlar"][li]
    for k, d in SATIR.items():
        if _eslesir(k, l["sec"], l["key"], li) and ad in d: return d[ad]
    return varsayilan
def secili(liste):
    specs = [t.strip() for t in liste.split(",") if t.strip()]
    return [i for i, l in enumerate(Z["satirlar"]) if any(_eslesir(t, l["sec"], l["key"], i) for t in specs)]

# ---------- 2. Beklenen melodi (şarkı zamanında) ----------
notes, lines, nhece = [], [], []                                             # nhece: her notanın (satır, hece sırası)
for li, ln in enumerate(Z["satirlar"]):
    ns = [(m, a, b) for sy in ln["syl"] for m, a, b in sy["n"]]
    notes += [(m, a, b, li) for m, a, b in ns]
    nhece += [(li, si) for si, sy in enumerate(ln["syl"]) for _ in sy["n"]]
    lines.append((ln["sec"], ln["text"], ns[0][1], ns[-1][2]))
def _duz(t): return "".join(c for c in t.replace("I", "ı").replace("İ", "i").lower() if c.isalpha())
KONUSMA = set()                                                              # --konusma: (satır, hece) çiftleri
for parca in filter(None, (t.strip() for t in A.konusma.split(";"))):
    k, _, v = parca.partition(":"); v = v.strip()
    for li in secili(k.strip()):
        hec = [_duz(sy["t"]) for sy in Z["satirlar"][li]["syl"]]
        if v and v.replace("-", "").isdigit():
            a, _, b = v.partition("-"); KONUSMA |= {(li, si) for si in range(int(a) - 1, int(b or a))}; continue
        tam, ara = "".join(hec), _duz(v); c0 = tam.find(ara)
        if c0 < 0 or not ara: raise SystemExit(f"--konusma: '{v}' satırda yok: {Z['satirlar'][li]['text']}")
        bas = np.cumsum([0] + [len(h) for h in hec])                         # hecelerin harf sınırları
        KONUSMA |= {(li, si) for si in range(len(hec)) if bas[si] < c0 + len(ara) and bas[si + 1] > c0}
NE = int((Z["sure"] + 10) / HOP)
se = np.full(NE, np.nan)
SADECE = set(secili(A.sadece)) if A.sadece else None                       # --sadece: yalnız bu satırlar söylendi
for m, a, b, li in notes:
    if SADECE is None or li in SADECE: se[int(a / HOP):int(b / HOP)] = m
ne = (~np.isnan(se)).astype(float)

def score(o, T, i0=0, i1=None, weight_miss=0.5):
    """Kullanıcı çerçevesi u -> şarkı çerçevesi u + o. Perde sınıfı uyumu (oktavdan bağımsız) - boşta ses cezası."""
    u = np.arange(len(su)); s = u + o
    ok = (s >= max(i0, 0)) & (s < min(i1 if i1 else NE, NE))
    u, s = u[ok], s[ok]
    both = (vu[u] > 0) & (ne[s] > 0)
    pc = 0.5 + 0.5 * np.cos(2 * np.pi * (su[u][both] - se[s][both] - T) / 12)
    miss = np.sum((vu[u] > 0) & (ne[s] == 0))
    return pc.sum() - weight_miss * miss

# Kaba hizalama: ses var/yok örüntüsü, sonra perde ile ince ayar
c = correlate(ne, vu, mode="full"); lags = np.arange(len(c)) - (len(vu) - 1)
peaks, _ = find_peaks(c, distance=int(0.5 / HOP)); peaks = peaks[np.argsort(c[peaks])[::-1][:8]]
best = (-1e18, 0, 0)
adaylar = ([[int(round(A.kayma / HOP))]] if A.kayma is not None                # elle verilen kayma olduğu gibi kullanılır
           else [range(lags[p] - 30, lags[p] + 31, 2) for p in peaks])
for aralik in adaylar:
    for o in aralik:
        for T in ([A.ton % 12] if A.ton is not None else range(12)):
            sc = score(o, T)
            if sc > best[0]: best = (sc, o, T)
_, O, T = best
for o in (range(O - 3, O + 4) if A.kayma is None else []):
    sc = score(o, T)
    if sc > best[0]: best = (sc, o, T)
_, O, T = best
TON = A.ton if A.ton is not None else ((T + 6) % 12) - 6                      # -6..+5 yarım ses
u = np.arange(len(su)); s = u + O; ok = (s >= 0) & (s < NE) & (vu > 0) & (ne[np.clip(s, 0, NE - 1)] > 0)
OKT = int(round(np.nanmedian(su[u[ok]] - se[s[ok]] - TON) / 12)) if ok.any() else 0
print(f"hizalama: kaydın {O * HOP:+.2f} sn kaydırıldı | ton: {TON:+d} yarım ses | oktav: {OKT:+d}")

# ---------- 3. Satır satır zamanlama ----------
shift = []                                                                   # sn, kullanıcı -> şarkı ek kayma
for li, (sec, txt, ls, le) in enumerate(lines):
    kay = satir_ayar(li, "kay", None)                                        # 21 Aralık: --satir "#N:kay=0" elle kayma (sn); perde
    if kay is not None: shift.append(float(kay)); continue                   # aramasının sınıra dayandığı satırlar (#18, #27, #32)
    i0, i1 = int((ls - 0.2) / HOP), int((le + 0.2) / HOP)
    base = score(O, T, i0, i1, 0.8)
    bd, bs = 0, base
    for d in range(-40, 41, 2):
        sc = score(O + d, T, i0, i1, 0.8)
        if sc > bs + 3: bd, bs = d, sc
    shift.append(bd * HOP)
if SADECE is not None and A.yerlestir == "yeni":                             # 21 Aralık: söylenmeyen satırda nota yok, arama keyfi kayma
    for li in range(len(lines)):                                             # veriyordu; komşu söylenen satırın kayması (önce sonraki:
        if li not in SADECE:                                                 # onun nefesi bu bölgeye düşer)
            shift[li] = shift[li + 1] if li + 1 in SADECE else (shift[li - 1] if li - 1 in SADECE else 0.0)

# ---------- 4. Akort ----------
corr = np.full(len(f0), np.nan)
GAM = {(7 + TON + d) % 12 for d in (0, 2, 3, 5, 7, 8, 10, 11)}            # şarkının gamı (Sol minör + yeden), senin tonunda
acc_before, touched, skipped, serbest, konusulan, gamli = [], 0, 0, 0, 0, 0
GAM7 = sorted((7 + TON + d) % 12 for d in (0, 2, 3, 5, 7, 8, 10))            # doğal minör: basamaklama yeden sesine oturmaz
SONNOTA = {i for i, (m, a, b, li) in enumerate(notes) if i + 1 == len(notes) or notes[i + 1][1] - b >= 0.2 or notes[i + 1][3] != li}
def basamakla(c, bas, pay=0.3, bekle=12):
    """c (yarım ses, nan olabilir) -> gam basamakları; 'bas' notasından başlar, başka basamağa ancak ona 'pay' kadar daha yakın
    olarak 'bekle' çerçeve (5 ms) kalırsa geçer: titreme ve kısa kaymalar düz kalır, gerçek düşüş basamak olur."""
    out = np.full(len(c), float(bas)); durum = float(bas); aday, say = None, 0
    for j, x in enumerate(c):
        if not np.isnan(x):
            q = int(round(x)); yakin = float(min((g for g in range(q - 2, q + 3) if g % 12 in GAM7), key=lambda g: abs(g - x)))
            if yakin != durum and abs(x - durum) > abs(x - yakin) + pay:
                aday, say = (yakin, say + 1) if aday == yakin else (yakin, 1)
                if say >= bekle: durum = yakin; out[j - say + 1:j] = durum; aday, say = None, 0
            else: aday, say = None, 0
        out[j] = durum
    return out
def dogal_corr():
    """Doğal akort: her sesli parça kendi notalarına bölünür (gama histerezisli oturtma, 40 ms yumuşatılmış
    perde); her notaya TEK sabit kaydırma (merkez = orta %60'ın ortancası -> yazılı nota d_yakin cent içindeyse o, değilse gamın en
    yakın sesi), d_kalan yumuşak ölü bant; uzun notalarda sınırlı kayma (drift) düzeltmesi; nota içi oynamanın d_titreme kadarı kalır."""
    from scipy.ndimage import median_filter
    tgt_frame = np.full(len(st), np.nan)
    for m_, a_, b_, li_ in notes:
        if SADECE is not None and li_ not in SADECE: continue
        j0, j1 = int((a_ - O * HOP - shift[li_] + 0.02) / (FP / 1000)), int((b_ - O * HOP - shift[li_] - 0.01) / (FP / 1000))
        if j1 > j0 >= 0: tgt_frame[j0:min(j1, len(st))] = m_ + TON + 12 * OKT
    GL = sorted(GAM); cr_ = np.full(len(st), np.nan)
    def snap_h(c, pay=0.3, bekle=12):
        out = np.empty(len(c)); q = int(round(c[0])); durum = float(min((g for g in range(q - 2, q + 3) if g % 12 in GL), key=lambda g: abs(g - c[0])))
        aday, say = None, 0
        for j, xx in enumerate(c):
            q = int(round(xx)); yakin = float(min((g for g in range(q - 2, q + 3) if g % 12 in GL), key=lambda g: abs(g - xx)))
            if yakin != durum and abs(xx - durum) > abs(xx - yakin) + pay:
                aday, say = (yakin, say + 1) if aday == yakin else (yakin, 1)
                if say >= bekle: durum = yakin; out[j - say + 1:j] = durum; aday, say = None, 0
            else: aday, say = None, 0
            out[j] = durum
        return out
    for li_ in range(len(lines)):
        if SADECE is not None and li_ not in SADECE: continue
        nak = lines[li_][0] in ("Nakarat", "Son nakarat")
        guc = satir_ayar(li_, "guc", A.d_guc_nak if nak else A.d_guc_kita)
        tit = satir_ayar(li_, "titreme", A.d_titreme_nak if nak else A.d_titreme_kita)
        if not guc: continue
        ua_ = lines[li_][2] - O * HOP - shift[li_] - 0.1; ub_ = lines[li_][3] - O * HOP - shift[li_] + 0.5
        j0, j1 = max(0, int(ua_ / (FP / 1000))), min(len(st), int(ub_ / (FP / 1000)))
        sg = st[j0:j1]; ix = np.where(~np.isnan(sg))[0]
        if len(ix) < 4: continue
        for r in np.split(ix, np.where(np.diff(ix) > 1)[0] + 1):
            if len(r) < 4: continue
            c = sg[r]
            cs = uniform_filter1d(median_filter(c, size=min(5, len(c)), mode="nearest"), size=min(8, len(c)), mode="nearest")
            steps = snap_h(cs, bekle=A.d_bekle); out = np.full(len(c), np.nan)
            for s_ in np.split(np.arange(len(c)), np.where(np.diff(steps) != 0)[0] + 1):
                if len(s_) < 12: continue
                cen = float(np.median(c[s_[int(len(s_) * .2):max(int(len(s_) * .8), int(len(s_) * .2) + 1)]]))
                hedef = steps[s_[0]]; tg = tgt_frame[j0 + r[s_[len(s_) // 2]]]
                if not np.isnan(tg) and abs(cen - tg) * 100 <= A.d_yakin: hedef = tg
                off = hedef - cen
                if abs(off) * 100 > A.d_tavan: out[s_] = 0.0; continue
                out[s_] = guc * np.sign(off) * max(abs(off) - A.d_kalan / 100, 0)
                if A.d_drift > 0 and len(s_) >= 80:
                    slow = uniform_filter1d(c[s_], size=50, mode="nearest")
                    dr = np.clip(A.d_drift * guc * ((hedef - slow) - off), -A.d_drift_max, A.d_drift_max); dr[np.abs(c[s_] - hedef) > 1.0] = 0.0
                    tp = np.ones(len(s_)); e = min(16, len(s_) // 4); tp[:e] = np.linspace(0, 1, e); tp[-e:] = np.linspace(1, 0, e)
                    out[s_] = out[s_] + uniform_filter1d(dr, size=10) * tp
                if tit < 1.0 and len(s_) >= 40:
                    res = c[s_] - uniform_filter1d(c[s_], size=30, mode="nearest")
                    tp = np.ones(len(s_)); e = min(10, len(s_) // 4); tp[:e] = np.linspace(0, 1, e); tp[-e:] = np.linspace(1, 0, e)
                    out[s_] = out[s_] - (1 - tit) * res * tp
            cr_[j0 + r] = out
    return cr_
for ni, (m, a, b, li) in enumerate(notes):
    if SADECE is not None and li not in SADECE: continue
    ua, ub = a - O * HOP - shift[li], b - O * HOP - shift[li]                # notayı gerçekte söylediğin an
    i0, i1 = int((ua + 0.02) / (FP / 1000)), int((ub - 0.01) / (FP / 1000))
    if i1 <= i0 or i0 < 0 or i1 > len(f0): continue
    seg = st[i0:i1]; v = ~np.isnan(seg)
    if v.sum() < 3: acc_before.append((li, None)); continue
    if nhece[ni] in KONUSMA:               # konuşulan/gülünen hece: perdesi olduğu gibi kalır, nota sayımına girmez
        corr[i0:i1][v] = 0.0; konusulan += 1; continue
    tgt = m + TON + 12 * OKT
    mid = seg[int(len(seg) * .2):max(int(len(seg) * .8), int(len(seg) * .2) + 1)]
    med = np.nanmedian(mid) if np.any(~np.isnan(mid)) else np.nanmedian(seg)
    dev = 100 * (med - tgt); acc_before.append((li, dev))
    sert = A.sertlik_nakarat if A.sertlik_nakarat is not None and lines[li][0] in ("Nakarat", "Son nakarat") else A.sertlik
    sert = satir_ayar(li, "sert", sert); ust = satir_ayar(li, "ust", A.ust)
    if abs(dev) > ust:                     # büyük olasılıkla perde izleme hatası ya da bilerek başka nota
        if sert >= 0.5 and abs(dev) < 700:   # autotune gibi: yazılı notaya değil, gamdaki en yakın notaya çek
            q = int(round(med)); hedef = min((c for c in (q - 1, q, q + 1) if c % 12 in GAM), key=lambda c: abs(c - med))
            corr[i0:i1][v] = sert * (hedef - seg[v]); touched += 1; continue
        if A.gam_cek > 0 and abs(dev) < 700:   # kıtada yazılı ezgiden bilerek ayrılmış nota: kendi notası kalır, gamın en yakın sesine oturur
            q = int(round(med)); hedef = min((c for c in (q - 1, q, q + 1) if c % 12 in GAM7), key=lambda c: abs(c - med)); d = 100 * (hedef - med)
            if abs(d) > A.esik: corr[i0:i1][v] = A.gam_cek * (d - np.sign(d) * A.kalan) / 100; gamli += 1; continue
        corr[i0:i1][v] = 0.0; skipped += 1; continue
    if sert == 0 and abs(dev) <= A.esik:
        corr[i0:i1][v] = 0.0; continue
    note_shift = -(dev - np.sign(dev) * min(abs(dev), A.kalan)) / 100   # ortaya değil, --kalan cent yakınına
    hedef = np.full(len(seg), float(tgt))
    if A.son_serbest > 0 and sert >= 0.5 and ni in SONNOTA:                # satır sonu: gövde yazılı notada, oynadığın yer gam basamağında
        hedef = tgt + A.son_serbest * (basamakla(seg + (tgt - med), tgt) - tgt); serbest += 1
    corr[i0:i1][v] = sert * (hedef[v] - seg[v]) + (1 - sert) * note_shift
    touched += 1
voiced = f0 > 0
# notaların dışındaki sesli çerçeveler: komşu notalardan ara değer, hiç nota yoksa dokunma
idx = np.arange(len(f0)); runs = np.split(idx[voiced], np.where(np.diff(idx[voiced]) > 1)[0] + 1)
for r in runs:
    if len(r) == 0: continue
    cr = corr[r]; good = ~np.isnan(cr)
    corr[r] = np.interp(r, r[good], cr[good]) if good.any() else 0.0
# --satir "#N:gam=0.85": şiir/konuşma gibi okunan satır. Yazılı notalara değil, kendi ezgisinin gamdaki basamaklarına
# çekilir (Auto-Tune'un gam kipi gibi): perde sürekli kaymaz, her hece bir notada tutulur. Hece zamanı yazılı notalarla
# örtüşmese de çalışır (hece hizası gerekmez). Değer: çekme gücü (0-1).
gamli_satir = 0
for li in range(len(lines)):
    g = satir_ayar(li, "gam", 0.0)
    if not g or (SADECE is not None and li not in SADECE): continue
    ua = lines[li][2] - O * HOP - shift[li] - 0.05; ub = lines[li][3] - O * HOP - shift[li] + 0.4
    i0, i1 = max(0, int(ua / (FP / 1000))), min(len(st), int(ub / (FP / 1000)))
    seg = st[i0:i1]; idx = np.where(~np.isnan(seg))[0]
    if len(idx) < 4: continue
    for r in np.split(idx, np.where(np.diff(idx) > 1)[0] + 1):
        if len(r) < 4: continue
        c = seg[r]; q = int(round(np.median(c[:min(len(c), 8)])))
        bas = float(min((p for p in range(q - 2, q + 3) if p % 12 in GAM7), key=lambda p: abs(p - c[0])))
        corr[i0 + r] = g * (basamakla(c, bas) - c)
    gamli_satir += 1
if gamli_satir: print(f"gam kipi: {gamli_satir} satır kendi ezgisinin gam basamaklarına çekildi")
if A.akort == "dogal":                                                         # 21 Aralık: kendi notalarının merkezi
    corr = dogal_corr()
    for r in runs:
        if len(r) == 0: continue
        cr = corr[r]; good = ~np.isnan(cr)
        corr[r] = np.interp(r, r[good], cr[good]) if good.any() else 0.0
corr = np.nan_to_num(np.clip(corr, -7, 7))
# Düzeltme eğrisinin yumuşatması (Auto-Tune'un "retune speed"i): sert akortta kısa pencere. 21 Aralık: --sertlik_nakarat 0,8
# bütün şarkıyı kısa pencereye geçiriyordu, kıtada nota içi oynama Poizi'nin yarısının altına indi (robotik). Pencere bölüme göre.
c_hiz, c_yav = uniform_filter1d(corr, size=3), uniform_filter1d(corr, size=8)
if A.akort == "dogal":
    corr = uniform_filter1d(corr, size=A.d_hiz)
elif (A.sertlik_nakarat or 0) >= 0.8 and A.sertlik < 0.8:
    nm = np.zeros(len(corr))
    for li in range(len(lines)):
        if lines[li][0] not in ("Nakarat", "Son nakarat"): continue
        ua = lines[li][2] - O * HOP - shift[li] - 0.05; ub = lines[li][3] - O * HOP - shift[li] + 0.4
        nm[max(0, int(ua / (FP / 1000))):min(len(nm), int(ub / (FP / 1000)))] = 1.0
    nm = uniform_filter1d(nm, size=10)
    corr = nm * c_hiz + (1 - nm) * c_yav
else:
    corr = c_hiz if max(A.sertlik, A.sertlik_nakarat or 0) >= 0.8 else c_yav
f0n = np.where(voiced, f0 * 2 ** (corr / 12), 0.0)

def synth(f, cents=0.0):
    y = pw.synthesize(np.where(f > 0, f * 2 ** (cents / 1200), 0.0), sp, apr, FS, FP)
    return y[:len(x)] if len(y) >= len(x) else np.pad(y, (0, len(x) - len(y)))
# Yalnızca düzeltilen yerler yeniden sentezlenir; geri kalanı senin ham kaydın (nefes, hırıltı, oda)
w = (np.abs(corr) > 0.01).astype(float)
w = np.clip(uniform_filter1d(np.convolve(w, np.ones(5), "same").clip(0, 1), size=5), 0, 1)   # 25 ms yumuşak geçiş
wt = np.interp(np.arange(len(x)) / FS, tpos, w)
def psola(xx, corr_c):
    """Praat overlap-add (PSOLA), göreli: hedef perde = kaydın kendi periyotları (Praat darbeleri, 1/periyot; titreşim ve
    jitter kalır) x 2^(corr/12). Kimlik testinde (corr=0) HNR ham kayıtla aynı, zarf farkı 0,9-1,0 dB (WORLD 2,4-2,6 dB)."""
    import parselmouth
    from parselmouth.praat import call
    snd = parselmouth.Sound(xx, FS); man = call(snd, "To Manipulation", 0.01, 65, 600)
    pp = call(man, "Extract pulses"); n = call(pp, "Get number of points")
    t = np.array([call(pp, "Get time from index", i) for i in range(1, n + 1)])
    per = np.diff(t); mid = (t[1:] + t[:-1]) / 2; ok = (per > 1 / 600) & (per < 1 / 65)
    hz = 1 / per[ok] * 2 ** (np.interp(mid[ok], tpos, corr_c) / 12)
    yeni = call("Create PitchTier", "p", 0, len(xx) / FS)
    for t_, v_ in zip(mid[ok], hz): call(yeni, "Add point", float(t_), float(v_))
    call([yeni, man], "Replace pitch tier")
    y = np.asarray(call(man, "Get resynthesis (overlap-add)").values[0])
    return y[:len(xx)] if len(y) >= len(xx) else np.pad(y, (0, len(xx) - len(y)))
lead_u = x * (1 - wt) + (psola(x, corr) if A.kaydirici == "psola" else synth(f0n)) * wt

def grid_stats(f):
    c = 1200 * np.log2(f[f > 0] / 440.0); c = (c + 50) % 100 - 50
    return 100 * np.mean(np.abs(c) <= 15)
if A.dokum:                                                                  # inceleme için perde dökümü (depo dışı yazılmalı)
    np.savez(A.dokum, f0=f0, f0n=f0n, tpos=tpos, corr=corr, O=O * HOP, shift=np.array(shift), ton=TON, okt=OKT,
             notes=np.array([(m, a, b, li) for m, a, b, li in notes]), keys=np.array([l["key"] for l in Z["satirlar"]]))
grid_before, grid_after = grid_stats(f0), grid_stats(f0n)
if KONUSMA: print(f"konuşma: {konusulan} nota akortsuz bırakıldı")
print(f"akort: {touched} nota düzeltildi, {skipped} nota atlandı" + (f", {gamli} nota gama çekildi" if A.gam_cek else "") + f", {serbest} satır sonu serbest | ızgarada (±15 c): {grid_before:.0f}% -> {grid_after:.0f}%")

# ---------- 5. Şarkı zamanına yerleştir ----------
N = int((Z["sure"] + 6 + A.son_uzat) * FS)
def _sinirlar():
    """21 Aralık: satır bölgelerinin sınırları. Kaymaları aynı komşu satırlarda boşluk ortası (içerik bitişik, ek yok);
    farklıysa yazılı sondan +0,05 ile sonraki başlangıçtan -0,05 arasında, iki kaydırılmış kaydın toplam enerjisinin en az
    olduğu 10 ms (ek sesin üstüne düşmesin)."""
    out, W = [0.0], int(0.01 * FS)
    c2 = np.concatenate([[0.0], np.cumsum(x ** 2)])
    def en(t, d):
        k = np.round((t - O * HOP - d) * FS).astype(int)
        a, b = np.clip(k - W // 2, 0, len(x)), np.clip(k + W // 2, 0, len(x))
        return (c2[b] - c2[a]) / W
    for i in range(len(lines) - 1):
        le, ls2 = lines[i][3], lines[i + 1][2]; orta = (le + ls2) / 2
        a, b = le + 0.05, ls2 - 0.05
        if abs(shift[i] - shift[i + 1]) < 1e-9 or b - a < 0.02: out.append(orta); continue
        t = np.arange(a, b, 0.005)
        out.append(float(t[np.argmin(en(t, shift[i]) + en(t, shift[i + 1]))]))
    return out + [N / FS]
SINIR = _sinirlar() if A.zaman and A.yerlestir == "yeni" else None
def place_eski(sig_u):
    out = np.zeros(N); fade = int(0.015 * FS)
    bounds = [0.0] + [(lines[i][3] + lines[i + 1][2]) / 2 for i in range(len(lines) - 1)] + [N / FS]
    for i in range(len(lines)):
        r0, r1 = bounds[i] - 0.015, bounds[i + 1] + 0.015
        d = shift[i]
        a0, a1 = int(max(r0, 0) * FS), int(min(r1, N / FS) * FS)
        b0 = a0 - int(round((O * HOP + d) * FS))
        seg = np.zeros(a1 - a0)
        lo, hi = max(b0, 0), min(b0 + (a1 - a0), len(sig_u))
        if hi > lo: seg[lo - b0:hi - b0] = sig_u[lo:hi]
        w = np.ones(len(seg)); w[:fade] = np.linspace(0, 1, fade); w[-fade:] = np.linspace(1, 0, fade)
        out[a0:a1] += seg * w
    return out
def place(sig_u):
    """Kayıt zamanı -> şarkı zamanı, satır satır kendi kaymasıyla. 21 Aralık: eski 15 ms'lik doğrusal geçişler birbirini
    tamamlamıyordu (sınırda ağırlık toplamı 2, +6 dB, 30 ms); şimdi kaymaları farklı komşularda sınırda ortalanmış 40 ms
    eş-güç (sin/cos) geçiş (boşluk 0,1 sn'den kısaysa 15 ms), aynı kaymada geçiş yok (içerik zaten bitişik)."""
    out = np.zeros(N)
    if not A.zaman:
        o = int(round(O * HOP * FS))
        s0, u0 = max(o, 0), max(-o, 0); n = min(N - s0, len(sig_u) - u0)
        if n > 0: out[s0:s0 + n] = sig_u[u0:u0 + n]
        return out
    if A.yerlestir == "eski": return place_eski(sig_u)
    def yari(j):                                                             # j. sınırdaki geçişin yarı uzunluğu (sn)
        if j <= 0 or j >= len(lines) or abs(shift[j - 1] - shift[j]) < 1e-9: return 0.0
        return 0.02 if lines[j][2] - lines[j - 1][3] >= 0.1 else 0.0075
    K = [int(round(v * FS)) for v in SINIR]                                  # sınırlar örnek cinsinden (tek örneklik boşluk olmasın)
    for i in range(len(lines)):
        h0, h1 = int(round(yari(i) * FS)), int(round(yari(i + 1) * FS))
        a0, a1 = max(K[i] - h0, 0), min(K[i + 1] + h1, N)
        if a1 <= a0: continue
        b0 = a0 - int(round((O * HOP + shift[i]) * FS))
        seg = np.zeros(a1 - a0)
        lo, hi = max(b0, 0), min(b0 + (a1 - a0), len(sig_u))
        if hi > lo: seg[lo - b0:hi - b0] = sig_u[lo:hi]
        k = np.arange(a0, a1); w = np.ones(a1 - a0)
        if h0 > 0: w *= np.sin(np.pi / 2 * np.clip((k - (K[i] - h0) + 0.5) / (2 * h0), 0, 1))
        if h1 > 0: w *= np.cos(np.pi / 2 * np.clip((k - (K[i + 1] - h1) + 0.5) / (2 * h1), 0, 1))
        out[a0:a1] += seg * w
    return out
lead = place(lead_u).astype(np.float32)
ses_u = np.interp(np.arange(len(x)) / FS, tpos, voiced.astype(float))       # perdeli (sesli) yerler, kayıt zamanında
ses_s = place(ses_u)                                                          # şarkı zamanında
if SADECE is not None:                                                        # yalnız söylenen satırlar; aradaki sesler (konuşma, gürültü) gitsin
    def son(i):                                                              # uzun kuyruk sonraki (bu dosyadan alınmayan) satırın başına girmesin
        b = lines[i][3] + max(0.5, A.kuyruk + 0.15)
        return b if A.kuyruk <= 0.35 or i + 1 >= len(lines) or i + 1 in SADECE else max(min(b, lines[i + 1][2] - 0.1), lines[i][3] + 0.2)
    ms = studyo.pencere([(lines[i][2] - max(0.3, A.nefes + 0.05), son(i)) for i in SADECE], N, FS, 0.05)
    lead = (lead * ms).astype(np.float32); ses_s = ses_s * ms
if A.lead_kaydet:
    sf.write(A.lead_kaydet, np.stack([lead, ses_s]).T.astype(np.float32), FS)
    with open(A.lead_kaydet + ".json", "w", encoding="utf-8") as f_:              # satır kaymaları: --dogal_zaman bunlarla satırı bulur
        json.dump({"kayma": [round(float(v), 4) for v in shift], "zaman": bool(A.zaman), "O": round(float(O * HOP), 4)}, f_)
    if A.yalniz_lead: print("lead:", A.lead_kaydet); raise SystemExit(0)
def renk_esitle(y, ref_sig, y_ar, ref_ar, sinir_db):
    """y'nin y_ar aralıklarındaki ortalama tayfını ref_sig'in ref_ar aralıklarındakine yaklaştırır (EQ Match).
    1/3 oktav yumuşatma, 200 Hz-5 kHz ortalamasına göre (düzey değişmez), fark en çok ±sinir_db; 90 Hz altı ve 12 kHz
    üstüne dokunmaz (gürültü ve uğultu taşımasın)."""
    from scipy.signal import welch, firwin2, fftconvolve
    def ltas(s, ar):
        p = np.concatenate([s[int(a * FS):int(b * FS)] for a, b in ar if b > a])
        f, P = welch(p, FS, nperseg=4096); return f, P + 1e-14
    f, Py = ltas(y, y_ar); _, Pr = ltas(ref_sig, ref_ar)
    d = 10 * np.log10(Pr / Py)
    lf = np.log2(np.maximum(f, 20.0)); sm = np.array([d[np.abs(lf - v) <= 1 / 6].mean() for v in lf])
    orta = (f >= 200) & (f <= 5000); sm = sm - sm[orta].mean()
    sm = np.clip(sm, -sinir_db, sinir_db); sm[(f < 90) | (f > 12000)] = 0.0
    h = firwin2(2049, f / (FS / 2), 10 ** (sm / 20))
    return fftconvolve(y, h, mode="same").astype(np.float32)
def yama_pencere(idx):
    """Yamanın kapladığı aralıklar. --nefes verilmişse satır öncesi nefes de alınır; komşu satır başka kayıttan geliyorsa
    aradaki boşluk paylaşılır (önceki satırın kuyruğu en az 0,2 sn, sonraki satırın nefesi en az 0,15 sn)."""
    if not A.nefes: return [(lines[i][2] - 0.15, lines[i][3] + A.kuyruk) for i in idx]
    pay = lambda bosluk: min(A.nefes, max(bosluk - 0.2, 0.15)); out = []
    for i in idx:
        ls, le = lines[i][2], lines[i][3]
        a = ls - pay(ls - lines[i - 1][3]) if i > 0 else ls - A.nefes
        b = le + A.kuyruk if i + 1 >= len(lines) or i + 1 in idx else min(le + A.kuyruk, lines[i + 1][2] - pay(lines[i + 1][2] - le))
        out.append((a, max(b, le + 0.1)))
    return out
ytum = np.zeros(N)                                                           # yamaların kapladığı yer (--yama_disi_sus)
lead_ana, ses_ana, YAMALAR, YAMA_YOL = lead.copy(), ses_s.copy(), [], []                    # 21 Aralık: --yama_gecis için dosya başına (sinyal, kazanç, satırlar)
for yama in A.yama:                                                          # yeniden kaydedilen satırları ana kayda yerleştir
    yol, _, hangi = yama.partition("=")
    yl, yfs = sf.read(yol, always_2d=True); yl = yl.T
    if yfs != FS: yl = resample_poly(yl, FS, yfs, axis=1)
    yl = np.pad(yl, ((0, 0), (0, max(0, N - yl.shape[1]))))[:, :N]
    idx = secili(hangi)
    my = studyo.pencere(yama_pencere(idx), N, FS, 0.04)
    mt = pyln.Meter(FS); gur = lambda y, i: mt.integrated_loudness(y[int(lines[i][2] * FS):int(lines[i][3] * FS)])
    yen = [v for v in (gur(yl[0], i) for i in idx) if np.isfinite(v)]
    tum = [v for v in (gur(lead, i) for i in range(len(lines))) if np.isfinite(v)]
    alt = np.median(tum) - A.yama_sessiz if tum else -np.inf                   # bunun altı: orada söylenmemiş (fısıltı/boşluk/sızıntı);
    duy = lambda ii: [v for v in (gur(lead, i) for i in ii) if np.isfinite(v) and v >= alt]  # ona eşitlemek yamayı da gömer
    ana = duy(idx)                                                             # önce yerine geçtiği eski satırlar (19 Aralık 5: açılış -18 dB)
    if not ana:                                                                # ana kayıtta söylenmemişse aynı bölümün öbür satırları
        bol = {lines[i][0] for i in idx}
        ana = duy([i for i in range(len(lines)) if lines[i][0] in bol and i not in idx]) or tum
    if A.yama_renk:                                                            # renk eşitleme: başka aygıt/oda/perde
        ref = [i for i in range(len(lines)) if i not in idx and np.isfinite(gur(lead, i)) and gur(lead, i) >= alt]
        if ref and yen:
            yl[0] = renk_esitle(yl[0], lead, [(lines[i][2], lines[i][3]) for i in idx], [(lines[i][2], lines[i][3]) for i in ref], A.yama_renk)
            yen = [v for v in (gur(yl[0], i) for i in idx) if np.isfinite(v)]
    g = 10 ** ((np.median(ana) - np.median(yen)) / 20) if ana and yen else 1.0
    lead = (lead * (1 - my) + yl[0] * g * my).astype(np.float32); ses_s = ses_s * (1 - my) + yl[1] * my
    ytum = np.maximum(ytum, my); YAMALAR.append((yl, g, set(idx))); YAMA_YOL.append(yol)
    print(f"yama: {os.path.basename(yol)} -> {', '.join(lines[i][1][:24] for i in idx)} ({20 * np.log10(g):+.1f} dB)")
if A.dogal_zaman and not A.zaman:                                            # satırlar söylendiği yerde: pencereler oraya taşınır
    kim0 = {i: k for k, (_, _, ii) in enumerate(YAMALAR) for i in ii}
    def _kayma(k):
        if k < 0: return shift
        try:
            j_ = json.load(open(YAMA_YOL[k] + ".json", encoding="utf-8"))
            return None if j_.get("zaman") else j_["kayma"]                  # --zaman ile kurulmuşsa zaten yazılı yerinde
        except (OSError, ValueError, KeyError): return None
    KAY = {k: _kayma(k) for k in set(kim0.values()) | {-1}}
    dz = [-(KAY[kim0.get(i, -1)][i] if KAY[kim0.get(i, -1)] is not None else 0.0) for i in range(len(lines))]
    lines = [(sec, txt, ls + dz[i], le + dz[i]) for i, (sec, txt, ls, le) in enumerate(lines)]
    for i, l_ in enumerate(Z["satirlar"]):                                    # hece zamanları da (atışlar, çift ses aralıkları)
        for sy in l_["syl"]:
            sy["n"] = [[m_, a_ + dz[i], b_ + dz[i]] for m_, a_, b_ in sy["n"]]
    print("doğal zaman: " + " ".join(f"#{i}:{v:+.2f}" for i, v in enumerate(dz) if abs(v) >= 0.005))
TZ = None                                                                    # 21 Aralık: ölçülen satır zamanları (studyo.zaman_bul)
if A.yama and (A.yama_gecis or A.nefes_zarf or A.pencere_olc):
    kim = {i: k for k, (_, _, ii) in enumerate(YAMALAR) for i in ii}           # satır -> yama dosyası (sonraki yama kazanır); yoksa ana kayıt (-1)
    kim = [kim.get(i, -1) for i in range(len(lines))]
    kaynak = lambda k: (lead_ana, ses_ana, 1.0) if k < 0 else (YAMALAR[k][0][0], YAMALAR[k][0][1], YAMALAR[k][1])
    orta = [(lines[i][3] + lines[i + 1][2]) / 2 for i in range(len(lines) - 1)]
    ham, ham_s, f10 = np.zeros(N), np.zeros(N), int(0.01 * FS)                 # pencere izi olmayan bileşim: yalnız zaman ölçüsü için
    for i in range(len(lines)):
        y0, y1, g0 = kaynak(kim[i])
        i0, i1 = max(int((orta[i - 1] if i else 0.0) * FS) - f10, 0), min(int((orta[i] if i + 1 < len(lines) else N / FS) * FS) + f10, N)
        w = np.ones(i1 - i0); w[:f10] = np.linspace(0, 1, f10); w[-f10:] = np.linspace(1, 0, f10)
        ham[i0:i1] += y0[i0:i1] * g0 * w; ham_s[i0:i1] += y1[i0:i1] * w
    TZ = studyo.zaman_bul(ham, ham_s, lines, FS, koru_ses=A.nefes_koru)
    for i_ in range(len(TZ)):                                                # 22 Aralık: --satir '#5:uzat=0.3' ölçülen satır sonunu uzatır
        u_ = float(satir_ayar(i_, "uzat", 0.0))                              # (kısık son ünsüz, "telefonum"un m'si, nefes zarfıyla kısılıyordu)
        if u_:
            sn = TZ[i_ + 1]['bas'] - 0.05 if i_ + 1 < len(TZ) else TZ[i_]['sonum'] + u_
            TZ[i_]['bit'] = float(min(TZ[i_]['bit'] + u_, sn)); TZ[i_]['sonum'] = float(min(max(TZ[i_]['sonum'], TZ[i_]['bit']) + 0.1, sn))
    EZ, PLATO = studyo.nefes_zarfi(TZ, N, FS, A.nefes_zarf or 24.0, A.nefes_zarf_uzun)
    print("satır zamanı: " + " ".join(f"#{i}:{q['on'] - lines[i][2]:+.2f}/{q['bit'] - lines[i][3]:+.2f}" for i, q in enumerate(TZ)))
    if A.dogal_zaman and not A.zaman:                                        # uzatılan satır sonu: pencereler ölçülen sese kadar
        lines = [(sec, txt, ls, max(le, TZ[i]['bit'])) for i, (sec, txt, ls, le) in enumerate(lines)]
    if A.yama_gecis:                                                         # 21 Aralık: tek dosya/satır, eş-güç geçiş boşluk ortasında
        gecer = lambda k, a, b: np.flatnonzero(np.abs(kaynak(k)[0][int(a * FS):int(b * FS)]) > 0)   # dosyanın sesi olan örnekler
        nokta = {}
        for i in range(1, len(lines)):
            if kim[i - 1] == kim[i]: continue
            p_ = PLATO[i]; m = (p_[0] + p_[1]) / 2 if p_ and p_[1] > p_[0] else (TZ[i - 1]['sonum'] + TZ[i]['bas']) / 2
            a, b = lines[i - 1][3] - 0.5, lines[i][2] + 0.5
            gi, go = gecer(kim[i], a, b), gecer(kim[i - 1], a, b)
            lo = a + gi[0] / FS + 0.05 if len(gi) and kim[i] >= 0 else a      # gelen dosyanın --sadece penceresi açıldıktan sonra
            hi = a + go[-1] / FS - 0.05 if len(go) and kim[i - 1] >= 0 else b   # giden dosyanınki kapanmadan önce
            x_ = min(A.yama_gecis, max(hi - lo, 0.02))
            nokta[i] = (float(np.clip(m, lo + x_ / 2, hi - x_ / 2)) if hi - lo > x_ else (lo + hi) / 2, x_)
        Wk = {k: np.zeros(N) for k in set(kim)}; kk = np.arange(N)
        bas_i = 0
        for i in range(1, len(lines) + 1):                                   # aynı dosyadan ardışık satırlar tek parça
            if i < len(lines) and i not in nokta: continue
            k = kim[bas_i]; w = np.ones(N)
            if bas_i in nokta:
                m, x_ = nokta[bas_i]; w *= np.sin(np.pi / 2 * np.clip((kk / FS - (m - x_ / 2)) / x_, 0, 1))
            if i < len(lines):
                m, x_ = nokta[i]; w *= np.cos(np.pi / 2 * np.clip((kk / FS - (m - x_ / 2)) / x_, 0, 1))
            Wk[k] += w; bas_i = i
        lead = sum(kaynak(k)[0] * kaynak(k)[2] * w for k, w in Wk.items()).astype(np.float32)
        ses_s = sum(kaynak(k)[1] * w for k, w in Wk.items())
        print("yama geçişi: " + ", ".join(f"#{i} {m:.2f} sn ({x_ * 1000:.0f} ms)" for i, (m, x_) in nokta.items()))
if A.yama_disi_sus and A.yama and not A.yama_gecis:                          # bütün satırlar yamadan geliyorsa ana kaydın satır araları
    lead = (lead * ytum).astype(np.float32); ses_s = ses_s * ytum             # (sızıntı kalıntısı, oda, nefes) susar
if A.oda_kes:                                                                 # cümle sonu oda kuyruğu (studyo.kuyruk_kes)
    lead = studyo.kuyruk_kes(lead, FS, ses_s, [(ls, le) for _, _, ls, le in lines], A.oda_kes, yumusat=0.09 if A.kenar_yumusak else 0.0)
if A.satir_esitle or A.hece_esitle:                                          # satır ve hece seviyesi (studyo.esitle)
    lead = studyo.esitle(lead, FS, [(ls, le, sec) for sec, _, ls, le in lines], A.satir_esitle, A.hece_esitle, ses=ses_s)
for li in range(len(lines)):                                                 # --satir ... db=
    db = satir_ayar(li, "db", 0.0)
    if db: lead = lead * (1 + (10 ** (db / 20) - 1) * studyo.pencere([(lines[li][2] - 0.1, lines[li][3] + 0.3)], len(lead), FS, 0.05))
lead = studyo.surucu(lead.astype(np.float32), FS, guc=A.surucu, ses=ses_s if A.surucu_perde else None)               # fader'la vokal sürme: satırlar arasında seviye zıplamasın

# Çift ses (±8 cent, 12/20 ms gecikme) yalnızca son nakaratta, kanca satırlarının ("Utanmasam ...") altında değil
# (research_notes/Tek şarkı analizi/tiktok.md §9 madde 4; studyo.cift_araliklari)
chorus_mask = studyo.pencere(studyo.cift_araliklari(Z), N, FS, 0.05)
dl = place(synth(f0n, +8)); dr = place(synth(f0n, -8))
dl = np.roll(dl, int(0.012 * FS)) * chorus_mask; dr = np.roll(dr, int(0.020 * FS)) * chorus_mask

chain = Pedalboard([HighpassFilter(90), Compressor(threshold_db=A.k1_esik, ratio=A.k1_oran, attack_ms=A.k1_atak, release_ms=90),
                    LowShelfFilter(250, -A.soz_db), PeakFilter(250, -2.0, 1.0), PeakFilter(1400, A.soz_db, 0.8),
                    PeakFilter(3200, 3.0 + A.soz_db / 2, 0.9), HighShelfFilter(9000, 2.5),
                    Compressor(threshold_db=-12, ratio=2, attack_ms=2, release_ms=60)])
lead = studyo.doygunluk(chain(lead.astype(np.float32), FS), FS)   # paralel doygunluk: gövdeli ve önde
dl = chain(dl.astype(np.float32), FS); dr = chain(dr.astype(np.float32), FS)
# "Adın ekranda": telefon hattından (rehberdeki gibi, %80 ıslak); --sesli_not satırları: telefonla alınmış sesli not, yankısız
def satir_maske(idx, once=0.05, sonra=0.25):
    return studyo.pencere([(lines[i][2] - once, lines[i][3] + sonra) for i in idx], len(lead), FS, 0.03)
if A.telefon:
    u = resample_poly(lead.astype(np.float64), 4, 1).astype(np.float32)        # 20 Aralık: 4 kat örneklemede (katlanma "cızırtı" yapıyordu)
    u = Pedalboard([HighpassFilter(500), LowpassFilter(3200), Distortion(10), PeakFilter(1500, 4.0, 1.0), LowpassFilter(6000)])(u[None, :], 4 * FS)[0]
    tel = resample_poly(u.astype(np.float64), 1, 4)[:len(lead)].astype(np.float32)
    mt = satir_maske(secili(A.telefon))
    lt, lv0 = pyln.Meter(FS).integrated_loudness(tel[mt > 0.5]), pyln.Meter(FS).integrated_loudness(lead[mt > 0.5])
    if np.any(mt > 0.5) and np.isfinite(lt) and np.isfinite(lv0): tel = tel * 10 ** ((lv0 - lt) / 20)
    lead = (lead * (1 - 0.8 * mt) + tel * 0.8 * mt).astype(np.float32)
mn = np.zeros(len(lead))
if A.sesli_not:
    ns = secili(A.sesli_not)
    mn = satir_maske(ns, once=0.35, sonra=0.35)                              # sesli not baştan sona sürer (hışırtı nota aralarında da)
    lead = (lead * (1 - mn) + studyo.sesli_not(lead, FS) * mn).astype(np.float32)
    dl = dl * (1 - mn); dr = dr * (1 - mn)
if A.kita_alt:                                                               # kıtalar alçaktan söyleniyor: alt bölge birikiyor (sıkıştırmadan önce: sonra kısınca kıtada tepe/ortalama büyüyordu)
    mk = studyo.pencere([(ls - 0.1, le + 0.2) for sec, _, ls, le in lines if sec.startswith("Kıta")], len(lead), FS, 0.08)
    lead = (lead * (1 - mk) + Pedalboard([LowShelfFilter(240, -A.kita_alt)])(lead[None, :].astype(np.float32), FS)[0] * mk).astype(np.float32)
if A.hava: lead = Pedalboard([HighShelfFilter(6500, A.hava)])(lead[None, :].astype(np.float32), FS)[0]
if A.eq:                                                                     # kayıt cihazına ve perdeye göre ton (--eq)
    lead = Pedalboard([PeakFilter(float(f), float(g), float(q)) for f, g, q in (t.split(":") for t in A.eq.split(";") if t.strip())])(lead[None, :].astype(np.float32), FS)[0]
if A.sik: lead = studyo.sikistir(lead, FS, A.sik, A.sik_esik, A.sik_oran, A.sik_atak, A.sik_birak)                           # seviye oynaklığı ve tepe/ortalama hit bandına
if A.islik: lead = studyo.sibilant(lead, FS, A.islik)                       # ıslık kesici: "ş/ç/s" (EQ ve doygunluktan sonra)
if A.kapi: lead = studyo.genislet(lead, FS, A.kapi)                          # duraklarda sıkıştırmanın kaldırdığı oda gürültüsü
if A.nefes_kis: lead = studyo.nefes_kis(lead, FS, ses_s, A.nefes_kis, koru_ses=A.nefes_koru, **(dict(rampa=0.06, kosinus=True) if A.kenar_yumusak else {}))   # satır aralarındaki nefesler geri (studyo.nefes_kis)
if A.nefes_zarf and TZ is not None:                                          # 21 Aralık: ölçülen zamanlarla nefes zarfı (zincirden sonra)
    lead = (lead * studyo.nefes_zarfi(TZ, len(lead), FS, A.nefes_zarf, A.nefes_zarf_uzun)[0]).astype(np.float32)
if A.nefes_arasi:                                                            # satır araları ve satır başının önü: daha gevşek tanıyıcı, daha derin
    ara = [(-1.0, lines[0][2] - 0.04)] + [(lines[i][3] + 0.05, lines[i + 1][2] - 0.04) for i in range(len(lines) - 1)] + [(lines[-1][3] + 0.05, N / FS)]
    lead = studyo.nefes_kis(lead, FS, ses_s, A.nefes_arasi, araliklar=[(a, b) for a, b in ara if b > a],
                            harm=0.55, c_ust=4800.0, en_kisa=0.12)
SUS = None
if A.sus:                                                                    # 21 Aralık (4): elle işaretlenen aralıklar (studyo.sus_kazanc)
    def _sus(t_):
        ab, *r_ = t_.strip().split(":"); a_, b_ = map(float, ab.split("-"))
        return (a_, b_, float(r_[0]) if r_ else 0.03, float(r_[1]) if len(r_) > 1 else 30.0)
    SUS = studyo.sus_kazanc(len(lead), FS, [_sus(t_) for t_ in A.sus.split(";") if t_.strip()])
    lead = (lead * SUS).astype(np.float32)
if A.hava_son: lead = Pedalboard([HighShelfFilter(10000, A.hava_son)])(lead[None, :].astype(np.float32), FS)[0]   # hava: nefes kısıcılardan sonra
for li in range(len(lines)):                                                 # --satir ... govde=, tiz=, son_db= (zincirden sonra:
    gv, tz, sd = satir_ayar(li, "govde", 0.0), satir_ayar(li, "tiz", 0.0), satir_ayar(li, "son_db", 0.0)   # sürücü ve sıkıştırma geri almasın)
    if not (gv or tz or sd): continue
    w = studyo.pencere([(lines[li][2] - 0.25, lines[li][3] + 0.6)], len(lead), FS, 0.08)
    y = Pedalboard([PeakFilter(200, gv, 0.8), HighShelfFilter(4500, tz)])(lead[None, :].astype(np.float32), FS)[0] * 10 ** (sd / 20)
    lead = (lead * (1 - w) + y * w).astype(np.float32)
if A.cift_nakarat is not None:                                               # çift ses bitmiş sesten (yamalar ve eşitleme dahil), iki yana
    PO = A.pencere_olc and TZ is not None                                    # 21 Aralık: pencere ölçülen ses sonunda kapanır (en çok +1 sn)
    son_ = lambda i: min(max(lines[i][3] + 0.15, TZ[i]['sonum']), lines[i][3] + 1.0, (lines[i + 1][2] - 0.1) if i + 1 < len(lines) else 1e9) if PO else lines[i][3] + 0.15
    rp_ = 0.12 if PO else 0.05
    gn = studyo.pencere([(ls - 0.05, son_(i)) for i, (sec, _, ls, le) in enumerate(lines) if sec in ("Nakarat", "Son nakarat", "Nakarat sonrası")], len(lead), FS, rp_)
    gk = studyo.pencere([(ls - 0.05, son_(i)) for i, (sec, _, ls, le) in enumerate(lines) if sec not in ("Nakarat", "Son nakarat", "Nakarat sonrası", "Açılış", "Kapanış")], len(lead), FS, rp_)
    D = studyo.cift(lead, FS, [(0.0, len(lead) / FS)]) * ((A.cift_nakarat * gn + A.cift_kita * gk) * (1 - mn))[None, :]
    if A.cift_gercek:                                                        # başka tekrarların kaydı, iki yana
        yan, mt = [], pyln.Meter(FS)
        for yol in A.cift_gercek.split(","):
            y2, yfs = sf.read(yol.strip(), always_2d=True); y = y2.T[0]
            if yfs != FS: y = resample_poly(y, FS, yfs)
            y = np.pad(y, (0, max(0, len(lead) - len(y))))[:len(lead)]
            if A.nefes_zarf and y2.shape[1] > 1 and yfs == FS:              # 21 Aralık: çift sesin kendi nefesleri, kendi zamanlarıyla
                ym = np.pad(y2.T[1], (0, max(0, len(lead) - len(y2))))[:len(lead)]
                y = y * studyo.nefes_zarfi(studyo.zaman_bul(y, ym, lines, FS, koru_ses=A.nefes_koru), len(y), FS, A.nefes_zarf, A.nefes_zarf_uzun)[0]
            if A.cift_hizala:                                                # başka tekrar ana sesten kayık söylenmiş: zamanlamayı ana sese çek
                y = studyo.hizala(lead, y, FS, [(ls - 0.05, son_(i)) for i, (sec, _, ls, le) in enumerate(lines)
                                               if sec in ("Nakarat", "Son nakarat", "Nakarat sonrası")], pay=A.cift_hizala)
            y = chain(y.astype(np.float32), FS)
            yan.append(studyo.sibilant(Pedalboard([HighpassFilter(A.cift_hpf), LowShelfFilter(300, -3)])(y[None, :], FS)[0], FS, A.islik or 7.0))
        gur = lambda y, a, b: mt.integrated_loudness(y[int(a * FS):int(b * FS)]) if b - a > 0.5 else -np.inf
        var, gc, kaz = [], np.zeros(len(lead)), [[] for _ in yan]
        for i, (sec, _, ls, le) in enumerate(lines):
            if sec not in ("Nakarat", "Son nakarat", "Nakarat sonrası"): continue
            la, ly = gur(lead, ls, le), [gur(y, ls, le) for y in yan]
            if not np.isfinite(la) or any(not np.isfinite(v) or v < la - 20 for v in ly): continue
            var.append((ls - 0.05, son_(i)))
            for k, y in enumerate(yan):                                      # her tekrar o satırda ana sesin gürlüğüne
                if PO: kaz[k].append((ls - 0.05, son_(i), (la - ly[k])))
                else: y[int((ls - 0.05) * FS):int((le + 0.15) * FS)] *= 10 ** ((la - ly[k]) / 20)
        if PO:                                                               # 21 Aralık: satır kazancı basamak değil, 0,1 sn kosinüsle
            for k, y in enumerate(yan):
                if not kaz[k]: continue
                tg = np.arange(0, len(y) / FS, 0.01)                         # 10 ms ızgara: en yakın satırın kazancı, 0,1 sn Hann
                kenar = [(kaz[k][j_][1] + kaz[k][j_ + 1][0]) / 2 for j_ in range(len(kaz[k]) - 1)]
                gdb = np.array([v for _, _, v in kaz[k]])[np.searchsorted(kenar, tg)]
                hw = np.hanning(13)[1:-1]; gdb = np.convolve(np.pad(gdb, 5, mode="edge"), hw / hw.sum(), "valid")
                yan[k] = (y * 10 ** (np.interp(np.arange(len(y)) / FS, tg, gdb) / 20)).astype(np.float32)
        gc = studyo.pencere(var, len(lead), FS, rp_) if var else gc
        if SUS is not None: yan = [(y * SUS[:len(y)]).astype(np.float32) for y in yan]
        G = studyo.pan2(yan[0], -0.75) + studyo.pan2(yan[-1] if len(yan) > 1 else np.roll(yan[0], int(0.021 * FS)), 0.75)
        ly_s, lg_s = (mt.integrated_loudness((d * gc[None, :]).T) for d in (D, G))
        if var and np.isfinite(ly_s) and np.isfinite(lg_s):                  # yapay çift sesle aynı gürlükte, onun yerine
            D = D * (1 - gc)[None, :] + G * 10 ** ((ly_s - lg_s + A.cift_gercek_db) / 20) * (gc * (1 - mn))[None, :]
        print(f"gerçek çift ses: {len(var)} satır")
    dry = np.stack([lead, lead]) + D
else:
    dry = np.stack([lead + 0.3 * dl, lead + 0.3 * dr])
vst = np.stack([lead * (1 - mn), lead * (1 - mn)])
# Yankı: kısa plaka, kuru sesin --yanki_lu altında. Eski Freeverb 8 LU altındaydı; telefon kaydının odası da eklenince
# cümle sonu kuyruğu hitlerinkinin çok üstündeydi (BLOK3/Çakal/Poizi ortancası -18,7): kullanıcı "reverb çok fazla" dedi (studyo.yanki)
IR_PL = oda.ir_uret(os.path.join(A.tmp, "ir_plaka_kisa.wav"), rt60=1.4, on_gecikme_ms=28, parlaklik=0.85, erken=False)
YK = studyo.yanki(vst, FS, BEAT, IR_PL, A.yanki_lu, A.gecikme_lu); vox = dry + YK
SH = studyo.son_heceler(Z)
if A.pencere_olc and TZ is not None:                                         # 21 Aralık: atış penceresi ses bitmeden kapanmasın (en çok +0,6 sn)
    SH = [(a, min(max(b, TZ[i]['bit'] + 0.05), b + 0.6)) for i, (a, b) in enumerate(SH)]
SH = [ab for i, ab in enumerate(SH) if satir_ayar(i, "atis", 1.0) > 0]       # --satir '#N:atis=0': o satırda atış yok (uzatılmış alçak
                                                                             # ünlünün yankısı arada kalın bir uğultu bırakıyordu)
AT = studyo.wet_at(studyo.atislar(vst, FS, BEAT, SH, rampa=0.06 if A.pencere_olc else 0.02), np.stack([lead, lead]), A.atis_lu, FS)   # satır sonu yankı atışları
vox = vox + AT
if os.environ.get("KATMAN"):                                                  # tanı: katmanlar ayrı (vox ile aynı ölçek için _katman_olcek.txt)
    for ad_, k_ in (("kuru", np.stack([lead, lead])), ("cift", dry - np.stack([lead, lead])), ("yanki", YK), ("atis", AT)):
        sf.write(os.path.join(A.tmp, f"{A.ad}_k_{ad_}.wav"), np.asarray(k_, dtype=np.float32).T, FS)

if A.on_ek > 0:                                                                # 21 Aralık (7): uzun giriş
    D_ = int(round(A.on_ek * FS)); vox = np.pad(vox, ((0, 0), (D_, 0))); lead = np.pad(lead, (D_, 0)); N += D_
# ---------- 6. Altyapı: uretim.py'nin gerçek enstrümanlı altyapısı, senin tonunda ----------
bw = A.altyapi or os.path.join(A.tmp, "orijinal_altyapi.wav" if TON == 0 else f"altyapi_ton{TON:+d}.wav")
if not os.path.exists(bw):
    env = dict(os.environ); tj = os.path.join(A.sarki, "tanim.json")
    if os.path.exists(tj): env["SARKI"] = tj
    subprocess.run(["python3", os.path.join(HERE, "uretim.py"), A.sarki, A.tmp, A.ornekler, str(TON)], check=True, env=env)
back, bfs = sf.read(bw, always_2d=True); back = back.T
if bfs != FS: back = resample_poly(back, FS, bfs, axis=1)
back = np.pad(back, ((0, 0), (0, max(0, N - back.shape[1]))))[:, :N]
back = studyo.oyuk(back, lead, FS, A.oyuk)   # ses varken altyapının ortasında 1-4 kHz iner: söz bandı sana kalır

meter = pyln.Meter(FS)
lb = meter.integrated_loudness(back.T); lv = meter.integrated_loudness(vox.T)
vox = vox * 10 ** ((lb + 2.5 + A.vokal_db - lv) / 20)   # +2,5 LU: uretim.py'deki rehber vokal dengesiyle aynı (VOKAL_DB)
if os.environ.get("KATMAN"): open(os.path.join(A.tmp, f"{A.ad}_katman_olcek.txt"), "w").write(f"{(lb + 2.5 + A.vokal_db - lv):.3f}\n")
mix = back + vox
lm = meter.integrated_loudness(mix.T)
mix = (mix * 10 ** ((-14 - lm) / 20)).astype(np.float32)                       # önce -14 LUFS, limitleyici yalnız -1 dBFS üstünü tutar
mix = (studyo.sinirla(mix * 10 ** (A.master_db / 20), FS, -1.0) if A.sinirlayici else studyo.kirp(mix * 10 ** (A.master_db / 20), -1.0))                                # 18 Aralık (4): sınırlayıcı yerine yumuşak kırpma, -12,5 LUFS'ta (hit önizlemeleri -12,5; -13,4 … -10,2)
#     eski: Limiter(threshold_db=-1.0, release_ms=80); 18 Aralık (2): -12'de -3 eşik
                                                                               # tepe/ortalamayı hit bandının (11,1-13,5) altına itiyordu
l2 = meter.integrated_loudness(mix.T)                                          # ilk kademesi sesi 1-4 dB yükseltebiliyor
if l2 > -12: mix = mix * 10 ** ((-12 - l2) / 20)
end = int(min(N, (Z["sure"] + 4 + A.on_ek + A.son_uzat) * FS)); mix = mix[:, :end]
if A.klip:                                                                     # yalnız söylenen bölge
    act = np.where(np.abs(lead) > 10 ** (-45 / 20))[0]
    if len(act):
        k0 = max(0, int(act[0] - 2 * 4 * BEAT * FS)); k1 = min(mix.shape[1], int(act[-1] + 4 * BEAT * FS))
        mix = mix[:, k0:k1].copy(); f = int(0.3 * FS)
        mix[:, :f] *= np.linspace(0, 1, f); mix[:, -f:] *= np.linspace(1, 0, f)
        print(f"klip: şarkının {k0 / FS:.1f}–{k1 / FS:.1f} saniyeleri")
outdir = A.cikti or A.tmp; os.makedirs(outdir, exist_ok=True)
wav = os.path.join(A.tmp, A.ad + ".wav"); sf.write(wav, mix.T, FS)
mp3 = os.path.join(outdir, A.ad + ".mp3")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-b:a", "192k", mp3], check=True)
sf.write(os.path.join(A.tmp, A.ad + "_vokal.wav"), vox.T, FS)
sf.write(os.path.join(A.tmp, A.ad + "_altyapi.wav"), back.T.astype(np.float32), FS)   # ölçüm için (vokal ile aynı ölçekte)

# ---------- 7. Rapor ----------
R = [f"# Kayıt raporu: {os.path.basename(A.kayit)}", "",
     f"- **Hizalama:** kayıt şarkıya göre {O * HOP:+.2f} sn kaydırıldı.",
     f"- **Ton:** {'şarkının tonunda söylemişsin' if TON == 0 else f'{TON:+d} yarım ses farklı söylemişsin; altyapıyı senin tonuna kaydırdım'}.",
     f"- **Oktav:** " + ("yazılan melodinin oktavında." if OKT == 0 else f"yazılan melodinin {abs(OKT)} oktav {'altında' if OKT < 0 else 'üstünde'}."),
     f"- **Akort:** {'autotune efekti, sertlik ' + str(A.sertlik) if A.sertlik else f'doğal; yalnızca {A.esik:.0f} centten fazla kayan notalar düzeltildi'} ({touched} nota). Satır zamanlaması {'düzeltildi' if A.zaman else 'olduğu gibi bırakıldı'}.",
     f"- **Izgarada kalan ses (±15 cent):** akorttan önce %{grid_before:.0f}, sonra %{grid_after:.0f}. Hit aralığı %45-65 (medyan %51); %70 üstü robotik duyulur."
     + (" Fazla düz: `--kalan 15` ya da `--esik 35` ile yeniden çalıştır." if grid_after > 65 else
        " Az: detone duyulan satır varsa `--esik 15` ile yeniden çalıştır." if grid_after < 45 else " Aralıkta."), "",
     "| Satır | Bölüm | Zamanlama | Notalar ±50 cent içinde (akorttan önce) | En kötü nota |", "|---|---|---|---|---|"]
tot_ok = tot = 0
for i, (sec, txt, ls, le) in enumerate(lines):
    vals = [v for li, v in acc_before if li == i and v is not None]
    if not vals: R.append(f"| {txt} | {sec} | — | söylenmemiş | — |"); continue
    okn = sum(abs(v) <= 50 for v in vals); tot_ok += okn; tot += len(vals)
    d = -shift[i] * 1000
    tm = "tam" if abs(d) < 60 else (f"{d:.0f} ms geç" if d > 0 else f"{-d:.0f} ms erken")
    worst = max(vals, key=abs)
    R.append(f"| {txt} | {sec} | {tm} | {okn}/{len(vals)} | {worst:+.0f} cent |")
R += ["", f"**Toplam:** {tot_ok}/{tot} nota akorttan önce ±50 cent içindeydi." if tot else "**Hiç nota eşleşmedi.**"]
open(os.path.join(outdir, A.ad + "_rapor.md"), "w", encoding="utf-8").write("\n".join(R) + "\n")
print("\n".join(R[-1:])); print("çıktı:", mp3)
