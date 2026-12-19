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
| Hype: kick, trampet, el çırpma, hi-hat ve rulolar, kaymalı 808, saz/kanun benzeri telli (riff'in ikinci katmanı dahil), pad (supersaw), zil, riser, downlifter, darbe, ters zil, teyp durması | `araclar/sesler.py` içinde sıfırdan sentezlendi | bizim |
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
