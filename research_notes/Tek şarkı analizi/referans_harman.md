# Reference blend: Emir Can İğrek × Zeynep Bastık × Çakal × BLOK3, and a verdict on "Varınca Yaz" v3

Date: 16 Dec 2026. Brief from the artist: much higher quality in sound and lyric, a blend of these four, playable on voice and acoustic guitar alone, but produced for a mass Spotify TR audience. This note adds to `soz_zanaati.md` (which already covers BLOK3 and Çakal lyrics), `akis_tempo.md` and `tiktok.md`. It does not repeat them.

**Status key:** [V] verified on a page I opened · [M] measured by me · [S] search snippet only · [I] inference.
**Quoting rule:** at most 6 words per quote, marked ❝ ❞.
**Scratch data** (not in repo): `/tmp/claude-0/s/914066505133/scratchpad/harman/`: `emb.jsonl` (Spotify embeds), `sbpm.jsonl` (songbpm), `vmetrics.jsonl` and `bmetrics.jsonl` (demucs-separated 30-s previews), `raw/lrc/` (lyrics), `raw/chords/` (chord pages).

---

## 0. Method

- **Song selection:** each artist's song list on kworb, by all-time Spotify streams ([Emir Can](https://kworb.net/spotify/artist/4XP7cGw4t8BqZ8Du5q3bHg_songs.html), [Zeynep Bastık](https://kworb.net/spotify/artist/1mpOD8ZwHnbsryIuXWq0R1_songs.html), [Çakal](https://kworb.net/spotify/artist/6CPZWzcKiOKkHn4L2XI4i2_songs.html), [BLOK3](https://kworb.net/spotify/artist/1GMwSpFzrLd12jUX15bHB6_songs.html)). TR peak and days on chart come from [kworb TR daily totals](https://kworb.net/spotify/country/tr_daily_totals.html). [V]
- **BPM and key:** [songbpm](https://songbpm.com), matched by Spotify track ID (URLs are in `sbpm.jsonl`; BLOK3 and Çakal values reuse `akis_tempo.md`). songbpm often reports double or half time; I give the tempo that matches the strum. [V]
- **Chords:**
  - [akordefteri.com](https://akordefteri.com) song pages `/sarki/<artist>-<title>-akor`, which give the key, the chord list and the capo/shape the transcriber shows. [V]
  - Cross-checked on [Ultimate Guitar](https://www.ultimate-guitar.com) where it exists (Nalan, Can Dostum, Ali Cabbar, Beyaz Skandalım, Lan, Dargın, Uslanmıyor Bu, Her Mevsim Yazım, Bırakman Doğru Mu, Kusura Bakma, Sevmeyi Denemedin). The two sites agree on every overlap. [V]
  - akorlar.com, akorsepeti, e-chords, chordify and songsterr returned 403.
  - **No chord sheet exists for any Çakal song on either working site.** His loops are estimated from audio (§1.3). [M]
- **Structure timing:** first vocal and first chorus from lrclib synced lyrics; length from the Spotify embed. [V]
- **Voice and backing:** demucs on the 30-s Spotify preview, then `vmetrics.py` (pYIN pitch) and `bmetrics.py` (band shares of the backing). [M]
  - These measure **one 30-s window per song**, not the whole song.
  - pYIN can drop an octave on breathy low notes.
  - "tune15" is the share of voiced frames within ±15 cents of a semitone. Hits median 51%; a hard-tuned voice is above 70% (`tiktok.md`).

---

## 1. Per artist: biggest songs, sound, chords

### 1.1 Emir Can İğrek (not in the earlier corpus)

| Song (year) | TR peak · days · TR-chart streams | BPM · key | Chords as written (shape/capo shown) | 1st vocal / 1st chorus / length | Voice median (p5–p95), range, tune15 |
|---|---|---|---|---|---|
| Kor (2021) | #5 · 987 d · 126M | 93 · C minor | Cm Ab Fm Gm/Bb (Am shapes, capo 3) | 0:11 / 0:31 / 2:59 | G♯3 (G2–D4), 18.5 st, 58% |
| Nalan (2019) | #2 · 864 d · 60M | 91 · G minor | Gm Eb F, Cm Dm (Em shapes, capo 3) | 0:02 / 0:43 / 3:20 | A3 (D3–D4), 12.1 st, 43% |
| Ali Cabbar (2023) | **#1** ×10 · 164 d · 44M | 129 (65 felt) · F minor | Fm Cm Bbm (Em shapes, capo 1, on both sites) | 0:34 / strophic, title ends every couplet / 3:09 | F3 (C3–C4), 12.3 st, 50% |
| Can Dostum (2023) | #5 · 511 d · 71M | 94 · E minor | Em C D, Am Bm (open, no capo) | 0:01 / 0:40 / 2:28 | F♯3 (B2–C4), 12.7 st, 40% |
| Beyaz Skandalım (2018) | #14 · 908 d · 71M | 90 · D/A minor | Am Dm C **Bb** (i–♭II–III–iv, a Phrygian ♭II) | 0:25 / 0:45 / 3:35 | C4 (D3–E4), 14.7 st, 36% |
| Geçmiş Geçmişte (2026) | #11, **#12 on 14 Dec** · 186 d | 126 (63 felt) · A minor | Am G F Dm, Em (open) | 0:18 / 0:49 / 2:57 | E3 (A2–B3), 14.9 st, 42% |

Sources: kworb, songbpm and akordefteri [V]; voice [M]. Chord pages: [Kor](https://akordefteri.com/sarki/emir-can-igrek-kor-akor), [Nalan](https://tabs.ultimate-guitar.com/tab/2912243), [Ali Cabbar](https://tabs.ultimate-guitar.com/tab/5244957), [Can Dostum](https://akordefteri.com/sarki/emir-can-igrek-can-dostum-akor), [Beyaz Skandalım](https://akordefteri.com/sarki/emir-can-igrek-beyaz-skandalim-akor), [Geçmiş Geçmişte](https://akordefteri.com/sarki/emir-can-igrek-gecmis-gecmiste-akor).

- **Harmony.** Three to five chords, always minor. He reaches for **modal colour**: a ♭II (Beyaz Skandalım), and a major V in Dargın (§1.2). Every song sits on open Am or Em shapes with a capo. [V]
- **Tempo.** 90–94 straight, or ~126 with a half-time feel. [V]
- **Voice.** Wide (12–18.5 semitones inside one 30-s window), loosely tuned (36–58%), sitting around F♯3–C4 with tops at D4–E4. This is the least "produced" male voice of the four. [M]
- **Backing.** Low percussive share in 4 of 6 songs (0.04–0.19), so in these windows the backing is held or strummed rather than drum-led. Sub-90 Hz shares run 0.42–0.89. In 4 of 6 the voice sits *under* the backing (−3 to −10 dB). [M; "band in a room" reading I]
- **Instruments by name:** not verified. YouTube watch pages were rate-limited, so I could not read credits (Gaps).
- **Covers:**
  - Kor has acoustic covers (36K) and a piano cover (20K), plus a 2.4M live arena video. [V [YouTube search](https://www.youtube.com/results?search_query=emir+can+i%C4%9Frek+kor+akustik)]
  - Geçmiş Geçmişte has many small guitar covers (1–5K) and a ukulele lesson. [V]

### 1.2 Zeynep Bastık (not in the earlier corpus)

| Song (year) | TR peak · days · TR-chart streams | BPM · key | Chords (shape/capo shown) | 1st vocal / 1st chorus / length | Voice median (p5–p95), tune15 |
|---|---|---|---|---|---|
| Lan (2024) | **#1** ×30 · 387 d · 111M | 102 · E♭ minor | Ebm Db Abm Bbm, one 4-chord loop for the whole song (Dm shapes, capo 1) | 0:22 / 0:41 / 3:16 | C♯4 (A♯3–F♯4), 50% |
| Ara (2022) | #2 · 422 d · 78M | 82 · F/C minor | Fm Cm Bb (Em shapes, capo 1) | 0:23 / 0:58 / 3:00 | D♯4 (B3–G4), 64% |
| Kör Sevdam (2025) | #5 · 262 d · 53M | 90 · E minor | **Em Bm Am, all open, no capo** | 0:25 / 1:07 / 3:11 | F♯4 (D4–B4), 62% |
| Uslanmıyor Bu (2020) | #3 · 477 d · 34M | 86 · G minor | Cm Dm Gm, D# F (Am shapes, capo 3) | 0:06 / 0:59 / 3:13 | G4 (C4–B4), 46% |
| Dargın, w/ Emir Can (2020) | **#1** ×5 · 337 d · 24M chart streams on one ID; 84M all-time on the main ID | 86 · D minor | **Dm C Bb A7** (+Gm, Bbmaj7) | 0:12 / 0:57 / 4:02 | E4 (F3–A♯4) |
| Bırakman Doğru Mu, Anıl Piyancı ft. ZB (2019) | 156M all-time | 90 · F minor | Fm Db **C** (i–VI–V) | 0:01 (chorus first) / 0:01 / 4:21 | G4 (C4–C5) |

Sources: kworb, songbpm, akordefteri and UG [V]. Chord pages: [Lan](https://akordefteri.com/sarki/zeynep-bastik-lan-akor), [Ara](https://akordefteri.com/sarki/zeynep-bastik-ara-akor), [Kör Sevdam](https://akordefteri.com/sarki/zeynep-bastik-kor-sevdam-akor), [Uslanmıyor Bu](https://akordefteri.com/sarki/zeynep-bastik-uslanmiyor-bu-akor), [Dargın](https://akordefteri.com/sarki/zeynep-bastik-dargin-emir-can-igrek-akor), [Bırakman Doğru Mu](https://tabs.ultimate-guitar.com/tab/zeynep-bastik/birakman-dogru-mu-chords-2879942). Voice [M], female.

- **Two production families** [M]:
  - **Acoustic band.** Uslanmıyor Bu: sub-90 0.23, 90–300 Hz 0.51. Her Mevsim Yazım – Akustik: 0.28 / 0.65. Here guitar and bass carry the low end.
  - **Modern pop low end.** Lan 0.68 and Ara 0.59 sub-90, i.e. an 808 or synth bass.
- **The same songs live in both.** Her Mevsim Yazım (#2 ×17) also has an official acoustic version with Oğuzhan Koç (93 → 90 BPM). [V kworb, songbpm]
- **Writer credit.** Lan's words and music are by Mabel Matiz; she is the singer. [S [Onedio](https://onedio.com/haber/zeynep-bastik-in-soyledigi-lan-sarkisini-yapay-zeka-soz-ve-muzik-sahibi-mabel-matiz-e-okutunca-begeni-yagdi-1211339)]
- **Harmony.** Same palette as Emir Can: three or four minor chords, often with a major V or a harmonic-minor colour (Dargın A7, Bırakman Doğru Mu C, Her Mevsim Yazım F in B♭ minor). [V]

### 1.3 Çakal (only what `soz_zanaati.md` and `akis_tempo.md` lack)

| Song | TR peak · TR-chart streams | BPM (felt) · key (songbpm) | Chord estimate from audio [M, low confidence] | Voice median, range, tune15 [M] |
|---|---|---|---|---|
| Diyardan Diyara | #7 · 106M | 105 (53) · E minor | F♯m-centred loop with Bm, A (disagrees with songbpm) | E3, 10.0 st, 59% |
| İmdat | #1 ×53 · 86M | 134 (67) · E minor | Am with Dm, Em and a passing A major | B3, **4.4 st**, 53% |
| Lütfen | #1 · 64M | 125 (63) · D♯ minor | unresolved | A♯3, **5.0 st**, **72%** |
| Aşk Olsun | #5 · 70M | 124 (62) · C♯ minor | F♯m–C♯ major (a harmonic-minor V?) | G♯3, 7.8 st, **71%** |
| Gözler | #3 · 44M | 124 (62) · C♯ minor | one chord (A♭/G♯) through the window | C♯4, 7.7 st, **77%** |

- **How reliable the estimate is.** I checked the chord estimator (`scripts/chordest.py`) on three songs with known sheets:
  - Kor: it found Cm, Ab, Fm, Gm, Bb, which is correct.
  - KUSURA BAKMA: Dm, Am, Bb, C, correct.
  - Dargın: Dm, Bb, Gm and C, correct, but it read A7 as Am.
  - So the Çakal estimates are usable for *how many* chords there are, less so for exact roots. [M]
- **What this adds to the corpus** [M; I]:
  - **Narrow, tightly tuned voice:** 4–8 semitones inside a chorus window; 3 of 5 songs at 71–77% on the grid. The tuning is audible as a production effect. The other three artists sit at 36–64%.
  - **Harmony is a 1–3 chord drone or loop under a sub-bass:** sub-90 share 0.54–0.82. The beat carries the song, not the changes.
  - **Half-time trap at 124–134 BPM** (felt 62–67), the only one of the four that lives there.
- **Guitar transfer.** No chord sheets on two large Turkish chord sites, and his YouTube results are lyric and concert clips, not guitar covers. [V [YouTube search](https://www.youtube.com/results?search_query=%C3%A7akal+diyardan+diyara+akustik)] Çakal is the part of the blend that does **not** survive voice + guitar. Take his delivery and humour, not his harmony. [I]
- **The literal blend already exists, and it underperformed.** "Yara İzi" (Çakal & Zeynep Bastık, released 29 Oct 2026):
  - peak **#148**, 3 days on chart, 256K chart streams; an acoustic video went up on 15 Dec [V kworb; V YouTube search];
  - lyric: an extended book/scar metaphor in literary register, measured vocal tune15 33% [V [lrclib](https://lrclib.net/api/get/41031390); M].
  - *Inference:* two of these four names on one song, in a poetic, abstract register, did not reach the audience. That supports keeping the blend concrete and spoken.

### 1.4 BLOK3 (adds what `soz_zanaati.md` lacks)

| Song | TR peak · TR-chart streams | BPM · key | Chords (shape/capo shown on akordefteri) | Voice median (p5–p95), tune15 [M] |
|---|---|---|---|---|
| SEVMEYİ DENEMEDİN (2024) | #1 ×35 · 251M | 100 · C♯ minor | C♯m G♯m F♯m (Am shapes, capo 4) | **D3 (A2–E3)**, 43% |
| aklına ben gelicem (2023) | #1 ×21 · 212M | 100 · B♭ minor | Gbmaj7 Bbm Ab (E shapes, capo 2) | C4 (C3–D♯4), 63% |
| KUSURA BAKMA (2025) | #1 ×61 · 171M | 100 · D minor | **Dm Am Bb C** (open plus one barre) | **C♯3 (A2–A3)**, 49% |
| git | #1 ×18 · 162M | 86 · F♯ minor | C♯m F♯m Bm (Em shapes, capo 2) | F3 (C3–B3), 43% |
| napıyosun mesela ? | #2 ×20 · 159M | 92 · G minor | Gm Dm Cm (Em shapes, capo 3) | F3 (C♯3–A3), 56% |
| Sebebi Yar (2026) | #1 ×45 · 109M | 94 · D♯ minor | **two chords**, Bmaj7 ↔ Bbm7 (A shapes, capo 2) | F3 (C♯3–G3), 54% |

Sources [V]: [Sebebi Yar](https://akordefteri.com/sarki/blok3-sebebi-yar-akor), [Kusura Bakma](https://akordefteri.com/sarki/blok3-kusura-bakma-akor), [Sevmeyi Denemedin](https://akordefteri.com/sarki/blok3-sevmeyi-denemedin-akor), [Aklına Ben Gelicem](https://akordefteri.com/sarki/blok3-aklina-ben-gelicem-akor), [Napıyosun Mesela](https://akordefteri.com/sarki/blok3-napiyosun-mesela-akor), [Git](https://akordefteri.com/sarki/blok3-git-akor).

- **Harmony is natural minor with a *minor* v.** Dm–Am, C♯m–G♯m, Gm–Dm, F♯m–C♯m: no leading tone, no major V. That is the opposite of the Emir Can/Zeynep major-V colour. A VImaj7 is his "modern" chord (Sebebi Yar, aklına ben gelicem). [V]
- **The lowest male register of the four.** Medians C♯3–F3; SEVMEYİ DENEMEDİN and KUSURA BAKMA peak around E3–A3. Close-miked, loosely tuned (43–56%). [M]
- **Low end.** Sub-90 shares 0.49–0.74 (808). [M]
- **Production by song.** Hürriyet calls SEVMEYİ DENEMEDİN "acoustic" and aklına ben gelicem "rock-leaning". [V via `sanatci_vakalari.md`]
- **The cover engine is the biggest of the four.** KUSURA BAKMA: covers by VOCALID MUSIC (**8.8M**), EFSUN "Akustik Cover" (**1.79M**) and Didar Nepes (**1.74M**); the official video has 307M. [V [YouTube search](https://www.youtube.com/results?search_query=kusura+bakma+blok3+akustik+cover)] napıyosun mesela has a 70s-style cover by Turkish Echoes at 7.97M. [V]

---

## 2. Lyric devices per artist

### 2.1 Emir Can İğrek (6 songs read in full on lrclib: [Kor](https://lrclib.net/api/get/8807041), [Nalan](https://lrclib.net/api/get/7282082), [Ali Cabbar](https://lrclib.net/api/get/8306156), [Can Dostum](https://lrclib.net/api/get/8998637), [Beyaz Skandalım](https://lrclib.net/api/get/10986845), [Geçmiş Geçmişte](https://lrclib.net/api/get/41370541))

- **Short and repetitive.** 55–84 words of unique lines per song. Repetition ratio 1.6–2.5 (Kor 2.5: 19 unique lines sung 48 times). Our v3 has 104 words and a ratio of 1.7. [M]
- **Openings are physical or folk-formula, never a thesis.**
  - Can Dostum opens on getting dressed: ❝Giyindim, hazırlandım❞.
  - Kor opens on a folk image: ❝Yüze düşmüş zülüf❞.
  - Beyaz Skandalım opens walking, ❝elim cebimde❞. [V]
- **His signature: old diction colliding with one modern, absurd, concrete detail.**
  - Kor stays in türkü vocabulary (kor, gönül, bardak), then asks for ❝Belediyenin tüm hoparlörlerinden Müzeyyen çalınsın❞.
  - Nalan stays in garden/storm imagery, then: ❝Ben karşının taksisiyim❞ / ❝Ömrünün 'Hay aksi!'siyim❞.
  - Geçmiş Geçmişte follows a film-review joke with ❝Oyunculuk rezaletti❞. [V]
- **Arabesk/türkü vocabulary is dense but idiomatic.** About 16 per 100 words in Kor and Nalan (gönül, yan-, kor, yara). They come as folk formulas (yer yer, sağdan soldan), not therapy words. Can Dostum has 0. [M]
- **The hook is a refrain cell that closes every quatrain**, or a name.
  - Kor's ❝Vazgeçmişsin benden❞ closes every quatrain (12 times in 2:59).
  - Ali Cabbar ends every couplet with the name.
  - Nalan hangs on the woman's name. [V]
- **Last-chorus twist.** Nalan's final line swaps ❝kara meleğim❞ for ❝kara lekeyim❞: one word changes and recolours the whole song. [V]
- **Puns on the title phrase.** ❝Kardan sevdan güneşte❞; ❝Geçmiş geçmişte / Yanlış yanlışta❞ reduplication. [V]
- **How he addresses "sen".** Names her (Nalan) or a friend (Can), and calls her "sevgilim" or "kuzum". Can Dostum has the friend's name as vocative, and the oath pair ❝Valla' yoksun / Billa' yoksun❞ as its hook. [V]
- **Reported speech gives an absurd instruction, not a question.** In Ali Cabbar the father tells him to take his clarinet: there's a wedding tonight (hers). [V]
- **Humour and irony.** Constant and deadpan; never explained. ❝Allah mesut etsin hepinizi❞ is a blessing used as a slammed door. [V]
- **Folk idiom carries double meaning.** In Ali Cabbar ❝başkasına varmış❞ means *married someone else*. [V] This matters for our hook verb (§5).

### 2.2 Zeynep Bastık (6 songs: [Lan](https://lrclib.net/api/get/26491992), [Ara](https://lrclib.net/api/get/1972971), [Kör Sevdam](https://lrclib.net/api/get/21950837), [Uslanmıyor Bu](https://lrclib.net/api/get/8238774), [Dargın](https://lrclib.net/api/get/16129306), [Her Mevsim Yazım](https://lrclib.net/api/get/36058542))

- **The hook is one spoken word or a repeated imperative**, carrying the most colloquial syllable in the song:
  - ❝Sana ben ezelden geldim, lan❞ puts an old word (ezel) and a street word (lan) in one line;
  - ❝Ara, ara, ara❞ is a triple imperative;
  - ❝Uslanmıyor bu❞;
  - Uslanmıyor Bu opens on the vowel chant ❝Ay, ay, ay, ay❞. [V]
- **Imperatives to "sen" run through the songs:** ❝Bi' çağır hele❞, ❝Al beni yatağına❞, ❝Sar beni deli gibi❞, ❝Gel konuşalım ordan burdan❞. [V]
- **Questions cluster in one section.** Ara has 7 question lines, Her Mevsim Yazım 5, almost all in one verse. [M]
- **Register: literary-folk nouns with spoken particles.** ezel, alın yazı, derman, tanyeli, yaman gül, viraneyim, sitting next to lan, hele, tamam, bi'. Arabesk vocabulary is 4–8 per 100 words. [M]
- **Concrete detail is low.** Images are folk-poetic (bahçe, orman, uçurum, mum). Her persona, the female voice, and the folk metaphors are the parts *not* to copy for a male street-pop single. [I]
- **What to take:** hook construction (one word, repeated or vocative) and the mixed register inside one hook line. [I]
- **Dargın's opening is the model for a cold, adult first line:** ❝Çıkıyorum hayatından bu akşam derhal❞. [V]

### 2.3 Çakal: what `soz_zanaati.md` lacks

- **He names the friend** (❝Akşama ev var mı, Rüştü?❞ is already quoted there). The friend's line is a *request*, not a comment on the story.
- **The hook is a 1–2 word chant repeated 16–17 times** on 2–3 pitches (measured range 4–8 semitones).
- **Self-mockery in the third person** (Diyardan Diyara). [V lyrics; M range]
- **Contrast with Yara İzi.** The Çakal × Zeynep duet abandons all of this for an abstract book metaphor and charted at #148 (§1.3). [V; I]

### 2.4 BLOK3: what `soz_zanaati.md` lacks

- **The hook states the failure in plain words in the first chorus line.** KUSURA BAKMA's chorus line 1 (V on UG/akordefteri): he still can't get past her. Line 2 is the apology plus the can't-say-it. **No metaphor.** [V]
- **He never names his song's concept as an abstract noun.** He acts it out, or apologises for it. [I from the 7 corpus songs plus these 2]

---

## 3. Songs that work both ways (voice + guitar and produced), 2024–2026 plus two older anchors

| Song | Produced success | Voice + guitar evidence | Chords · tempo |
|---|---|---|---|
| BLOK3 – KUSURA BAKMA (2025) | #1 ×61 d | Covers 8.8M / 1.79M (Akustik) / 1.74M [V] | i–v–VI–VII (Dm Am Bb C) · 100 |
| BLOK3 – Sebebi Yar (2026) | #1 ×45 d | "which cover is better?" Short 1.4M (`tiktok.md`); tab video 19K [V] | 2 chords · 94 |
| BLOK3 – SEVMEYİ DENEMEDİN (2024) | #1 ×35 d | Produced as an acoustic song (Hürriyet); lesson 18K; cover Shorts 9–14K [V] | i–v–iv, 3 chords · 100 |
| BLOK3 – napıyosun mesela ? | #2 | Turkish Echoes cover 7.97M; Filiz cover 690K [V] | i–v–iv · 92 |
| Zeynep Bastık – Lan (2024) | #1 ×30 d | Covers small (≤57K) [V] | one 4-chord minor loop · 102 |
| Zeynep Bastık – Kör Sevdam (2025) | #5 | Covers ≤17K [V]; **all open shapes**, no capo | i–v–iv · 90 |
| Emir Can – Geçmiş Geçmişte (2026) | #11, still #12 | Many 1–5K covers, ukulele lesson [V] | i–VII–VI–iv · 126 / 63 |
| *Anchor:* Dargın (2020) | #1 | **Official "Dargın (Akustik)" 15.9M** vs official video 66.3M; fan covers 250K+ [V] | Andalusian i–VII–VI–V (Dm C Bb A7) · 86 |
| *Anchor:* Her Mevsim Yazım (2020) | #2 ×17 | Official Akustik w/ Oğuzhan Koç (charted, #190) [V] | minor with a major V · 93 |
| *Counter-example:* Çakal × Zeynep – Yara İzi (2026) | #148, 3 days | Acoustic video 110K in 1 day [V] | – · abstract lyric |

Covers searched on YouTube results pages; view counts as displayed on 16 Dec. [V]

**What the both-ways songs share** [V counts; I conclusions]:
1. **A core loop of 2–4 chords** (at most 5 in the song), minor key, on Am- or Em-family open shapes plus a capo. 9/9 positive rows.
2. **Tempo 86–102 straight.** 8/9; the exception is Geçmiş Geçmişte (126, felt 63).
3. **The voice carries the hook unaccompanied.** The hook line works as a spoken sentence, with no production event (drop, chop) needed to make it land. KUSURA BAKMA, Sebebi Yar and Dargın all open the chorus on the title words.
4. **The produced version adds a low end and a kit under the same loop.** It does not add new harmony. The arrangement layer that changes between versions is sub-bass + drums, not chords. [M from sub-90 shares; I]
5. **The biggest cover numbers belong to the plainest lyrics** (KUSURA BAKMA, Dargın). Covers did not attach to the metaphor-heavy duet. [I]

---

## 4. The blend recipe (testable)

| Dimension | Take from | Target | Test |
|---|---|---|---|
| Tempo | BLOK3 (86–100), Emir Can (90–94), Zeynep (86–93 acoustic-led) | **92–96 BPM straight**, hats in double time (184–192) for the produced version | 15/18 non-Çakal songs in §1 sit in 86–102 [V]. Our 122 half-time (61 felt) matches only Çakal and Geçmiş Geçmişte. Decide by having him sing the chorus to a 94 click and to the 122 instrumental, guitar only, and keep the one where the strum doesn't drag or rush. |
| Key | His voice | Chorus sustained peak at **C4–E4**; verse median around F3–A3 | Emir Can tops D4–E4, BLOK3 verses F3 [M]. Re-run `vmetrics.py` on his take. |
| Guitar shapes | All four | **Am-family (Am G F E, Dm) or Em-family (Em D C B7, Am)**, capo chosen from the key. D minor = Am shapes capo 5; G minor = Em shapes capo 3, as in Nalan, napıyosun mesela and Uslanmıyor Bu. | Every chorus chord must be an open shape at the chosen capo, at most one barre. |
| Verse harmony | BLOK3 | 2–3 chord **natural-minor loop with minor v** (i–v–iv or VI–v), no leading tone | Verse contains no major V. |
| Chorus harmony | Emir Can and Zeynep (Dargın) | **Andalusian i–VII–VI–V with the major V once per 4 bars**: the Hicaz/harmonic-minor lift | The V-chord quality flips from minor (verse) to major (chorus). That flip *is* the blend in one chord. |
| Modern colour | BLOK3 | VImaj7 in the post-chorus or bridge (Sebebi Yar, aklına ben gelicem) | At most one maj7 colour per section. |
| Arabesk colour | Emir Can (Beyaz Skandalım) | Optional ♭II passing chord, once, at the bridge's end | No more than once. |
| Low end | Çakal, BLOK3 (produced); Zeynep acoustic (unplugged) | Produced: 808 following the chord root, sub-90 share ≈0.55–0.70. Acoustic: guitar plus bass, 90–300 Hz share ≥0.5 | `bmetrics.py` on both bounces [M refs: Lan 0.68 / HMY Akustik 0.65 low-mid]. |
| Layers by section | – | **Intro:** the guitar figure alone (the cover part, heard first). **Verse:** guitar + sub + sparse hats, voice close and low. **Pre:** drop the kick, guitar + pad. **Chorus:** full kit, doubled lead, octave harmony on the title. **Post-chorus:** Çakal-style 2–3 note chant on the title, tuned tight. **Bridge:** guitar and voice only. | Mute test: solo guitar + lead over the whole produced song. Every section must still rise into the chorus. |
| Turkish instrument | Emir Can's türkü world (Ali Cabbar's lyric names the gırnata) | One short melodic answer (bağlama or klarnet) between chorus halves, not a bed | Instrument choice is untested here; instrument identities in the references were not verified (Gaps). |
| Vocal tuning | BLOK3 and Emir Can (36–58%), Çakal (71–77%) | Lead 45–60% within ±15 c; the post-chorus chant may go hard-tuned | `vmetrics.py`. |
| Vocal range in one chorus | Emir Can 12–18 st, BLOK3 6–12 st | 9–12 semitones | `vmetrics.py`. |
| Lyric size | Emir Can and Zeynep | **55–90 words of unique lines, repetition ratio ≥1.8** | Script in scratch (`lexstat.py`). v3: 104 words, 1.73. |
| Register | All | **Spoken BLOK3 admission + one Emir Can-type collision** (one old türkü/arabesk idiom against one absurd modern detail) **+ a Zeynep-type hook word repeated** **+ a named Çakal-type friend** | Exactly one folk idiom per section. The concept never appears as an abstract noun. |
| Ending | Emir Can (Nalan) | The final chorus changes one word to reframe the hook | The last line differs from chorus 1 by exactly one word. |
| Length | BLOK3 2:29–3:06, Çakal 2:16–2:36 | 2:35–3:00 | First chorus by 0:31, as in `akis_tempo.md`. |

---

## 5. Line-by-line critique of v3, judged against these four

Two numbers first:
- **Arabesk/türkü vocabulary in v3 is 2.9 per 100 words**, against 16 in Kor and Nalan and 7–8 in Lan and Kör Sevdam. [M] Today the lyric sits entirely in the Çakal/BLOK3 street register. Nothing in it sounds like Emir Can or Zeynep.
- **The concept (gentlemanliness) is *stated* 3 times** (beyefendilik ×2, beyefendi ×1) **and *listed* 5 times** (taxi, door, plate, fare, plus "son anda susarım"). None of the four artists names their concept as an abstract noun; they show it once and joke about it once.

| # | Line | Verdict | Why, against the four, and what the line should do instead |
|---|---|---|---|
| V1.1 | Montunu giydin, daha şarkı bitmemiş | **KEEP** | The best opening in the draft. A physical act, to "sen", time told by the song and not by a clock. It is the move Emir Can makes in Can Dostum (dressing). Trim "daha" if the metre is tight. |
| V1.2 | Her yere geç kalan kız, bu sefer erken | **FIX** | The trait-irony is good: she has a face. But "kız" is third person one line after "sen". Emir Can, Zeynep and BLOK3 never switch person inside a verse. Keep the trait and the "for once early" pivot, addressed to her. |
| V1.3 | Taksini ben çağırdım | **FIX** | The admission (he helped her leave) is right. But three collisions sit on one word: taxi is Emir Can's own image in Nalan (❝Ben karşının taksisiyim❞); "çağır" is Lan's hook verb (❝Bi' çağır hele❞) and an Emir Can title (Çağır, #28); and the pre-chorus repeats the verb. Keep the act; choose the one detail of booking the ride that only he would notice, so the verb isn't needed twice. |
| V1.4 | Kapıyı da ben açtım, of | **CUT** | A second item in a chivalry list (same "ben + -dım" frame). Door-opening is the stock gentleman gesture. In Kor, the fourth line of each quatrain is where the turn lands. This slot should turn (what he *didn't* do, or what she did), not add an item. "of" is fine as a pad elsewhere. |
| P1 | Kanka dedi: "Oğlum, sen niye çağırdın?" | **REWRITE** (the artist is right) | (1) "Kanka dedi" spends the downbeat on a speech tag, and "kanka" + "oğlum" is a double address, i.e. filler. (2) "Çağırdın" is ambiguous: the taxi? her? So the quote lands as a puzzle, not a jab. (3) It is a *question*, and the next line answers it, so the joke is explained. In this lane the friend's line is an odd **instruction or request** that needs no answer: Ali Cabbar's father hands him his clarinet for *her* wedding; Çakal asks Rüştü for a flat. It should be the friend's real words, ideally with his **real name**, at most ~8 syllables, and it should sting by itself, so the pre-chorus rises on tension instead of resolving. |
| P2 | Bilmiyom ya, beyefendilik işte | **REWRITE** (keep "Bilmiyom ya") | "Bilmiyom ya" is good spoken Turkish. "Beyefendilik" is a 6-syllable abstract noun that names the song's thesis: the slogan tell (`soz_zanaati.md` marker 6). BLOK3 answers with a blunt admission of failure, not a label. The line should either swallow the answer (a shrug, an interjection) or confess the real reason in plain words. |
| P2.3 | Hep böyle yaparım, son anda susarım | **CUT or FIX** | An honest BLOK3-type admission with a good absolute ("hep"). But it says what the bridge says ("Gitme demedim, diyemedim"), and "son anda" plus a tidy -arım/-arım rhyme is generic. Keep one of the two statements. If this one stays, it needs one specific past instance. |
| P2.4 | Ağzımdan bi' tek bu çıktı: | **KEEP** | A good mechanical line. It turns the chorus into a quotation of his own words, so the hook becomes reported speech (rule 12) without a third party. Spoken elision. |
| C1 | Varınca yaz demiştim | **KEEP** (hook) | It passes every hook test these four set: something you say to her (KUSURA BAKMA, Ara), obstruent consonants, an open "a" to hold. There is double-meaning potential Emir Can would use: "yaz" means write and summer (compare Zeynep's ❝Ben her mevsim yazım❞; low echo risk, but check it). |
| C2 | Hâlâ yazmadın, hiç mi varmadın? | **KEEP** | Stronger than the draft notes say. In türkü idiom "varmak" also means *to marry someone* (Ali Cabbar: ❝başkasına varmış❞). That is a ready-made Emir Can-style last-chorus twist (see "Closing"). |
| C3 | Haritada döndün köşeyi | **FIX** | The idea (the app's little car turning the corner) is the most original image in the song, but it doesn't decode in 3 words on first listen. "Haritada" reads as abstract, and the inverted word order (verb before object) is written-poetic. Emir Can's absurd details decode instantly (municipal loudspeakers, the taxi from across the road). Name the app thing plainly, in spoken word order. |
| C4 | Yoksa vardın da bana mı yazmadın? | **KEEP** | A real, petty reproach-question, the napıyosun mesela kind. It sharpens C2 rather than repeating it. |
| Drop | Varınca yaz ×2 | **KEEP, consider ×3** | Zeynep's ❝Ara, ara, ara❞ and Çakal's chant hooks show the triple repeat on 2–3 pitches is the post-chorus form. The final "z" gives a clean chop. |
| V2.1 | Plakasını ezberledim, ne gerek varsa | **FIX** | Memorising is the "numarayı ezbere bilmek" cliché family (`soz_zanaati.md` §5a). "ne gerek varsa" is the narrator judging his own act, which none of the four do; Emir Can never comments on his absurd details. Keep a petty act only if it is real, and drop the self-verdict. |
| V2.2 | Parasını bile ben ödedim | **CUT** (or keep as the *only* act) | The fourth "ben + -dım" chivalry item. "Bile" is good spoken Turkish, and money is fair game (BLOK3, Çakal). But a list of favours reads as a case being argued. Logic check: app rides are often paid in-app. If it stays, it replaces V1.3/V1.4, not adds to them. |
| V2.3 | Her şarkının sözünü yanlış bilirdin | **KEEP** | Her trait, affectionate, with an absolute ("her"). Zeynep-level tenderness with Çakal-level specificity. |
| V2.4 | Bi' beni doğru bildin, o da yanlışmış | **KEEP, and promote** | The best line. An Emir Can-type wordplay pivot (compare ❝Kardan sevdan güneşte❞) that holds blame and tenderness at once. Buried in verse 2, few hear it. Consider giving its job (the sting) to the final chorus or the bridge. |
| B1 | Gitme demedim, diyemedim | **KEEP** | Unchanged from `soz_zanaati.md`. Here it duplicates P2.3, so one of them goes. |
| B2 | Beyefendi oldum da ne oldu? | **CUT** | The third statement of the thesis, as a rhetorical question (rule 17). BLOK3 and Emir Can never ask the song's moral out loud. |
| B3 | Mekân kapanana kadar dans ettim | **KEEP, make the place specific** | Dance as a detail of the night, exactly as Çakal does it (❝dans ettim Antalya'da❞). Name the place: a name is an Emir Can/Çakal detail, "mekân" is a category. |
| B4 | Işıklar yanınca herkes gördü | **FIX** | The lights coming up at closing time is a good, true moment. But "ışıklar" is on the cliché list, and "herkes gördü" leaves the object and the witness vague. Let one named witness see one thing, ideally the friend from the pre-chorus, closing his loop. |
| Closing | …Varınca yaz demiştim, hâlâ yazmadın | **FIX** | It only compresses the chorus. Nalan's ending swaps one word to recolour the song. Use the "varmak = to marry someone" reading, or switch who is waiting for whose message, with **one word changed**, not a new line. |

**Overall verdict.**
- The chorus, the first line and the wordplay pivot are at the level of these artists.
- The verses and pre-chorus are a list of favours plus two labels for the concept, all in one street register.
- To sound like this blend, the rewrite needs:
  - fewer items (one favour, not five);
  - one named friend with an odd instruction;
  - one old türkü/arabesk idiom set against the taxi-app detail;
  - the concept never named;
  - a one-word twist at the end.

---

## 6. Gaps

- **YouTube watch pages** were rate-limited (Google "sorry" redirect) after the search pages, so I have no video descriptions or credits.
  - Instrument identities (bağlama, klarnet, strings) and producers are **not verified** for any reference song.
  - The only credits I have: Lan's words and music by Mabel Matiz [S]; Diyardan Diyara's producers in `sanatci_vakalari.md`.
- **Strumming patterns:** only UG lists them, for Ali Cabbar (labelled 115) and Bırakman Doğru Mu (labelled 80), in UG's coded format, which I did not decode. Cover videos were not watched.
- **Çakal chords** are audio estimates (§1.3); no sheet exists on UG or akordefteri, and the other Turkish chord sites returned 403.
- **Vocal metrics** come from one 30-s preview window per song. Zeynep's are a female voice and serve as register shape only.
- **Structure timings** for SEVMEYİ DENEMEDİN, aklına ben gelicem and git were not measured (no lrc fetched).
- **The four-artist tempo cluster (92–96) contradicts `akis_tempo.md`'s "keep 122 half-time"**, which is based on the wider Top 50. That is a decision for the artist (test in §4), not something this note settles.
