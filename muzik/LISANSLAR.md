# Kullanılan sesler ve lisansları

Altyapıdaki her ses ya tarafımızdan sentezlendi ya da ticari şarkıda kullanılmasına izin veren bir kayıttan geliyor (çoğu CC0, kamu malı). Başka bir şarkıdan sample, hazır beat ya da lisansı belirsiz loop yok.

| Ses | Kaynak | Lisans |
|---|---|---|
| Piyano | FreePats "Upright Piano KW" ([sayfa](https://freepats.zenvoid.org/Piano/acoustic-grand-piano.html)) | CC0 1.0 (kamu malı) |
| Naylon telli klasik gitar (Hicaz riff'i) | FreePats "Spanish Classical Guitar" ([sayfa](https://freepats.zenvoid.org/Guitar/acoustic-guitar.html)) | CC0 1.0 |
| Çelik telli akustik gitar (tarama, parmakla çalma) | FreePats "FSS Steel-String Acoustic Guitar", Gary Campion / FlameStudios örnekleri ([sayfa](https://freepats.zenvoid.org/Guitar/steel-acoustic-guitar.html)) | GPL 3 + FreePats istisnası: bu seslerle yapılan şarkı GPL'e tabi olmaz, şarkıda kullanım serbest |
| Klarnet | FreePats "Clarinet" ([sayfa](https://freepats.zenvoid.org/Reed/clarinet.html)) | CC0 1.0 |
| Gitar "chuck" vuruşu (susturulmuş tok vuruş) | `araclar/gitar.py` içinde sentezlendi | bizim |
| Darbuka, el çırpma, shaker | FreePats "World Percussion" ([sayfa](https://freepats.zenvoid.org/Percussion/world-and-rare-percussion.html)) | CC0 1.0 |
| Yaylılar | FluidR3 GM SoundFont (Debian `fluid-soundfont-gm` paketi) | MIT |
| 808 bas, kick, trampet, hi-hat, riser, darbe, plak cızırtısı | `araclar/uretim.py` içinde sıfırdan sentezlendi | bizim |
| Rehber vokal | MBROLA tr1 sesiyle sentez (sadece prova için, yayında kullanılmayacak) | MBROLA veritabanı lisansı: ticari olmayan kullanım |

**Notlar:**
- **CC0 ne demek:** Ses kamu malı. Ticari şarkıda kullanılabilir, isim vermek bile gerekmez. Örnekleri `araclar/ornekleri_indir.sh` indirir; depoya konmuyor (yaklaşık 110 MB).
- **Rehber vokal yayına girmez.** Yayındaki vokal senin sesin olacak. MBROLA seslerinin lisansı ticari kullanıma izin vermiyor, rehber vokal zaten sadece prova için.
- **Gerçek prodüksiyonda** (FL Studio, elektrocu arkadaş) eklenecek her sample'ın lisansı bu tabloya yazılsın.
