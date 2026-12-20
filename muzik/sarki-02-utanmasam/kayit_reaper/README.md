# Kayıt projeleri (REAPER)

Sol minör, güncel altyapı (v12 sözü, 94 BPM). Her dosya bir kayıt bloğu; açınca kayda hazır.

**Eski düzen.** Bu projeler ve `Ses/altyapi_sol.mp3` 20 Aralık'taki giriş ve ara eklenmeden önceki düzende (girişsiz, açılıştan hemen kıta 1). Bunlarla alınan kayıtlar da kullanılır: birleştirirken açılışla kıta 1 arasına 2 ölçü boşluk eklenir, satırlar yeni düzene oturur. Yeni düzenin altyapısı depoya konmaz (içindeki davul ve 808 örnekleri yeniden dağıtılamaz). Kullanıcıya ayrı gönderilen Windows kitinde o altyapı ve söz sayfası var; oradan inen kayıtların WAV yorumunda `surum=duzen2` yazar.

| Dosya | Ne söylenir | Önerilen tur |
|---|---|---|
| `1_Tam_sarki.rpp` | Baştan sona | 2 |
| `2_A_Kita1.rpp` | Kıta 1 + nakarat öncesi | 5 |
| `3_B_Nakarat.rpp` | Nakarat + "Ah… / Bi' utanmasam" | 5 |
| `4_C_Kita2.rpp` | Kıta 2 + "Son görülmen / yine kimleydin" | 5 |
| `5_D_Kopru.rpp` | Köprü | 4 |
| `6_E_Son_nakarat.rpp` | Son nakarat + kapanış | 4 |

Açılış ve ikinci nakarat ayrıca kaydedilmez: aynı ezgi, `kayit_sec.py` B bloğunun turlarından doldurur.

Nasıl:
1. `Ses/altyapi_sol.mp3` bir kez WAV'a çevrilir (`ffmpeg -i Ses/altyapi_sol.mp3 Ses/altyapi_sol.wav`); projeler WAV'ı açar.
2. Kulaklık tak (hoparlörden çalarsa altyapı mikrofona girer). Projeyi aç.
3. Kayıt: ⌘R. Altyapı bloğun iki ölçü öncesinden başlar, blok bitince başa döner; her tur ayrı "take" olur. Söyleyeceğin satır "Söz" kanalında yazılı.
4. Yeterli tur olunca boşluk tuşu (dur), sonra ⌘S. Kayıtlar `Kayitlar/<blok>/` altında WAV olarak durur.

Söz ekranı: `utanmasam.html` REAPER'ın web arayüzünden çalma konumunu okur, satırı büyük yazar, heceyi zamanında yakar, kayıtta kaçıncı turda olduğunu gösterir. Dosya REAPER'ın kaynak klasöründe `reaper_www_root/` içine konur; Tercihler → Control/OSC/web → Add → "Web browser interface" (port 8080, varsayılan sayfa `utanmasam.html`); tarayıcıda `http://localhost:8080/`.

Kayıtlar depoya girmez (depo herkese açık). Projeleri `araclar/reaper_proje.py`, söz ekranını `araclar/reaper_karaoke.py` yazar.
