# Utanmasam: v2 neden hâlâ yapay duruyor, ve üç yön örneği

17 Aralık. Sanatçının v2'ye cevabı: "Hâlâ sözler çok AI." Altıncı kez aynı eleştiri; bu kez yeniden yazmadan önce ölçtüm.

## Ölçüm: v2 ile 110 liste hiti

`araclar/soz_olc.py`, 14 Aralık 2026 listesinden toplanan 110 şarkının sözüyle karşılaştırır.

| Ölçü | Hitler (ortanca, %25–%75) | v2 |
|---|---|---|
| Yaygın kelime payı (şarkıların en az %15'inde geçen kökler) | %11,9 (8,5–17,1) | **%3,2** |
| Nadir kelime payı (en çok 2 şarkıda geçen kökler) | %28,9 (22,4–34,6) | **%46,0** |
| Soru satırı | %8,0 (2,8–15,4) | **%0** |
| Tekrar (toplam / tekil satır) | 1,8 (1,5–2,2) | 1,6 |
| Satır başına kelime | 5 (4–5) | 4 |
| "Sen" geçen satır | %11,9 | %14,3 |
| "Ben" geçen satır | %12,5 | %9,5 |

Yapı ve ölçü hitlerle aynı; fark kelimelerde. v2'nin kelimeleri (toka, yedek, hesap, bilek, yutkunmak, uzatmak) hit sözlerinde neredeyse hiç geçmiyor. Hitlerin dağarcığı dar ve ortak: hep, yine, artık, gece, hayat, nasıl, nerde, kimse, söyle, kalp, zaman, başka, dert, bekle, aklım, sensiz, içimde, yalnız, yalan, herkes, şimdi, neden.

Ölçülemeyen ama görünen ikinci fark: v2'nin 19 tekil satırının 9'u "cümle, vuruş" kalıbında ("Fotoları sildim, yedeği duruyor", "Kimse inanmadı, uzatmadım"). Her satır ayrı bir ince gözlem; şarkıdan çok reklam metni gibi okunuyor.

## Yöntemde ne yanlıştı

- Söz yazarı taramasından çıkan on tekniği (somut nesne, kendini ele veren satır, duyguyu adıyla söylememe) her satıra birden uyguladım. Bunlar Sezen Aksu ve Mabel Matiz çizgisinin teknikleri; hedef listedeki şarkılar ise duyguyu düz söylüyor.
- Sözleri yapay zekâ ajanlarına onaylattım. Aynı panel gerçek BLOK3 hitlerini en alta koymuştu; yani ajanların beğenisi "akıllı satır"ı ödüllendiriyor, dinleyicinin beğenisi başka.

Bundan sonra: ajan onayı ölçü değil. Söz onaylanmadan ses üretilmiyor. Ölçü, yukarıdaki sayılar ve sanatçının kulağı.

## Üç yön örneği (aynı kıta + nakarat, üç ağız)

**A · Düz ve dertli**

> Yine sabah oldu, uyumadım
> Herkese "iyiyim" dedim, inandılar
> Bir sen bilirdin hâlimi
> Sen de sormuyorsun artık
>
> Utanmasam "dön" diyeceğim
> Hâlâ aklımdasın, haberin yok
> Utanmasam kapına geleceğim
> Nerdesin şimdi, kiminlesin?

**B · Sokak ağzı**

> Bu gece de içtim, sana değil
> Mekânda herkes var, bir sen eksik
> Çocuklar "boş ver" diyor, veriyorum
> Sonra şarkın çalıyor, bitiyorum
>
> Utanmasam "dön" derim ya
> Gurur yapmışım, ne fayda
> Utanmasam ararım ya
> Sen çoktan unuttun, ben burda

**C · Sade şiirsel**

> Bu şehirde her sokak sana çıkıyor
> Yolumu değiştirdim, olmadı
> Adını anmıyorum kimseye
> Susunca geçer sandım, geçmedi
>
> Utanmasam "dön" diyeceğim
> Bir kelime, boğazımda kaldı
> Utanmasam yoluna çıkacağım
> Sen giderken hiç bakmadın

| Ölçü | Hitler | A | B | C |
|---|---|---|---|---|
| Yaygın kelime payı | %11,9 | %16,7 | %4,0 | %8,3 |
| Nadir kelime payı | %28,9 | %25,0 | %40,0 | %29,2 |
| Soru satırı | %8,0 | %12,5 | %0 | %0 |

Ölçüye göre A hitlere en yakın, C sınırda, B uzak (kök ölçüsü argo kelimeleri nadir sayıyor; B'yi olduğundan uzak gösteriyor olabilir). Sekiz satırlık örnekte sayılar oynak; karar kulakla verilecek.

Bu örnekler de benden çıktı; hiçbiri özgünlük taramasından geçmedi. Yön seçilince tam söz yazılır, sonra taranır.

## Sonuç (17 Aralık)

Sanatçı **B · Sokak ağzı**nı seçti. "Sana en çok yapay zekâ dedirten ne?" sorusuna cevabı: fazla akıllı, duygu yok, fazla düzgün ("kelimeler yabancı"yı işaretlemedi). Tam söz bu yönde yazıldı: `sozler.md` (v3).
