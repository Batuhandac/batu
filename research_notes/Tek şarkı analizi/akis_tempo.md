# Flow and tempo: how the Spotify TR Top 50 is built, measured against "Herkesin Bir Gideni Var"

Date: 16 Dec 2026. Corpus: the Spotify Türkiye daily Top 50 of 14 Dec 2026 (all 50 songs), plus ranks 51–60 where they add a focus artist, plus five past Çakal hits (İmdat, Mahvettim, Lütfen, Diyardan Diyara, Aşk Olsun; chart peaks #1–#7, 2021–23). Purpose: set the tempo, feel, length, section timing and vocal density of the debut single from evidence.

No lyric text from the corpus is quoted here. Only titles are named.

---

## 0. Sources, method, caveats

**Sources**

| What | Source | Coverage |
|---|---|---|
| Chart, streams | [kworb, Spotify TR daily, 14 Dec 2026](https://kworb.net/spotify/country/tr_daily.html) (local copy) | 50/50 |
| Track length | Spotify track pages, `music:duration` meta tag (`https://open.spotify.com/track/<id>`) | 50/50 |
| Tempo, key, mode | [songbpm.com](https://songbpm.com) search and song pages (e.g. [Sebebi Yar](https://songbpm.com/@blok3/sebebi-yar-r4qf1)). Matched by Spotify track ID, not by name | 50/50 + Çakal + ranks 51–60 |
| Tempo cross-check | [ReccoBeats API](https://api.reccobeats.com/v1/audio-features) | 18 overlaps. All 18 are identical to songbpm, so it is the same upstream analysis, **not** an independent check |
| Independent tempo/feel check | Own analysis of the 30-s Spotify preview clips with librosa 0.11: onset-envelope autocorrelation (top 3 periodicities) and librosa's own tempo estimate | 49/50 (Lvbel C5 has no preview) |
| Key cross-check | Krumhansl–Kessler key profiles on preview chroma (librosa CQT chroma, harmonic part) | 49/50 |
| Time-synced lyrics | [lrclib.net API](https://lrclib.net/docs) `/api/search`. Version picked by length match with Spotify (all within 1 s) | 47/50 synced. No synced version: SALDIR SALDIR, Medcezir, Oy Dedim |
| Our draft | `muzik/sarki-01-herkesin-bir-gideni-var/plan.md`, `zamanlama_orijinal.json` (per-syllable timing), render `orijinal_tum.wav` and `vokal_orijinal.pho` in the scratchpad | measured with the same scripts |

**Blocked hosts and workarounds.** tunebat.com, musicstax.com, getsongbpm.com and songdata.io all answer 403 with `cf-mitigated: challenge`. That is the site's own Cloudflare bot check, not the session proxy. The getsongbpm API needs a key (401). Workaround: songbpm.com (reachable, Spotify IDs on every result), ReccoBeats, and our own analysis of the preview audio.

**Definitions**

- **Syllables** = vowels (a e ı i o ö u ü â î û). Parenthesised ad-libs are excluded. Lines that are only vocables (ah, oh, mhm, ya, okay…) and "Sync by…" credit lines are dropped.
- **Line slot** = time from one lyric line's start to the next line's start. It includes the breath or rest after the line, which is how a writer thinks in "syllables per 2 bars". Slots longer than 2× the song's median slot (or >10 s) are instrumental gaps and are left out of the density figures.
- **Hook lines** = lines sung ≥2 times in the song. **Verse lines** = lines sung once. A **chorus block** = ≥2 hook lines in a row. **Opens with hook** = the first sung line comes back later in the song.
- **First vocal** = first real lyric line (vocables excluded).
- **Syllables per beat** = syllables/s × 60 / songbpm BPM.
- **Folded BPM** = BPM doubled or halved into 70–139. This puts a song reported at 180 and one at 90 on the same footing. Our draft stays at 122.
- **Pulse flag** (from the preview): if the strongest periodicity is at half the BPM, the song is flagged **HT accent**: the big hits (kick/snare) land every second beat, as in a half-time groove. *Calibration:* our own draft render, measured the same way, gives 123 BPM with its strongest period at 61. So the method recognises our half-time groove.

**Caveats**

- lrclib is crowd-synced. Line starts are good to about ±0.5 s. Many files also carry word-level timing, but it is machine-aligned and implausible (e.g. 13 syllables in 1.4 s at 94 BPM), so I did not use it.
- songbpm's mode label is binary major/minor. It cannot see makam colour, and relative major/minor swaps are common: preview chroma agrees exactly on 22/49 and on the relative key for 4 more.
- Previews are 30 s, often the chorus. The pulse flag describes that section only.
- Repetition-based hook detection treats a repeated verse couplet as "hook". Densities are medians, so a few mislabelled lines do not move them much.

---

## 1. Headline: Top 50 vs. our draft

Our draft numbers are measured from `zamanlama_orijinal.json` with the same line-slot method. "Melodic" = the 35 songs that average under 3.5 syllables/s, i.e. sung pop/arabesk, not rap. "HT comparables" = the seven melodic songs at 110–131 BPM with a half-time accent: AYRILIYORUZ, Umrumdışı, Döndüm, Toz Pembe, UYUYAMADIN DİMİ?, VEDA BUSESİ, Oldu Olanlar.

| Feature | Top 50: median (IQR) | Draft | Verdict |
|---|---|---|---|
| Length | **3:05** (2:42–3:33). Stream-weighted 3:06. Top 10: 3:11. BLOK3: 2:41 | 2:53 | Fine (19/50 are shorter) |
| Reported BPM | **116** (100–129) | 122 | Fine |
| Folded BPM | Two clusters: **85–100** (20 songs, 40% of streams) and **110–132** (23 songs, 47% of streams). Only one song in 101–109 | 122 | Inside the bigger cluster |
| Half-time accent at 110–132 BPM | **8/50 songs, 16% of streams**, incl. #2 AYRILIYORUZ (120, pulse 60) and #7 Umrumdışı (116, pulse 58) | 122, pulse 61 | **On-trend** |
| Minor mode | **40/50** (85% of streams). Preview chroma: 37/49 | D minor + Hicaz | On-trend |
| First vocal | **0:17** (0:10–0:22). Only 6/47 start singing within 3 s | **0:00** | Early outlier |
| Opens with the hook | **22/47** (47%), usually after a 10–20 s intro | yes, at 0:00 | Content on-trend, timing early |
| First chorus block | **0:32** (0:16–0:45). Top 10: **0:16**. HT comparables: 0:29 | **0:39** | Late (17/47 hits are later) |
| Title first sung | 0:55 (0:22–1:18). Title is in the lyrics in 41/47 | 0:51 | Fine |
| Lines containing the title | 4 (2–5). Chorus blocks: 2 (2–3) | 5 title lines | Fine |
| Vocal coverage | **77%** (72–82%). Only 4/47 reach ≥90% | **91%** | Too wall-to-wall |
| Longest instrumental gap | 9 s (0–17 s) | 16 s (8-bar drop) | Upper quartile |
| Tail after last vocal | 9.5 s (5–20 s) | 8 s | Fine |
| **Hook density** | Melodic **2.33 syl/s** (2.05–2.62). HT comparables **2.04** | **2.75 syl/s** | **Too dense** (only 6/35 melodic hooks are denser) |
| Hook syllables per beat (reported BPM) | Melodic 1.30 (1.00–1.49). HT comparables **1.07** (0.89–1.60) | **1.35** at 122 | Too dense for a half-time song |
| Hook syllables per line | Melodic 11 (9–12). HT comparables **9** | **11 on every chorus line** | Trim and vary |
| Verse density | Melodic 2.32 syl/s (2.03–3.35); 9.5 syl/line | 2.56 syl/s; 10 syl/line | Fine |
| Hook vs. verse | Hook is slower than the verse in **28/43** songs. Median ratio 0.94 (melodic 0.98, rap 0.80) | Hook 7% **denser** than verse | Inverted |
| Hook lines under 1.5 syl/s (long held notes) | 10% of melodic hook lines (5% under 1.2) | 9% of syllables ≥1 beat; "var" held 1.08 s at chorus ends | Fine |

**Bottom line: 122 BPM half-time is not off-trend.** The groove, key and length all match the chart. The problems are in the vocal layout. The song starts singing too early, the full chorus arrives late, the hook is denser than both the hits' hooks and our own verse, and there is too little air.

---

## 2. Tempo, key and length: all 50 songs

**Flags.** *HT accent (~x)* = strongest periodicity at half the BPM (half-time feel). *8th/hat pulse* = strongest periodicity at double the BPM (hats or 8ths dominate; the felt beat is still the BPM). *3:2/4:3 peak* = strongest periodicity is not an octave of the BPM (triplet or swing feel, or an unreliable estimate). *felt x or y?* = songbpm reports ≥140 or <80, so it may be counting in double or half time. For all 49 songs with a preview, the songbpm BPM (or its half or double) appears among our top-3 periodicities or matches librosa's estimate. No song had a plainly wrong BPM.

| # | Artist – Title | Length | BPM (songbpm) | Key | Preview AC peaks | Flag | Folded BPM |
|---|---|---|---|---|---|---|---|
| 1 | Ahiyan – Kralın Kızı | 3:17 | 89 | Fm | 178/89/59 | 8th/hat pulse (~178) | 89 |
| 2 | Zeki Arkun – AYRILIYORUZ | 3:54 | 120 | Em | 60/120/80 | HT accent (~60) | 120 |
| 3 | BLOK3 – Sebebi Yar | 3:06 | 94 | D♯m | 94/185/63 | clear | 94 |
| 4 | BLOK3 – Kırgınım | 2:41 | 100 | C♯m | 99/67/50 | clear | 100 |
| 5 | BLOK3 – Kayıp Kalp | 2:33 | 117 | A♯m | 118/58/78 | clear | 117 |
| 6 | BLOK3 – Çok Güzel Gülüyorsun | 4:01 | 115 | Dm | 115/57/77 | clear | 115 |
| 7 | Mabel Matiz – Umrumdışı | 3:38 | 116 | Bm | 58/118/77 | HT accent (~58) | 116 |
| 8 | Motive – YIN YANG | 3:01 | 130 | A♯m | 129/65/86 | clear | 130 |
| 9 | manifest – TRALALA | 3:16 | 125 | A♯m | 167/83/72 | 3:2/4:3 peak (167) | 125 |
| 10 | Lvbel C5 – SALDIR SALDIR | 2:34 | 121 | Bm | n/a (no preview) | – | 121 |
| 11 | BLOK3 – KUSURA BAKMA | 2:38 | 100 | Dm | 99/50/199 | clear | 100 |
| 12 | Emir Can İğrek – Geçmiş Geçmişte | 2:57 | 126 | Am | 85/126/50 | 3:2/4:3 peak (85) | 126 |
| 13 | BEGE – Medcezir | 2:52 | 91 | Am | 185/61/91 | 8th/hat pulse (~185) | 91 |
| 14 | Bora Duran – Döndüm | 3:26 | 131 | Bm | 65/132/88 | HT accent (~65) | 131 |
| 15 | Ahiyan – Karaca | 3:17 | 120 | A♯m | 120/60/81 | clear | 120 |
| 16 | Yung Ouzo – en baba rüzgarda yanar ateş (GODBLESS) | 2:28 | 84 | Bm | 167/85/56 | 8th/hat pulse (~167) | 84 |
| 17 | İzel – Işıklı Yol | 4:25 | 82 | Am | 82/110/65 | clear | 82 |
| 18 | Murat Boz – Gün Ağardı | 4:39 | 100 | Gm | 132/66/99 | 3:2/4:3 peak (132) | 100 |
| 19 | Candan Erçetin – Gamsız Hayat | 3:52 | 180 | F♯m | 91/178/60 | HT accent (~91); felt 90 or 180? | 90 |
| 20 | manifest – Hileli | 3:22 | 114 | Fm | 115/76/57 | clear | 114 |
| 21 | Motive – Yüce Aşk | 2:47 | 162 | C♯m | 162/81/108 | felt 81 or 162? | 81 |
| 22 | AURA – 2036 | 2:11 | 93 | Am | 185/92/62 | 8th/hat pulse (~185) | 93 |
| 23 | Başar Keklik – Gonca Mualla | 3:48 | 120 | Dm | 80/120/60 | 3:2/4:3 peak (80) | 120 |
| 24 | Ebru Gündeş – Beyaz | 4:31 | 174 | Gm | 88/172/58 | HT accent (~88); felt 87 or 174? | 87 |
| 25 | Aykut Aksöz – Yüreğime mi Sorsam? | 2:44 | 146 | A♯m | 148/73/98 | felt 73 or 146? | 73 |
| 26 | Wegh – Geri Ver | 2:49 | 170 | G♯m | 172/85/57 | felt 85 or 170? | 85 |
| 27 | manifest – Toz Pembe | 2:41 | 130 | D | 65/129/86 | HT accent (~65) | 130 |
| 28 | KAVAK – PIONEER | 1:53 | 120 | D | 81/98/60 | 3:2/4:3 peak (81) | 120 |
| 29 | BLOK3 – Değiştiremezsin Yazılmışsa | 2:35 | 100 | Em | 199/99/50 | 8th/hat pulse (~199) | 100 |
| 30 | Ati242 – Maraton | 3:34 | 100 | Am | 50/99/66 | HT accent (~50) | 100 |
| 31 | Dedublüman – Acı Bal - Dedub Sessions II | 3:20 | 95 | D | 94/63/126 | clear | 95 |
| 32 | Eypio – Ömrüm | 2:55 | 77 | F♯ | 77/152/51 | felt 77 or 154? | 77 |
| 33 | Eypio – Şahidim | 3:02 | 86 | F♯m | 172/86/57 | 8th/hat pulse (~172) | 86 |
| 34 | manifest – Daha İyi | 3:19 | 98 | Am | 65/98/199 | 3:2/4:3 peak (65) | 98 |
| 35 | Bengü – Saygımdan | 4:31 | 128 | Fm | 129/64/85 | clear | 128 |
| 36 | Yalın – Son Aşkım - Remastered | 4:52 | 176 | Am | 59/118/88 | 3:2/4:3 peak (59); felt 88 or 176? | 88 |
| 37 | Onur Atmaca – Oy Dedim | 3:30 | 118 | F♯ | 118/78/59 | clear | 118 |
| 38 | Ati242 – TAMPONTAMPONA | 3:17 | 100 | C♯ | 50/99/66 | HT accent (~50) | 100 |
| 39 | BLOK3 – napıyosun mesela ? | 3:05 | 92 | Gm | 92/185/62 | clear | 92 |
| 40 | Zeki Arkun – KISKANÇ | 2:33 | 107 | D | 108/53/72 | clear | 107 |
| 41 | Ahiyan – Rüya Gibiydin | 3:00 | 87 | A♯m | 88/172/58 | clear | 87 |
| 42 | Ebru Yaşar – Bu Bir Vedaymış | 2:42 | 154 | Fm | 152/77/51 | felt 77 or 154? | 77 |
| 43 | Poizi – UYUYAMADIN DİMİ? | 2:39 | 129 | A | 65/129/86 | HT accent (~65) | 129 |
| 44 | Motive – Akila | 2:48 | 117 | Em | 118/78/59 | clear | 117 |
| 45 | Zeki Arkun – VEDA BUSESİ | 3:24 | 112 | A♯ | 56/75/112 | HT accent (~56) | 112 |
| 46 | Era7capone – PAPİLO | 2:33 | 132 | C♯ | 65/132/88 | HT accent (~65) | 132 |
| 47 | UZI – Aklın Hep Bende | 3:16 | 130 | A♯m | 129/65/86 | clear | 130 |
| 48 | Poizi – Başımda Belalar | 2:51 | 116 | A♯m | 157/118/78 | 3:2/4:3 peak (157) | 116 |
| 49 | Sagopa Kajmer – Oldu Olanlar - Sago K 2022 Remix | 4:16 | 110 | Bm | 55/110/74 | HT accent (~55) | 110 |
| 50 | Burcu Güneş – Aşkın Beni Baştan Yazar - A.B.B.Y. | 4:24 | 100 | G♯m | 50/199/66 | HT accent (~50) | 100 |

**Ambiguous half/double-time cases.**
- Reported 146–180: Gamsız Hayat, Beyaz, Son Aşkım, Geri Ver, Yüce Aşk, Bu Bir Vedaymış, Yüreğime mi Sorsam?. For Gamsız Hayat (pulse 91), Beyaz (88) and Son Aşkım (88/118), the audio points to ~90 felt. The others are genuinely 73–85 vs. 146–170 ambiguous; the trap hats sit at the high number.
- 3:2/4:3 peaks: TRALALA, Geçmiş Geçmişte, Gün Ağardı, Gonca Mualla, PIONEER, Daha İyi, Başımda Belalar. Outside the Top 50: Sana Rağmen (152 vs. 101) and Çakal's Diyardan Diyara (105 vs. 140). Treat these BPMs as ±1 tempo octave or as triplet feel.

---

## 3. Distributions

**Tempo (folded to 70–139, n = 50)**

| Folded BPM | Songs | Share of Top-50 streams | Examples |
|---|---|---|---|
| 70–79 | 3 | 5% | Ömrüm, Yüreğime mi Sorsam?, Bu Bir Vedaymış |
| 80–89 | 9 | 18% | Kralın Kızı (#1), Rüya Gibiydin, Beyaz, Geri Ver, Şahidim |
| 90–99 | 7 | 14% | Sebebi Yar (#3), napıyosun mesela ?, Gamsız Hayat, Acı Bal |
| 100–109 | 8 | 15% | Kırgınım (#4), KUSURA BAKMA (#11), Değiştiremezsin, Maraton |
| 110–119 | 9 | 18% | Kayıp Kalp (#5), Çok Güzel Gülüyorsun (#6), Umrumdışı (#7), Hileli, VEDA BUSESİ |
| **120–129** | **9** | **20%** | AYRILIYORUZ (#2), Karaca, SALDIR SALDIR (#10), Gonca Mualla, UYUYAMADIN DİMİ? |
| 130–139 | 5 | 10% | YIN YANG (#8), Döndüm (#14), Toz Pembe, PAPİLO |

- **Reported BPM:** median 116, IQR 100–129. **Folded BPM:** median 100, IQR 90–120.
- The 100–109 row is almost all songs at exactly 100. Only KISKANÇ (107) sits between 101 and 109, so in practice the chart has two clusters: 85–100 and 110–132.
- The 110–132 cluster is the larger one, and our draft is in it.

**Mode and key**
- **Mode:** 40/50 minor by songbpm, which is 85% of streams. Preview chroma independently finds 37/49 minor.
- **Keys:** spread out. The most common tonics are B♭/A♯ (9), A (8), D (7) and B (5). D minor appears 3 times: Çok Güzel Gülüyorsun, KUSURA BAKMA, Gonca Mualla.
- **Harmonic-minor or "Hicaz-on-V" colour** (raised 7th stronger than the flat 7th in the chroma) shows up in 8 of 39 minor songs: Gün Ağardı, Gamsız Hayat, Hileli, Yüce Aşk, Maraton, Daha İyi, Oldu Olanlar, Aşkın Beni Baştan Yazar. This is indicative only (30-s clips, crude index). Our D minor with Hicaz on A is the same family.

**Length**
- Median 3:05, IQR 2:42–3:33, mean 3:14. Stream-weighted median 3:06.
- 22/50 are ≤3:00 and 33/50 are ≤3:20.
- Rap and street-pop run short: BLOK3 median 2:41, Çakal 2:16–2:36. The long tail (4:16–4:52) is legacy and pop-diva catalogue.

**Structure (n = 47 with synced lyrics)**
- **First vocal:** median 0:17 (0:10–0:22). 10/47 start by 0:10 and 29/47 by 0:20.
- **First chorus block:** median 0:32 (0:16–0:45). 16/47 arrive by 0:20, 23/47 by 0:30 and 30/47 by 0:40.
- **First chorus after the first verse:** in hook-first songs the chorus returns at a median of 1:14. In songs that start with a verse, the first chorus comes at 0:44 (0:34–0:57).
- **Hook occurrences:** lines containing the title, median 4 (2–5). Most-repeated line, median 4 times. Chorus blocks, median 2 (2–3).

**Vocal density**

| | Hook syl/s | Verse syl/s | Hook syl/line | Verse syl/line | Line slot | Hook syl/beat |
|---|---|---|---|---|---|---|
| All 47 | 2.54 (2.16–3.03) | 2.89 (2.23–4.61) | 11 | 11 | 4.1 s | 1.34 |
| Melodic 35 | **2.33** (2.05–2.62) | **2.32** (2.03–3.35) | 11 | 9.5 | 4.2 s ≈ **2 bars** | 1.30 |
| Rap-dense 12 | 3.76 (3.05–4.58) | 5.04 (4.68–5.45) | 10 | 12 | 2.4 s ≈ 1 bar | 2.15 |
| HT comparables 7 | **2.04** | 2.3 | **9** | 9.5 | ≈2 bars at 110–131 | **1.07** |
| **Draft** | **2.75** | 2.56 | **11** | 10 | 3.93 s = 2 bars | **1.35** |

- **Melodic hits write in 2-bar lines** (median slot 1.99 bars at folded tempo) with about 11 syllables. Rap writes in 1-bar lines.
- **The hook is usually the calmer part:** it is slower than the verse in 28/43 songs. In rap songs the hook runs at about 80% of the verse rate.

---

## 4. Structure and density: every song

The 1st chorus block is at 0:00–0:25 when the song opens with its hook. Hook syl/beat uses the reported BPM, so for songs reported at 146–180 it is half the felt value.

| # | Title | 1st vocal | 1st chorus block | Title first sung | Title lines | Chorus blocks | Opens w/ hook | Vocal cover | Hook syl/s | Verse syl/s | Hook syl/line | Verse syl/line | Hook syl/beat |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Kralın Kızı | 0:22 | 0:22 | 1:37 | 1 | 3 | yes | 68% | 2.3 | 3.5 | 14.0 | 12.0 | 1.54 |
| 2 | AYRILIYORUZ | 0:16 | 0:16 | 1:04 | 3 | 5 | yes | 75% | 1.9 | 2.2 | 9.0 | 9.0 | 0.93 |
| 3 | Sebebi Yar | 0:10 | 0:10 | 0:31 | 3 | 2 | yes | 80% | 2.1 | 2.1 | 10.5 | 11.5 | 1.32 |
| 4 | Kırgınım | 0:24 | 0:24 | 1:26 | 2 | 3 | yes | 84% | 2.2 | 2.2 | 11.0 | 10.0 | 1.30 |
| 5 | Kayıp Kalp | 0:17 | 0:49 | 1:02 | 4 | 2 | no | 87% | 2.5 | 2.7 | 11.0 | 11.0 | 1.30 |
| 6 | Çok Güzel Gülüyorsun | 0:36 | 0:36 | 0:49 | 6 | 3 | yes | 76% | 2.6 | 3.5 | 11.0 | 14.0 | 1.34 |
| 7 | Umrumdışı | 0:00 | 0:00 | not in lyrics | 0 | 2 | yes | 90% | 3.1 | 2.3 | 12.0 | 9.5 | 1.60 |
| 8 | YIN YANG | 0:15 | 0:15 | not in lyrics | 0 | 3 | yes | 79% | 2.6 | 6.1 | 16.0 | 23.0 | 1.18 |
| 9 | TRALALA | 0:01 | 0:01 | 0:01 | 7 | 7 | yes | 95% | 3.0 | 5.0 | 10.0 | 11.0 | 1.46 |
| 10 | SALDIR SALDIR | no synced LRC | – | – | – | – | – | – | – | – | – | – | – |
| 11 | KUSURA BAKMA | 0:10 | 0:10 | 0:13 | 4 | 2 | yes | 78% | 2.5 | 2.5 | 12.0 | 13.0 | 1.49 |
| 12 | Geçmiş Geçmişte | 0:18 | 0:33 | 0:49 | 4 | 2 | no | 74% | 1.9 | 2.9 | 7.0 | 8.0 | 0.88 |
| 13 | Medcezir | no synced LRC | – | – | – | – | – | – | – | – | – | – | – |
| 14 | Döndüm | 0:17 | 0:46 | 1:13 | 12 | 2 | no | 73% | 1.9 | 2.0 | 8.0 | 7.5 | 0.89 |
| 15 | Karaca | 0:16 | 0:48 | not in lyrics | 0 | 2 | no | 80% | 4.9 | 5.7 | 13.0 | 12.0 | 2.44 |
| 16 | en baba rüzgarda yanar ateş (GODBLESS) | 0:11 | 0:56 | 1:00 | 4 | 2 | no | 76% | 3.1 | 5.1 | 9.0 | 14.0 | 2.19 |
| 17 | Işıklı Yol | 0:35 | 0:35 | 1:21 | 4 | 1 | yes | 79% | 1.9 | – | 11.0 | – | 1.38 |
| 18 | Gün Ağardı | 0:22 | 0:22 | 0:22 | 2 | 1 | yes | 82% | 1.4 | – | 7.0 | – | 0.82 |
| 19 | Gamsız Hayat | 0:21 | 0:42 | 1:04 | 10 | 2 | no | 72% | 2.4 | 1.9 | 8.0 | 10.0 | 0.79 |
| 20 | Hileli | 0:20 | 0:38 | 0:43 | 8 | 3 | no | 75% | 3.1 | 3.3 | 14.0 | 11.5 | 1.65 |
| 21 | Yüce Aşk | 0:02 | 0:02 | 0:02 | 8 | 4 | yes | 97% | 2.7 | 4.8 | 10.0 | 15.0 | 1.01 |
| 22 | 2036 | 0:11 | 0:32 | 1:03 | 1 | 2 | no | 67% | 2.8 | 2.8 | 14.0 | 9.0 | 1.81 |
| 23 | Gonca Mualla | 0:34 | 0:42 | 0:42 | 10 | 3 | no | 70% | 2.3 | 2.3 | 9.0 | 9.0 | 1.17 |
| 24 | Beyaz | 0:44 | 0:44 | 1:45 | 5 | 2 | yes | 73% | 2.3 | 1.3 | 13.0 | 7.0 | 0.80 |
| 25 | Yüreğime mi Sorsam? | 0:33 | 0:59 | 1:18 | 4 | 2 | no | 68% | 3.0 | 2.3 | 10.0 | 8.0 | 1.24 |
| 26 | Geri Ver | 0:22 | 0:22 | 0:28 | 8 | 5 | yes | 80% | 3.8 | 4.6 | 22.0 | 15.0 | 1.33 |
| 27 | Toz Pembe | 0:07 | 0:29 | 0:29 | 4 | 2 | no | 87% | 2.0 | 3.6 | 8.5 | 8.0 | 0.94 |
| 28 | PIONEER | 0:00 | 0:10 | not in lyrics | 0 | 1 | no | 80% | 6.0 | 5.9 | 10.0 | 11.0 | 2.98 |
| 29 | Değiştiremezsin Yazılmışsa | 0:20 | 0:20 | 0:20 | 3 | 2 | yes | 78% | 2.0 | 1.7 | 9.0 | 9.0 | 1.20 |
| 30 | Maraton | 0:39 | 1:17 | 1:22 | 3 | 2 | no | 62% | 3.9 | 5.0 | 16.0 | 12.0 | 2.33 |
| 31 | Acı Bal - Dedub Sessions II | 0:23 | 0:58 | not in lyrics | 0 | 2 | no | 70% | 2.8 | 1.0 | 14.0 | 4.0 | 1.76 |
| 32 | Ömrüm | 0:19 | 0:44 | 2:26 | 2 | 2 | no | 71% | 2.7 | 2.4 | 8.0 | 8.0 | 2.07 |
| 33 | Şahidim | 0:22 | 1:07 | 0:22 | 3 | 1 | no | 64% | 2.5 | 1.5 | 14.0 | 7.0 | 1.71 |
| 34 | Daha İyi | 0:11 | 0:11 | 0:16 | 20 | 4 | yes | 90% | 2.9 | 3.9 | 7.0 | 13.5 | 1.80 |
| 35 | Saygımdan | 0:34 | 0:49 | 1:26 | 2 | 3 | no | 72% | 2.2 | 2.3 | 16.5 | 16.5 | 1.04 |
| 36 | Son Aşkım - Remastered | 0:12 | 0:34 | 1:25 | 5 | 2 | no | 85% | 2.0 | 1.7 | 14.0 | 8.5 | 0.67 |
| 37 | Oy Dedim | no synced LRC | – | – | – | – | – | – | – | – | – | – | – |
| 38 | TAMPONTAMPONA | 0:20 | 1:17 | 1:17 | 4 | 2 | no | 79% | 4.5 | 5.4 | 11.0 | 13.0 | 2.69 |
| 39 | napıyosun mesela ? | 0:22 | 0:22 | 0:22 | 5 | 2 | yes | 67% | 2.3 | 3.4 | 10.0 | 13.0 | 1.50 |
| 40 | KISKANÇ | 0:01 | 1:00 | 1:00 | 8 | 2 | no | 86% | 3.8 | 3.5 | 9.0 | 11.0 | 2.11 |
| 41 | Rüya Gibiydin | 0:12 | 0:12 | 0:12 | 3 | 3 | yes | 74% | 2.1 | 2.6 | 11.0 | 8.0 | 1.48 |
| 42 | Bu Bir Vedaymış | 0:07 | 0:07 | 0:45 | 2 | 3 | yes | 90% | 2.6 | 2.1 | 12.5 | 11.0 | 1.00 |
| 43 | UYUYAMADIN DİMİ? | 0:01 | 0:01 | 0:06 | 5 | 3 | yes | 80% | 2.6 | 3.4 | 12.0 | 13.5 | 1.22 |
| 44 | Akila | 0:08 | 0:50 | 0:50 | 4 | 2 | no | 93% | 2.4 | 5.4 | 10.0 | 12.0 | 1.24 |
| 45 | VEDA BUSESİ | 0:26 | 0:43 | 0:59 | 5 | 2 | no | 73% | 2.2 | 1.9 | 9.0 | 9.5 | 1.15 |
| 46 | PAPİLO | 0:12 | 0:29 | not in lyrics | 0 | 3 | no | 73% | 5.2 | 4.6 | 10.0 | 9.0 | 2.39 |
| 47 | Aklın Hep Bende | 0:15 | 0:18 | 0:18 | 12 | 6 | no | 83% | 3.4 | 4.7 | 7.0 | 9.0 | 1.58 |
| 48 | Başımda Belalar | 0:17 | 0:17 | 0:55 | 4 | 1 | yes | 77% | 2.6 | – | 11.0 | – | 1.36 |
| 49 | Oldu Olanlar - Sago K 2022 Remix | 0:26 | 0:39 | 2:05 | 4 | 2 | no | 56% | 2.0 | 3.4 | 9.0 | 9.5 | 1.07 |
| 50 | Aşkın Beni Baştan Yazar - A.B.B.Y. | 0:10 | 0:10 | 1:22 | 4 | 3 | yes | 69% | 2.3 | – | 12.0 | – | 1.40 |

---

## 5. Focus artists

| Artist – Title (rank) | Length | BPM | Key | Pulse flag | 1st vocal | 1st chorus | Title first | Title lines | Hook syl/s | Verse syl/s | Syl/line hook / verse | Hook syl/beat |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BLOK3 – Sebebi Yar (#3) | 3:06 | 94 | D♯m | clear | 0:10 | 0:10 | 0:31 | 3 | 2.1 | 2.1 | 10.5 / 11.5 | 1.32 |
| BLOK3 – Kırgınım (#4) | 2:41 | 100 | C♯m | clear | 0:24 | 0:24 | 1:26 | 2 | 2.2 | 2.2 | 11.0 / 10.0 | 1.30 |
| BLOK3 – Kayıp Kalp (#5) | 2:33 | 117 | A♯m | clear | 0:17 | 0:49 | 1:02 | 4 | 2.5 | 2.7 | 11.0 / 11.0 | 1.30 |
| BLOK3 – Çok Güzel Gülüyorsun (#6) | 4:01 | 115 | Dm | clear | 0:36 | 0:36 | 0:49 | 6 | 2.6 | 3.5 | 11.0 / 14.0 | 1.34 |
| BLOK3 – KUSURA BAKMA (#11) | 2:38 | 100 | Dm | clear | 0:10 | 0:10 | 0:13 | 4 | 2.5 | 2.5 | 12.0 / 13.0 | 1.49 |
| BLOK3 – Değiştiremezsin Yazılmışsa (#29) | 2:35 | 100 | Em | 8th/hat pulse (~199) | 0:20 | 0:20 | 0:20 | 3 | 2.0 | 1.7 | 9.0 / 9.0 | 1.20 |
| BLOK3 – napıyosun mesela ? (#39) | 3:05 | 92 | Gm | clear | 0:22 | 0:22 | 0:22 | 5 | 2.3 | 3.4 | 10.0 / 13.0 | 1.50 |
| Ahiyan – Kralın Kızı (#1) | 3:17 | 89 | Fm | 8th/hat pulse (~178) | 0:22 | 0:22 | 1:37 | 1 | 2.3 | 3.5 | 14.0 / 12.0 | 1.54 |
| Ahiyan – Karaca (#15) | 3:17 | 120 | A♯m | clear | 0:16 | 0:48 | not in lyrics | 0 | 4.9 | 5.7 | 13.0 / 12.0 | 2.44 |
| Ahiyan – Rüya Gibiydin (#41) | 3:00 | 87 | A♯m | clear | 0:12 | 0:12 | 0:12 | 3 | 2.1 | 2.6 | 11.0 / 8.0 | 1.48 |
| Zeki Arkun – AYRILIYORUZ (#2) | 3:54 | 120 | Em | HT accent (~60) | 0:16 | 0:16 | 1:04 | 3 | 1.9 | 2.2 | 9.0 / 9.0 | 0.93 |
| Zeki Arkun – KISKANÇ (#40) | 2:33 | 107 | D | clear | 0:01 | 1:00 | 1:00 | 8 | 3.8 | 3.5 | 9.0 / 11.0 | 2.11 |
| Zeki Arkun – VEDA BUSESİ (#45) | 3:24 | 112 | A♯ | HT accent (~56) | 0:26 | 0:43 | 0:59 | 5 | 2.2 | 1.9 | 9.0 / 9.5 | 1.15 |
| Eypio – Ömrüm (#32) | 2:55 | 77 | F♯ | felt 77 or 154? | 0:19 | 0:44 | 2:26 | 2 | 2.7 | 2.4 | 8.0 / 8.0 | 2.07 |
| Eypio – Şahidim (#33) | 3:02 | 86 | F♯m | 8th/hat pulse (~172) | 0:22 | 1:07 | 0:22 | 3 | 2.5 | 1.5 | 14.0 / 7.0 | 1.71 |
| Eypio – Sana Rağmen (#60) | 3:30 | 152 | D♯m | 3:2/4:3 peak (101); felt 76 or 152? | 0:19 | 0:57 | 0:22 | 6 | 2.0 | 1.7 | 9.5 / 7.5 | 0.80 |
| Poizi – UYUYAMADIN DİMİ? (#43) | 2:39 | 129 | A | HT accent (~65) | 0:01 | 0:01 | 0:06 | 5 | 2.6 | 3.4 | 12.0 / 13.5 | 1.22 |
| Poizi – Başımda Belalar (#48) | 2:51 | 116 | A♯m | 3:2/4:3 peak (157) | 0:17 | 0:17 | 0:55 | 4 | 2.6 | – | 11.0 / – | 1.36 |
| Wegh – Geri Ver (#26) | 2:49 | 170 | G♯m | felt 85 or 170? | 0:22 | 0:22 | 0:28 | 8 | 3.8 | 4.6 | 22.0 / 15.0 | 1.33 |
| Wegh – ÖMERHAYYAM (#58) | 2:19 | 90 | D | 3:2/4:3 peak (60) | 0:02 | 0:50 | 0:42 | 1 | 4.7 | 5.4 | 15.0 / 14.0 | 3.16 |
| Bora Duran – Döndüm (#14) | 3:26 | 131 | Bm | HT accent (~65) | 0:17 | 0:46 | 1:13 | 12 | 1.9 | 2.0 | 8.0 / 7.5 | 0.89 |
| Aykut Aksöz – Yüreğime mi Sorsam? (#25) | 2:44 | 146 | A♯m | felt 73 or 146? | 0:33 | 0:59 | 1:18 | 4 | 3.0 | 2.3 | 10.0 / 8.0 | 1.24 |
| Motive – YIN YANG (#8) | 3:01 | 130 | A♯m | clear | 0:15 | 0:15 | not in lyrics | 0 | 2.6 | 6.1 | 16.0 / 23.0 | 1.18 |
| Motive – Yüce Aşk (#21) | 2:47 | 162 | C♯m | felt 81 or 162? | 0:02 | 0:02 | 0:02 | 8 | 2.7 | 4.8 | 10.0 / 15.0 | 1.01 |
| Motive – Akila (#44) | 2:48 | 117 | Em | clear | 0:08 | 0:50 | 0:50 | 4 | 2.4 | 5.4 | 10.0 / 12.0 | 1.24 |
| cakal – İmdat (past #1–#7) | 2:16 | 134 | Em | HT accent (~67) | 0:14 | 0:29 | 0:29 | 8 | 4.7 | 5.7 | 9.0 / 11.0 | 2.12 |
| cakal – Mahvettim (past #1–#7) | 2:36 | 141 | Am | HT accent (~71); felt 70 or 141? | 0:13 | 0:54 | 0:54 | 4 | 3.3 | 3.6 | 6.0 / 7.0 | 1.39 |
| cakal – Lütfen (past #1–#7) | 2:28 | 125 | D♯m | HT accent (~62) | 0:00 | 0:00 | 0:46 | 14 | 4.0 | 5.4 | 8.0 / 11.0 | 1.91 |
| cakal – Diyardan Diyara (past #1–#7) | 2:30 | 105 | Em | HT accent (~53) | 0:01 | 0:01 | 0:01 | 8 | 3.0 | 4.7 | 6.0 / 12.0 | 1.73 |
| cakal – Aşk Olsun (past #1–#7) | 2:21 | 124 | C♯m | clear | 0:09 | 0:09 | 0:15 | 5 | 3.9 | 5.3 | 7.0 / 10.0 | 1.90 |

**BLOK3 (7 songs, #3–#39)**
- **Tempo and key:** 92–117 BPM, all minor, straight feel (no HT accent).
- **Openings:** five of seven open with the hook after a short intro (first vocal 0:10–0:24).
- **Density:** hooks 2.0–2.6 syl/s, about the same as the verses, with ~11 syllables per 2-bar line. These are the textbook melodic numbers.
- **Length:** 2:33–4:01, median 2:41.

**Ahiyan**
- **Kralın Kızı (#1)** is 89 BPM with an 8th-note pulse and opens with the hook at 0:22. The title is sung only once, at 1:37: the hook is a different line.
- **Karaca** is rap-dense (4.9–5.7 syl/s). **Rüya Gibiydin** is 87 BPM and opens with the hook at 0:12.

**Zeki Arkun**
- **AYRILIYORUZ (#2) is the closest template to our draft:**
  - 120 BPM with a half-time accent (60), E minor.
  - First vocal 0:16 and it opens with the hook.
  - Hook 1.9 syl/s = 0.93 syllables per beat, 9 syllables per line.
  - Five chorus blocks; 75% vocal coverage; 3:54 long.
- **VEDA BUSESİ** is the same pattern: 112 BPM / 56 pulse, hook 2.2 syl/s.
- **KISKANÇ** is a 107 BPM rap-sung song that starts talking at 0:01.

**Çakal (past #1–#7)**
- **Tempo and length:** 124–141 BPM, mostly with half-time accents (pulse 53–71). Very short: 2:16–2:36.
- **Lines:** 1-bar lines (slot ≈1.9 s) with 6–9 syllables. Hooks run 3.0–4.7 syl/s.
- **Openings:** three of five start singing within 9 s.
- He is the "fast half-time" model. Our ballad should not copy his density.

**Others**
- **Bora Duran, Döndüm (#14):** 131 BPM with a half-time accent, hook 1.9 syl/s with 8 syllables per line. The title is repeated 12 times.
- **Eypio:**
  - Ömrüm and Şahidim are slow (77/86 BPM, possibly felt double).
  - Both reach the chorus late (0:44 and 1:07).
  - Şahidim's hook lines are long (14 syllables) and its verses sparse (1.5 syl/s).
- **Wegh, Geri Ver:** 170 or 85 BPM, rap-sung, 22-syllable hook lines.
- **Motive:** YIN YANG and Akila have a sung hook (2.4–2.6 syl/s) over rap verses (5.4–6.1 syl/s). This is the clearest hook-slower-than-verse contrast in the set.
- **Poizi:** UYUYAMADIN DİMİ? is 129 BPM with a half-time accent and starts on the hook at 0:01. Başımda Belalar is 116 BPM.
- **Aykut Aksöz, Yüreğime mi Sorsam? (#25, peak #1):** 146 (or 73) BPM. First vocal 0:33, first chorus 0:59. It reached #1 despite a slow opening.

---

## 6. Implications for our single

1. **Tempo and feel: keep 122 BPM half-time.**
   - It sits in the larger tempo cluster (110–132 folded: 23 songs, 47% of Top-50 streams).
   - It matches the groove of 8 current Top-50 songs, including #2 AYRILIYORUZ (120/60) and #7 Umrumdışı (116/58). The seven HT comparables have a median tempo of 120.
   - Moving to 120 makes no measurable difference, so it is not worth re-rendering.
   - The only real alternative is the BLOK3/Ahiyan lane: straight 89–100 BPM. Avoid 101–109, where only one chart song sits.
2. **Length: keep 2:45–3:05.** 2:53 is fine. It is under the median (3:05) and close to BLOK3 and the top-10 range.
3. **First vocal: about 0:08 (4 bars at 122), at most 0:16 (8 bars).**
   - Hits median 0:17. Only 6/47 sing within 3 s.
   - Use a 4-bar saz/strings intro, or one hummed or ad-lib fragment. Avoid the full hook line at 0:00.
4. **First full chorus: by 0:24–0:31.** Today it is 0:39. Hits median 0:32, top 10 0:16, HT comparables 0:29. Two ways to get there:
   - **(a) Hook-first, the BLOK3/AYRILIYORUZ form (22/47 hits).** 4-bar intro, full chorus at **0:08**, verse 1 at 0:24, pre-chorus, chorus 2 at ~1:10.
   - **(b) Keep the current order.** Cut pre-chorus 1 from 8 to 4 bars, so the chorus lands at **0:31**. Or also cut verse 1 to 4 bars, so it lands at 0:24.
5. **Hook density: 8–10 syllables per 2 bars at 122.**
   - That is 2.0–2.5 syl/s, **1.0–1.25 syllables per 122-beat**. HT comparables: 9 syllables per line, 2.04 syl/s, 1.07 per beat.
   - Today every chorus line is 11 syllables (2.75 syl/s, 1.35 per beat). Cut 1–3 syllables from most chorus lines and make the lengths uneven, e.g. 9 / 8 / 10 / 7.
   - Keep the hook **equal to or slower than** the verse, as in 28/43 hits.
   - Do not over-correct into long melismas. Only about 10% of hit hook lines fall under 1.5 syl/s, i.e. fewer than 6 syllables per 2 bars at 122.
6. **Verse density: keep 9–12 syllables per 2 bars** (2.3–3.0 syl/s, 1.15–1.5 per beat). The draft's verses (10 per line, 2.56 syl/s) are on target. A denser, more spoken verse (3.0–3.4 syl/s, 12–13 syllables) is also within the hits' range and would increase the hook/verse contrast.
7. **Leave air: bring vocal coverage from 91% to about 75–82%.** Drop 2–4 lines or turn them into 2-bar instrumental answers (saz riff between chorus halves). Shorten the 8-bar instrumental "drop" to 4 bars in the original version. A 16-s gap is upper-quartile; the hit median is 9 s.
8. **Count bars at 122, not at 61.** The brief says "8–10 syllables per 2 bars", which matches the hits only if the bars are 122-BPM bars (2 bars = 3.93 s). Counted at the 61 feel (2 bars = 7.87 s), the same figure would mean 1.0–1.3 syl/s, half the hit rate. It would sound like a dirge.
9. **Key: keep D minor with Hicaz colour.** 80% of the Top 50 is minor, and harmonic-minor colour is visible in about one in five minor hits.

**Draft vs. target at a glance**

| | Draft now | Target |
|---|---|---|
| BPM / feel | 122, half-time (61) | 122, half-time (keep) |
| Length | 2:53 | 2:45–3:05 |
| First vocal | 0:00 | 0:08 (≤0:16) |
| First full chorus | 0:39 | 0:08 (hook-first) or ≤0:31 |
| Hook syllables per 2 bars at 122 | 11 (fixed) | 8–10, varied |
| Hook syllables per beat | 1.35 | 1.0–1.25 |
| Verse syllables per 2 bars | 10 | 9–12 (up to 13) |
| Vocal coverage | 91% | 75–82% |
| Longest gap | 16 s | ≤9–10 s |

---

## 7. Draft cross-check from the renders

- **Tempo:** `orijinal_tum.wav` measures 123 BPM (librosa), with its strongest periodicity at 61. Chroma finds D minor. This confirms the brief.
- **Vocal layout:**
  - The guide vocal (`vokal_orijinal.pho`, 402 syllables) starts at 0.05 s.
  - Every phrase is exactly 3.93 s (2 bars) apart. The intro phrase is 4 bars long.
  - Median syllable length is 0.23 s. There is one 16-s vocal gap, the drop.
- **The "ağlaya" complaint is a synthesis artefact, not a tempo problem.**
  - In the `.pho` file the word is rendered as the phonemes a–L–a–j–a: the ğ is dropped, the L is velarised, and the first vowel is not lengthened.
  - The final "a" is held 457 ms against 211 ms for the others.
  - So the guide says "a-la-yaaa". The timing file gives "ağ" and "la" equal 0.23-s notes.
  - Natural speech lengthens the vowel before ğ. A longer first note, or a real singer, fixes it. The tempo does not need to change.

---

## 8. Files (outside the repo)

- **Raw downloads:** `/tmp/claude-0/s/914066505133/scratchpad/lyrics_sync/`
  - `lrc/` (lrclib JSON), `songbpm/` (search and song pages), `recco/` (ReccoBeats JSON), `previews/` (30-s Spotify previews), `spotify/` (track pages)
- **Scripts:** `/tmp/claude-0/s/914066505133/scratchpad/akis/scripts/`
  - `songbpm.py`, `lrc.py`, `lrc_an.py`, `audio.py`, `audio_all.py`, `chroma.py`, `agg.py`, `tables.py`
- **Outputs:** `/tmp/claude-0/s/914066505133/scratchpad/akis/`
  - `master.json`, `lrc_metrics.json`, `songbpm.json`, `audio.json`, `chroma.json`
