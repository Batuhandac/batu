# Kullanılan sesler ve lisansları

Altyapıdaki her ses ya tarafımızdan sentezlendi ya da ticari şarkıda kullanılmasına izin veren bir kayıttan geliyor (çoğu CC0, kamu malı). Başka bir şarkıdan sample, hazır beat ya da lisansı belirsiz loop yok.

| Ses | Kaynak | Lisans |
|---|---|---|
| Çelik telli akustik gitar (tarama, parmakla çalma) | FreePats "FSS Steel-String Acoustic Guitar", Gary Campion / FlameStudios örnekleri ([sayfa](https://freepats.zenvoid.org/Guitar/steel-acoustic-guitar.html)) | GPL 3 + FreePats istisnası: bu seslerle yapılan şarkı GPL'e tabi olmaz, şarkıda kullanım serbest |
| Bas gitar (akustik sürüm) | FreePats "Finger Bass YR", Andrea Biasior ([sayfa](https://freepats.zenvoid.org/ElectricGuitar/clean-electric-bass.html)) | CC0 1.0 |
| Klarnet | FreePats "Clarinet" ([sayfa](https://freepats.zenvoid.org/Reed/clarinet.html)) | CC0 1.0 |
| Gitar "chuck" vuruşu (susturulmuş tok vuruş) | `araclar/gitar.py` içinde sentezlendi | bizim |
| El çırpma | FreePats "World Percussion" ([sayfa](https://freepats.zenvoid.org/Percussion/world-and-rare-percussion.html)) | CC0 1.0 |
| Yaylılar | FluidR3 GM SoundFont (Debian `fluid-soundfont-gm` paketi) | MIT |
| 808 bas, kick, trampet, hi-hat, riser, darbe | `araclar/uretim.py` içinde sıfırdan sentezlendi | bizim |
| **Hype düzeni (`araclar/hype.py`):** naylon gitar | FreePats "Spanish Classical Guitar" ([dosya](https://freepats.zenvoid.org/Guitar/SpanishClassicalGuitar/SpanishClassicalGuitar-SF2-20190618.7z)) | CC0 1.0 |
| Hype: piyano (köprü) | FreePats "Upright Piano KW" ([dosya](https://freepats.zenvoid.org/Piano/UprightPianoKW/UprightPianoKW-SF2-20220221.7z)) | CC0 1.0 |
| Hype: pizzicato, yaylı, koro | FluidR3 GM SoundFont (program 45, 48, 52) | MIT |
| Hype: gerçek el çırpması katmanı (trampetin üstünde, iki yanda; 18 Aralık) | FreePats "World Percussion" (yukarıdaki "El çırpma" satırıyla aynı dosya, nota 59) | CC0 1.0 |
| Hype: kick, trampet, el çırpma, hi-hat ve rulolar, kaymalı 808, pad (supersaw) (19 Aralık'tan beri yukarıdaki örnekler verilmezse), saz/kanun benzeri telli (riff'in ikinci katmanı dahil), zil, riser, downlifter, darbe, ters zil, teyp durması | `araclar/sesler.py` içinde sıfırdan sentezlendi | bizim |
| **Hype, 19 Aralık (`DAVUL_ORNEK`):** kick, trampet (iki katman), el çırpma, kapalı ve açık hi-hat, rimshot | MusicRadar SampleRadar "300 free trap samples", yalnız `Drum_Hits` tek vuruşları ([sayfa](https://www.musicradar.com/news/tech/sampleradar-300-free-trap-samples-627140)). Paketteki hazır beat ve döngüler (`Beats`, `Loops`) kullanılmadı; kalıplar bizim | Telifsiz: "you're welcome to use the samples in your music in any way you like", tek şart "don't re-distribute them". Örnekler depoya konmaz, `ornekleri_indir.sh` indirir |
| Hype, 19 Aralık (`ORNEK_808`): 808'in tınısı | MusicRadar SampleRadar "808 Weight" paketinden tek bir vuruşun bir devri (dalga tablosu; perde, kayma ve zarf bizim notalarımızdan) ([dosya](https://cdn.mos.musicradar.com/audio/samples/musicradar-808-weight-samples.zip)) | Aynı SampleRadar şartları: telifsiz, yeniden dağıtılamaz |
| Hype, 22 Aralık (`DAVUL_CANLI`, `araclar/canli_davul.py`): kick, trampet, hi-hat | MuldjordKit, Lars Muldjord; FreePats sürümü ([sayfa](https://freepats.zenvoid.org/Percussion/acoustic-drum-kit.html), [dosya](https://github.com/freepats/muldjordkit/releases/download/2020-10-18/MuldjordKit-SFZ+FLAC-20201018.7z)) | CC BY 4.0: yayında künyeye **"Davul örnekleri: MuldjordKit, Lars Muldjord (CC BY 4.0)"** yazılmalı. Örnekler depoya konmaz |
| Hype, 22 Aralık (`GIRIS_ELEKTRO`, `ELEKTRO_SF2`): girişte elektro gitar | FreePats "FSBS Electric Guitar Clean #1", Fender kaydı ([sayfa](https://freepats.zenvoid.org/ElectricGuitar/clean-electric-guitar.html), [dosya](https://github.com/freepats/electric-guitar-FSBS-clean/releases/download/2026-08-07/EGuitarFSBS-clean-SF2-20260807.7z)) | CC0 1.0 |
| Hype, 19 Aralık (`PAD_SF2`): pad | FreePats "Synth Pad Bowed" ([dosya](https://github.com/freepats/synth-pad-bowed/releases/download/2019-07-19/SynthPadBowed-SF2-20190719.7z)) | CC0 1.0 |
| Hype, 19 Aralık (`RHODES`): elektro piyano (açılış, kıtalar, köprü) | Jeff Learman "jRhodes3d" ([depo](https://github.com/sfzinstruments/jlearman.jRhodes3d)); `hype.py` içindeki küçük örnekleyiciyle çalınır | Müzikte kullanım CC0 (lisans dosyası: "License for musicians using this to make music: CC0"); örneklerin kendisini dağıtmak CC BY 4.0. Örnekler depoya konmaz |
| **Hype, 21 Aralık (`IMZA=1`, `araclar/imza.py`):** imza ezgisinin gitarı | FreePats "FSS Steel-String Acoustic Guitar" (tablonun ilk satırıyla aynı dosya); ezgi bizim | GPL 3 + FreePats istisnası: şarkıda kullanım serbest |
| Hype, 21 Aralık (`IMZA=1`, `VSCO`): solo keman, keman / viyola / çello grupları, arp, glockenspiel | Versilian Studios "VSCO-2" Community Edition ([sayfa](https://versilian-studios.com/vsco-community/), [XRNI dosyası](https://s3.amazonaws.com/VersilianStudios/VSCO-2.1-XRNI-20170216.zip)); `imza.py` içindeki küçük örnekleyiciyle çalınır | CC0 1.0. Örnekler depoya konmaz, `ornekleri_indir.sh` indirir |
| Hype, 21 Aralık (`IMZA=1`): plak cızırtısı (giriş ve kapanış dokusu) | `araclar/imza.py` içinde gürültüden sentezlendi | bizim |
| Hype, 21 Aralık (6) (`IMZA=1`): kontrbas, ve girişteki çello çizgisi | Versilian Studios "VSCO-2" Community Edition (yukarıdaki dosya: `ContrabassSusVB`, `CelloEnsSusVib`); çizgiler bizim | CC0 1.0 |
| Hype, 21 Aralık (6) (`IMZA=1`): gerçek ziller (vuruş ve kabaran asma zil; eski sentez crash/riser/ters crash yerine) | Versilian Studios "VSCO-2" CE, `GM-StylePerc` içindeki `cymbal-crash1` ve `suscymb1` örnekleri | CC0 1.0 |
| Hype, 21 Aralık (7) (`KANCA`, `KANCA_STIL=flut`): giriş kancası flüt (titreşimli ve düz iki flüt) | Versilian Studios "VSCO-2" CE (`FluteSusVib`, `FluteSusNV`) | CC0 1.0 |
| Hype, 21 Aralık (7): giriş kancası ezgileri (A: yeni Hicaz renkli ezgi; B: nakarat ezgisinden) ve denenen ama bırakılan pop gitar riffi | `imza.py` içindeki `KANCA` tabloları; bizim yazdığımız. Gitar riffi naylon gitar satırındaki FreePats örnekleriyle çalınır | bizim |
| Hype, 21 Aralık (6) (`IMZA=1`): shaker ve tef (son nakaratlar) | FreePats "World Percussion" (el çırpma satırıyla aynı dosya, nota 55–57) | CC0 1.0 |
| Hype, 21 Aralık (6) (`IMZA=1`): davulun insanlaşması (zaman ve vuruş sapması, hafif swing, trampet sırası, hayalet vuruşlar) | Mevcut Drum_Hits örnekleri, yeni örnek yok; desen bizim | Davul satırıyla aynı |
| Hype, 22 Aralık (`IOWA`, `araclar/keman.py`): kancayı çalan keman grubu (tek kemancının dört üst üste çalışı), nakaratlardaki karşı ezgi ve köprüdeki keman, sondaki "çalar ton" | University of Iowa Electronic Music Studios "Musical Instrument Samples" (MIS), keman arco pp ve mf, 2012 kayıtları ([sayfa](https://theremin.music.uiowa.edu/MISviolin2012.html)); `araclar/iowa_bol.py` notalara böler. Vibrato, bağlı geçiş, yay değiştirme, tel seçimi ve çalışlar bizim (`keman.py`) | Hazırlayan L. Fritts: 1997'den beri "kullanımına hiçbir kısıt olmadan" serbest ([duyuru](https://auditory.org/postings/2012/569.html)). Örnekler depoya konmaz |
| Ölçü kaynağı (şarkıda ses yok): gerçek kemancının vibrato hızı ve derinliği | Philharmonia Orchestra "Sound samples", keman ([sayfa](https://philharmonia.co.uk/audio-sound-samples/)) | Ticari eserde kullanım serbest, örnekler olduğu gibi satılamaz/dağıtılamaz. Biz yalnız ölçtük; depoda yok |
| Hype, 22 Aralık: kanca denemeleri (bırakıldı): vokal "chop", pluck, lo-fi piyano (`araclar/kanca_tini.py`) | Vokal chop: kullanıcının kendi "Ah"ı; pluck sentezi bizim; piyano FreePats "Upright Piano KW" (yukarıdaki satır) | bizim / CC0 1.0 |
| Hype: telefon sesleri (titreşim, ekrana dokunma, klavye, çalma sesi) | `araclar/sesler.py` içinde sinüs ve gürültüden sentezlendi; hiçbir uygulamanın ya da telefon markasının sesi kopyalanmadı. Çalma sesi telekom standardı tonu (425 Hz, 1 sn açık / 4 sn kapalı) | bizim |
| Yankı (oda ve plaka) | `araclar/oda.py` içinde üretilen dürtü tepkisi | bizim |
| Rehber vokal (eski) | MBROLA tr1 sesiyle sentez (sadece prova için, yayında kullanılmayacak) | MBROLA veritabanı lisansı: ticari olmayan kullanım |
| Rehber vokal (yeni, `araclar/sarkici.py`) | Piper Türkçe erkek sesi `tr_TR-dfki-medium` ([rhasspy/piper-voices](https://huggingface.co/rhasspy/piper-voices)), WORLD vokoderiyle melodiye oturtuldu (sadece prova için) | Ses modeli CC BY-NC-SA 4.0: ticari olmayan kullanım. Model depoya konmuyor (`muzik/.sesler/`) |

**Notlar:**
- **v3'te kullanılıp v4'te çıkanlar:** FreePats "Upright Piano KW" piyano ve "Spanish Classical Guitar" naylon gitar (ikisi de CC0 1.0). 18 Aralık'ta hype düzeninde geri döndüler.
- **CC0 ne demek:** Ses kamu malı. Ticari şarkıda kullanılabilir, isim vermek bile gerekmez. Örnekleri `araclar/ornekleri_indir.sh` indirir; depoya konmuyor (yaklaşık 110 MB).
- **Rehber vokal yayına girmez.** Yayındaki vokal senin sesin olacak. MBROLA'nın ve Piper dfki sesinin lisansı ticari kullanıma izin vermiyor; iki rehber vokal de sadece prova için.
- **Araç olarak kullanılan modeller:** kaydı hoparlör sızıntısından temizlerken Demucs (htdemucs, Meta, MIT lisansı) kullanılıyor. Şarkıya ondan ses girmiyor; yalnız senin kaydını ayırıyor. Model depoya konmuyor. Yankı azaltma için denenen `nara_wpe` (MIT) kullanılmadı.
- **Gerçek prodüksiyonda** (FL Studio, elektrocu arkadaş) eklenecek her sample'ın lisansı bu tabloya yazılsın.
