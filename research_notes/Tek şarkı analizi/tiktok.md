# TikTok: which Turkish songs catch, how they are used, and what that means for our single

Research date: 16 Dec 2026. Scope: TikTok Türkiye in 2026 (with a stale mid-year list), the Nov–Dec 2026 breakouts, 22 songs analysed in depth, our demo measured against them.

Related notes, not repeated here:
- `../Türkiye Top 50 hızlı çıkış stratejisi/virality_mechanics.md`: TikTok reach in TR, the Music Impact Report, sped-up culture worldwide, the May 2026 Soundcharts snapshot.
- `sanatci_vakalari.md`: the Ahiyan "Kralın Kızı" fan pre-release, BLOK3's "VUR" seed, Çakal, Zeki Arkun, Eypio, Poizi.
- `akis_tempo.md`: tempo, first vocal and hook density of the Top 50 and of our draft.
- `soz_zanaati.md`: lyric craft, including the "ağlaya / alaya" problem.

**Which draft this measures.** "Our demo" and "our draft" below mean the v2 draft ("Ağlaya ağlaya dans ediyorum", chorus at 0:39, General MIDI backing). Its successor v3, "Varınca yaz" (`muzik/sarki-01-varinca-yaz/`), was written from these findings:
- Its hook line is "Varınca yaz demiştim / Hâlâ yazmadın": 3 + 2 words, a reproach to "sen", arriving at 0:31.
- Its sampled backing measures 0.64 below 90 Hz and 0.17 at 90–300 Hz on the same proxy (`bandshare.py`, no separation needed because it is the instrumental itself).
- `muzik/sarki-01-varinca-yaz/tiktok.md` applies §9 to it.

The vocal findings (§7) still hold for the v3 guide vocal: it uses the same synthesis.

**Status key**
- **[V]**: verified on the linked page.
- **[M]**: measured by us on audio or data files, with the script named. Reproducible, but approximate (see §7 for the caveats).
- **[S]**: snippet only. Seen in a search result or a listing title, but the page was not opened or read in full.
- **[I]**: our inference.

Lyric quotes are capped at 6 words per song.

---

## 0. Bottom line

1. **Usage that moves Spotify TR in 2026 is emotional, not dance.** The dominant Shorts and TikTok uses are:
   - dizi (TV series) fan edits;
   - lyric clips;
   - sing-to-camera covers;
   - DJ "TikTok remixes" named after the hook line;
   - nostalgic revivals of old songs.

   Dance (Hileli) and chants (El Clásico) are the exception. [V titles and view counts, §5; S Aposto]
2. **The unit of use is one line, not the chorus.** Across 18 songs the used line is a median of **4 words** (3–6). It is a self-contained address to "sen": a reproach, a question, a confession or a plea. It first arrives at a median of **~0:57** into the song, at the start of the first chorus or in the pre-chorus. It is not the intro. [M from synced lyrics; I that this is the used segment, based on remix titles and Short titles]
3. **TikTok rank does not equal a Spotify hit.**
   - Of the 47 Turkish sounds on the TikTok TR Popular top 50 (mid-2026 snapshot), 29 charted weekly on Spotify TR in 2026, 20 reached the top 50 and 9 the top 10. [M, kworb + mirror]
   - The songs that converted had a strong singable line **and** a second engine: dizi edits, covers, remixes, or an official acoustic version.
4. **About half of TikTok TR is catalogue.**
   - 25 of 44 dated Popular sounds were released before 2025. [M]
   - Revivals are 2026's biggest story: Döndüm (2021) reached #1; Gamsız Hayat (2002) #6; Beyaz (2011) has charted for 29 weeks. [V kworb]
   - Our new song competes with nostalgia, so it has to *sound* like something you already know without copying it. [I]
5. **Sped-up and slowed versions live on TikTok and YouTube, made by fans, and almost never chart on Spotify TR.** Official answers to virality were acoustic or live versions and remixes. [V kworb; V YouTube]
6. **Our demo vocal is measurably more "perfect" than every hit we measured.**
   - 77–82% of voiced frames are within ±15 cents of a semitone; the hits' median is 51% (max 70).
   - Within-note pitch movement is 7–8 cents; the hits' median is 15 (min 9).
   - Harmonics-to-noise is 18 dB; the hits' median is 11.5 (max 16.4).
   - It sits 6–7 semitones lower than the male hits' median note.
   - "AI and emotionless" has a measurable signature: too stable, too clean, too low. [M, §7]

---

## 1. Sources: what worked, what was blocked, workarounds

| Source | Result | Workaround |
|---|---|---|
| TikTok Creative Center (Popular / Viral songs, region TR) | Old URL now redirects to "TikTok One Creative Suite", which is JS-only. The `creative_radar_api` JSON endpoints answer `{"code":40101,"msg":"no permission"}` because they need signed headers. | Used the public mirror trendingtiktoksongs.com. |
| trendingtiktoksongs.com ([TR Popular](https://trendingtiktoksongs.com/tr/charts/tr), [TR Viral](https://trendingtiktoksongs.com/tr/charts/tr/viral), [methodology](https://trendingtiktoksongs.com/methodology), [API](https://trendingtiktoksongs.com/api)) | Worked. Each song page embeds the daily TR history. **But every one of the 99 sounds holds the same rank on every day from 28 Aug to 16 Dec 2026 (110 days); only the post counts move.** The newest release on the lists is 12 Jun 2026. So it is a **frozen June–August 2026 snapshot**, not the current chart. Its "videos" count is global, not TR-only (API page). [V, M] | Used it as the mid-2026 picture. Current momentum taken from Spotify and YouTube Shorts (below). |
| Kworb TikTok TR chart ([link](https://kworb.net/charts/tiktok/tr.html)) | Stale: last modified 11 May 2023. [V] | Not used. |
| Chartex, Tokchart | Chartex answers 403 (Cloudflare challenge), also via WebFetch. Tokchart has no country charts. | None. |
| Soundcharts TikTok TR | 404 on the public page. | May 2026 data already in `virality_mechanics.md`. |
| Shazam TR chart | shazam.com/charts geo-redirects to the US chart. | Shazam TR facts from `sanatci_vakalari.md` (AYRILIYORUZ was Shazam TR #1 on 8 Dec). |
| Spotify Viral 50 Turkey embed | "Page not found". | Used Spotify TR daily and weekly via kworb. |
| TikTok pages themselves (music, discover, `site:tiktok.com`) | JS-only, empty through WebFetch. One batch of browser-like fetches (TikTok, Spotify embed, Apple RSS, Shazam CSV) was refused by this session's safety policy. It was **not retried**, and no browser imitation was used afterwards. | YouTube Shorts as a proxy: many TikToks are re-uploaded there, and Turkish creators cross-post. [I] |
| Year on TikTok 2026 ([TubeFilter, 4 Dec](https://www.tubefilter.com/2026/12/04/tiktok-just-revealed-the-songs-artists-and-videos-that-defined-its-platform-in-2026/)) | Global lists only. No Türkiye list found, and the mirror has no TR year page (404). | None. A TR year-end TikTok list remains a gap. |
| YouTube search pages (plain curl, `ytInitialData`) | Worked for about 90 searches: videos and Shorts with views and age. | Main source for formats. |
| YouTube watch pages (for credits in the description) | 6 loaded. Then Google's "unusual traffic" page appeared. Stopped, retried once after about 10 minutes, still blocked, and abandoned. | Credits for 4 songs only (§4b). |
| lrclib.net synced lyrics | Worked for 19 of 22 songs. None for Medcezir or Oy Dedim. | Used to time hook lines. |
| Spotify 30-second previews (15–30 s here) plus demucs | Worked. | Vocal and backing measurements (§7). |
| Press | Euronews TR, Aposto, Hürriyet, Indigo, Posta, Chartmetric worked. mevzurize returned 410; yudum.net returned 403. | — |

---

## 2. TikTok TR in 2026: the lists we could get (mid-2026 snapshot)

### 2a. Popular TR top 10 (frozen ranks; posts are global counts on 10 Dec) [V mirror; M Spotify column from kworb]

| # | Sound | Released | Best Spotify TR weekly in 2026 |
|---|---|---|---|
| 1 | manifest & Ajda Pekkan "Hileli" ([page](https://trendingtiktoksongs.com/songs/hileli-7634583210370140161)) | 8 May 2026 | #1 (debut #1, 31 weeks) |
| 2 | Ersay Üner "Selam" ([page](https://trendingtiktoksongs.com/songs/selam-6719169853787211777)) | 2019 | #26 (revival from 18 Jun) |
| 3 | Ece Ronay "Karpuz" | 2020 | not charted |
| 4 | Nebi Demir "En Büyük Aşkım" (Serdar Ortaç lyrics) | 24 May 2026 | #6 |
| 5 | Ahmet Kaya "Kara Yazı" | 1993 | #29 (revival) |
| 6 | Adanalı Ayhan "Silah Olur Patlarım" | Feb 2026 | #139 |
| 7 | Elif Buse Doğan "Yangın Yeri" | 8 May 2026 | #4 |
| 8 | Tuğrul Bektaş & Kaisa Na "Burda Geceler" | Apr 2026 | #63 |
| 9 | Bahadır Tatlıöz "Aşkın Ertesi" (also Viral #8) ([page](https://trendingtiktoksongs.com/songs/ask-n-ertesi-7577799698704467984)) | 30 Jan 2026 | #184 (1 week) |
| 10 | Ayshe "Kim Ne Derse Desin" | 2014 | #87 |

Further down the Popular list, among others:
- Anatolia Sound "Geceye Sözüm Var (Canlı)" #13 (a live recording; not charted).
- Sertab Erener "Yanarım" #14.
- Ebru Gündeş "Beyaz" #17.
- Serkan Nişancı "Eller Üzer" #18 ([page](https://trendingtiktoksongs.com/songs/eller-uzer-7597359439712552976)).
- Sibel Can "Kıskıvrak" #20.
- Gökhan Namlı "Yar Gözlerin Ağlar Gibi" #24.
- Yalın "Olur Ya" #27 and "Son Aşkım" #33.
- BLOK3 "Sebebi Yar" #37 ([page](https://trendingtiktoksongs.com/songs/sebebi-yar-7644258830550157328)).
- Selcan "Senden Adam Olmaz" #40.
- Murat Göğebakan "Diğer Yarım" #42.
- Ankara Echoes "Beni Al" (Afro House remix) #45.
- Simge "Misafir" #46.

### 2b. Viral TR [V mirror]

Mostly global ambient and library sounds, such as Chihei Hatakeyama "New Sun". The Turkish entries:

| # | Sound |
|---|---|
| 6 | WTSOUNDS & WTFRANK "En Derine" |
| 7 | UZI & Motive "Cennet" |
| 8 | "Aşkın Ertesi" |
| 9 | gripin "Yalnızlığın Çaresini Bulmuşlar" (2012) |
| 13 | Özlem Özdil "Kan Çiçekleri" |
| 14 | Kalben "Rüzgar" (2017) |
| 15 | Ebru Gündeş "Sevme Yanarsın" (1995) |
| 18 | İbrahim Tatlıses "Neden" |
| 19 | "Edalı da Modalı Yar" |
| 20 | Zoermod "DIR DIR DIR" |
| 25 | Karaf "Aşk Durdukça" |
| 35 | Era7capone & Murda "BYE BYE" |
| 49 | Eypio "Yeraltı" |

### 2c. What the lists say [M, script `scripts/parse_hist.py`, data `tt_sp.json`]

- **Catalogue share.** Of the 47 Turkish sounds on Popular, 44 have a release date. 25 of those were released before 2025 and 19 in 2025–26.
- **Old songs, new sounds.** Five songs released between 2009 and 2021 got a *new* TikTok sound object in 2025–26:

  | Song | Released | Sound created |
  |---|---|---|
  | gripin "Yalnızlığın Çaresini Bulmuşlar" | 2012 | Jun 2025 |
  | Kalben "Rüzgar" | 2017 | Sep 2025 |
  | Sibel Can "Kıskıvrak" | 2009 | Dec 2025 |
  | Yalın "Olur Ya" | 2019 | Jan 2026 |
  | Ahiyan "Deliller" | 2021 | May 2026 |

  Sound IDs encode their creation time (`id >> 32` is a Unix timestamp) [I: method]. A fresh sound for an old song is consistent with a re-upload that started a revival [I]. Kalben and Sibel Can then charted on Spotify TR (#83 and #69) [V kworb].
- **Conversion to Spotify TR** (weekly chart, 2026):

  | Group | Charted at all | Reached top 50 | Reached top 10 |
  |---|---|---|---|
  | All 47 Popular sounds | 29 | 20 | 9 |
  | Popular top 10 | 9 of 10 | 5 | 3 |

  These counts include one manual fix: the mirror links "Yangın Yeri" to a different Spotify ID, so its chart run was taken from the main track page (#4).

  - Clear failures to convert: "Karpuz" (#3) never charted, and "Aşkın Ertesi" (#9 Popular, #8 Viral) charted one week at #184.
  - A TikTok hit with a meme or dance use but no "I'd stream this alone at 18:00" quality does not become a chart song [I; Euronews says arabesk listening peaks at 18:00, §3].
- **Sound created before release.** Sound objects are usually created 0–25 days before the Spotify release:

  | Song | Lead time |
  |---|---|
  | Hileli | 8 days |
  | Sebebi Yar | 10 days |
  | Yangın Yeri | 15 days |
  | En Derine | 17 days |
  | Eller Üzer | 23 days |
  | Burda Geceler | 25 days |
  | "Aşkın Ertesi" | 63 days (sound 28 Nov 2025, release 30 Jan 2026) |

  This suggests labels deliver to TikTok early, or tease there first [I].

---

## 3. What is breaking now (Oct–Dec 2026)

There is no current TikTok TR chart, so we used three proxies: the Spotify TR weekly entries ([kworb TR daily](https://kworb.net/spotify/country/tr_daily.html)), YouTube Shorts and press.

**New-release breakouts** (release → first weekly chart → peak) [V kworb track pages]:

| Song | Release | First weekly chart | Peak |
|---|---|---|---|
| Aykut Aksöz "Yüreğime mi Sorsam?" | 16 Oct | 22 Oct, #143 (**6 days**) | #2 (5 Nov) |
| Başar Keklik "Gonca Mualla" | 23 Oct | 5 Nov, #155 (13 days) | #59 weekly, #23 daily |
| Zeki Arkun "AYRILIYORUZ" | 11 Sep | 29 Oct, #171 (**~7 weeks**) | #2 |
| BEGE & Aleina "Medcezir" | 4 Dec | 10 Dec, #68 (6 days) | daily #13 |
| Ahiyan "Kralın Kızı" | 25 Sep | 1 Oct, #11 | #1 (3 Dec) |

The fan pre-release that preceded "Kralın Kızı" is in `sanatci_vakalari.md`.

**Second waves and revivals** [V kworb]:
- Mabel Matiz "Umrumdışı" (26 Jun):
  - first run peaked at #34 and dropped out on 17 Sep;
  - re-entered on 1 Oct at #60 and reached **#1 on 12 Nov**;
  - the second wave coincides with a cover by Mert Yan & Hakan Çakır ([13.6M views](https://www.youtube.com/watch?v=ybulVm1lr-c)) and its remixes (8.1M, 4.2M) [V YouTube; I causal].
- Bora Duran "Döndüm" (2021): entered 3 Sep at #118 and reached **#1 by 24 Sep**. The largest Shorts are:
  - a moto-vlog Short captioned with the hook ([14M](https://www.youtube.com/shorts/Zi27EDX7i-I), about 3 months old);
  - Daha 17 dizi edits (401K, 274K);
  - a meme ([4.3M](https://www.youtube.com/shorts/qJ9PXldNAEA)).

  [V YouTube; I that the vlog seeded it.]
- Older songs with 2026 revival runs [V kworb]:

  | Song | First chart week | Peak |
  |---|---|---|
  | Candan Erçetin "Gamsız Hayat" (2002) | 9 Jul | #6 (10 Sep) |
  | Ebru Gündeş "Beyaz" (2011) | 28 May | #25, still charting after 29 weeks |
  | Simge "Misafir" (2011) | 5 Mar | #15 |
  | Sertab Erener "Yanarım" | 15 Jan | #44 |
  | Yalın "Son Aşkım" | 30 Apr | #30 |
  | Selcan "Senden Adam Olmaz" | 16 Jul | #25 |
  | Ersay Üner "Selam" | 18 Jun | #26 |
- Slow burners: three 2025–26 releases entered the chart months after release. [V kworb]

  | Song | Release | First chart week | Delay | Peak |
  |---|---|---|---|---|
  | Gökhan Namlı "Yar Gözlerin Ağlar Gibi" | 14 Nov 2025 | 21 May 2026 | ~6 months | #66 |
  | Alroca "El clasico" | 27 Feb | 2 Jul | ~4 months | #48 |
  | Onur Atmaca "Oy Dedim" | 1 Feb | 20 Aug | ~6.5 months | #29 |

  A Short asks how people liked "Alroca's new track, which quickly became a topic on TikTok" ([16K](https://www.youtube.com/shorts/R0NogkWbqE4), 7 months old) [V title].

**Press context:**
- **Euronews TR, 28 Sep 2026** ([link](https://tr.euronews.com/2026/09/28/arabesk-gencler-arasinda-yukseliste-dinlenmeler-yuzde-435-artti)), Spotify data [V]:
  - arabesk listening is up 435% since 2020;
  - 77% of arabesk listens come from under-30s, and 44% from ages 18–24;
  - listening peaks at 18:00;
  - the most-shared arabesk songs on social media include "Beyaz", "Nilüfer", "Neden", and "Çok güzel gülüyorsun".
- **Aposto, 5 Oct 2026** ([link](https://aposto.com/s/arabesk-yeniden-genclerin-calma-listelerinde-neden-kara)) [V, no data]:
  - TikTok now rewards creators *singing* melancholic or arabesk songs to camera more than dance trends;
  - songs get attached to breakup stories, confessions, nostalgia and humour.
- **Hürriyet, Sinem Vural** [V]:
  - "Virallik var fandom yok", 9 Oct 2025 ([link](https://www.hurriyet.com.tr/yazarlar/sinem-vural/virallik-var-fandom-yok-42977124)): many people stop at the 15-second clip, and YouTube converts to streams better than TikTok.
  - "Cover şarkı çağı", 19 Mar 2026 ([link](https://www.hurriyet.com.tr/yazarlar/sinem-vural/cover-sarki-cagi-43131763)): covers act as a musical business card.
- **Chartmetric/HMC** ([link](https://hmc.chartmetric.com/why-tiktok-songs-go-viral-faster/)) [V]:
  - the average time for a sound to reach 100K posts fell from about 340 days (2020) to about 48 days (2025);
  - Spotify streams per TikTok post fell from about 738 to about 275.
  - Virality is faster and cheaper, so each post is worth less.
- **Posta, 8 Nov 2026** ([link](https://www.posta.com.tr/magazin/yok-boyle-bir-sey-daha-17-gundem-yaratiyor-3062281)) [V]: the dizi Daha 17 revived Özer Atik's "Yok Böyle Bir Şey".

---

## 4. Song by song (22 songs)

### 4a. Use, format, chart

Notes on the columns:
- **"Used line"** is the line that remixers or Short titles name. Its first time comes from lrclib synced lyrics [M, `scripts/hookpos.py`].
- **Formats** come from YouTube searches on 16 Dec [V titles/views, cached in `raw/yt/`]. Unless noted, links are YouTube search or watch pages.
- **Chart** is the Spotify TR weekly run [V kworb track page: `https://kworb.net/spotify/track/<id>.html`].

| Song | New or revival | Used line (first time) | Main Shorts/TikTok formats seen | Spotify TR weekly: entry → peak (lag from release) |
|---|---|---|---|---|
| Ahiyan "Kralın Kızı" | new | "Bir canavar seviyor kralın kızı" (1:37, a bridge-like line, not the main chorus); the "Bilinmezim…" chorus line (0:00, 0:43) | Fan pre-release upload (`sanatci_vakalari.md`); artist teaser Shorts ("nasıl buldunuz?" [29K](https://www.youtube.com/shorts/PXEfdJhFv_0)); "2.0 TikTok Mix" mashup with Simge ([123K](https://www.youtube.com/watch?v=RhT-bMi5ZXQ)); hook-titled remix ([117K](https://www.youtube.com/watch?v=NyiQmrrA0UI)); slowed versions 54–71K | 1 Oct #11 → #1 (6 days to chart) |
| Zeki Arkun "AYRILIYORUZ" | new | "Biz seninle ayrılıyoruz" (1:04; first vocal 0:16) | Artist piano Short ([90K](https://www.youtube.com/shorts/RzFTIU1Qa4Q)); "Instrumental (tiktok uzun versiyon)" 267K, meaning creators use the instrumental; mashup with Tarkan ([390K](https://www.youtube.com/watch?v=QTuogs6wJx8)) | 29 Oct #171 → #2 (~7 weeks) |
| Aykut Aksöz "Yüreğime mi Sorsam?" | new | "Bana bunu yaşatan kadere mi" (1:15; first vocal 0:33) | Artist hashtag Shorts up to 306K; İstiklal street-musician and klarnet covers, a "düet" version; hook-titled remix ([128K](https://www.youtube.com/watch?v=JMpcjlms3qI)); official video 39M in 2 months | 22 Oct #143 → #2 (6 days) |
| Mabel Matiz "Umrumdışı" | new, second wave | "Yan sen derdine" (0:16 and 1:56; a pre-hook) plus a wordless "la-la" section (1:06–1:35) | Cover by Mert Yan & Hakan Çakır (13.6M) plus its remixes ([8.1M](https://www.youtube.com/watch?v=qubIf20ua5c), [4.2M](https://www.youtube.com/watch?v=CAN7REJsVQc)); classroom sing-along Short ([5.1M](https://www.youtube.com/shorts/kaDJ91DzU4o)); cover Shorts ([2.4M](https://www.youtube.com/shorts/umEU_zwLW9c), İrem Derici [2.1M](https://www.youtube.com/shorts/kXaeUGC9_Dk)); lyric Short 2.7M; an "AI cat duet" trend page [S media.io] | 2 Jul #38 → #34; out on 17 Sep; back 1 Oct #60 → **#1** on 12 Nov |
| Bora Duran "Döndüm" | revival (2021) | "Döndüm yine sana" (1:13, repeated 10×) | Moto-vlog (14M); meme (4.3M); Daha 17 edits; hook-titled remixes (Erdem Düzgün [2.5M](https://www.youtube.com/watch?v=6Pga933ddWM), Ferhat Güneş [956K](https://www.youtube.com/watch?v=6VtfEY5PH20)); **official acoustic answer** ([297K](https://www.youtube.com/watch?v=6k07N6AGPdQ), 1 month old) and a live session with Melis Karaduman | 3 Sep #118 → #1 (5 years after release) |
| BEGE & Aleina "Medcezir" | new | not available (no synced lyrics) | Too new for fan formats: official lyric video 1.03M in 11 days; artist "yayında! Nasıl buldunuz" Short (8K) | 10 Dec #68 (6 days) |
| Başar Keklik "Gonca Mualla" | new | "sevmek hiç adam öldürür mü" (0:46, 10×; first vocal 0:34) | Lyric and hook-caption Shorts 10–61K | 5 Nov #155 → #59 (13 days) |
| Candan Erçetin "Gamsız Hayat" | revival (2002) | "Çok mu dertsiz duruyorum" (0:42) | Dizi or character edits (The Mentalist edit [490K](https://www.youtube.com/shorts/UhKZTi0j_9U)); Daha 17 edits 37–47K; hook-titled remix ([299K](https://www.youtube.com/watch?v=lsINuDqdyuE)) | 9 Jul #199 → #6 |
| Ebru Gündeş "Beyaz" | revival (2011) | the title word (1:45; first vocal 0:45) | Lyric Shorts; most-shared arabesk song (Euronews) | 28 May #190 → #25 (29 weeks) |
| BLOK3 "Kırgınım" | new | "kalmadı ahım" line (1:26) | Altı Üstü İstanbul edits (3 × 1.6M); Daha 17 edits with a **slowed** version ([253K](https://www.youtube.com/shorts/r65umBF4Y7A), [247K](https://www.youtube.com/shorts/a92d3Qb39u0)); lyric Shorts 227–461K | 11 Jun #10 → #5 |
| BLOK3 "Sebebi Yar" | new | chorus opening "Sebebi yâr, yine yâr" (0:31; first vocal 0:10) | Altı Üstü İstanbul edit with a **sped-up** version ([1.2M](https://www.youtube.com/shorts/vhPuhe1qF4E)); Daha 17 edit ([518K](https://www.youtube.com/shorts/nEsct1gOOTk)); "which cover is better?" ([1.4M](https://www.youtube.com/shorts/tYwJXAhmk7w)); lyric Short 2.1M | 11 Jun #11 → #1 |
| manifest & Ajda Pekkan "Hileli" | new | chorus from 0:43 | **Dance**: "Special Dance Video" ([20M](https://www.youtube.com/watch?v=fn-V2mIei2M)); live performances; fan sped-up and slowed versions 43–264K | 14 May #1 debut |
| Serkan Nişancı "Eller Üzer" | new | "eller üzer seni, dayanamazsın" (0:40; first vocal 0:08) | Hook-caption Short 364K; Eşref Rüya edit 209K; "speedup lyrics" Shorts 257K; remixes (Erhan Boraer [2.86M](https://www.youtube.com/watch?v=4zMQkQmG77U), Berat Can [476K](https://www.youtube.com/watch?v=ccIGfR0sQJ8)); **official acoustic answer** ([592K](https://www.youtube.com/watch?v=FX5ds-ACxYQ), 9 days old) | 12 Mar #195 → #1 on 23 Apr (4 weeks to enter, 6 more to #1; 40 weeks on chart) |
| Ersay Üner "Selam" | revival (2019) | "Sendeki kalp de bendeki taş mı" (1:03) | Classroom singing Short ([659K](https://www.youtube.com/shorts/fqDIf5RbdwA)); edits and speed-up edits | 18 Jun #162 → #26 |
| Elif Buse Doğan "Yangın Yeri" | new | "Hâlâ dönmedin geri" (0:04) | Release-day teaser 257K; Daha 17 edit with a **slowed** version 114K; "speedup lyrics" 101K; remix titled with the hook line (Berat Can [1.98M](https://www.youtube.com/watch?v=vBcEKhKHIkQ)) | 14 May #97 → #4 (2 weeks) |
| Nebi Demir "En Büyük Aşkım" | new | "Bir deli yürek acısındayım" (1:17); the line is also the subtitle | Plain audio and visualizer Shorts 223–365K; hook-titled remix ([157K](https://www.youtube.com/watch?v=Tpwki_0370w)) | 4 Jun #24 → #6 |
| Ankara Echoes & Kürşad Kahraman "Beni Al" (Afro House Remix) | new remix of an older song | "Ta ki seni görene kadar" (0:47); also in the title | Afro house; 9.3M Short; lyric Shorts about 400K | 4 Jun #130 → #9 (9 days) |
| WTSOUNDS & WTFRANK "En Derine" | new | "Ah geçmişime küle döndüm" (0:27) | Taşacak Bu Deniz edit 271K; Daha 17 edit 206K; Medcezir/Eşref Rüya edit 375K; hook-titled remix ([580K](https://www.youtube.com/watch?v=mCS_Boz3HX8)) | 29 Jan #92 → #8 (20 days) |
| Gökhan Namlı "Yar Gözlerin Ağlar Gibi" | slow burner | "Sen dermanımın sahibi" (0:53) | Hook-caption Shorts 78–214K; hook-titled remixes (Ali Güneş [1.35M](https://www.youtube.com/watch?v=piPgHuTrnQw), Ferhat Güneş [728K](https://www.youtube.com/watch?v=c8SF2xFtxuY)); Acoustic Live Sessions 1.89M | 21 May #153 → #66 (~6 months) |
| Alroca "El clasico" | slow burner | the "El Clásico" chant (~1:01) | Altı Üstü İstanbul and Veliaht "who would win" edits ([895K](https://www.youtube.com/shorts/MshK3_09_BU)); football clips | 2 Jul #160 → #48 (~4 months) |
| Simge "Misafir" | revival (2011) | "Fallarda çıkan biri var" (1:01) | Lyric and speed-up Shorts 53–97K; the Erhan Boraer remix already had [68M](https://www.youtube.com/watch?v=jFstCv9Z5S0) (8 years old) | 5 Mar #99 → #15 |
| Onur Atmaca "Oy Dedim" | slow burner | the "vahlarım eyvahlarım" line (a Short title) | Release and lyric Shorts 50–95K | 20 Aug #197 → #29 (~6.5 months) |

### 4b. Sound: vocal, backing, tempo

Sources for the columns:
- **Vocal metrics** [M, `scripts/vmetrics.py`]: demucs-separated vocals from the 15–30 s Spotify preview.
  - "Tuned" is the share of voiced frames within ±15 cents of a semitone; an untuned random pitch would give ~30%.
  - "Drift" is the within-note pitch movement in cents.
  - "HNR" is the harmonics-to-noise ratio in dB; lower means breathier or rougher.
- **Backing** [M, `scripts/bmetrics.py`]: the "sub" share is the fraction of backing energy below 90 Hz; "perc" is the percussive share after HPSS.
- **Credits** are [V] from the official YouTube descriptions, where they loaded.
- **Tempo and key**:
  - Top 50 songs come from `akis/master.json` (librosa; the "felt" tempo is noted where the reported value is doubled).
  - The other songs are librosa estimates from the preview (*est.*, low confidence).

| Song | Vocal: median note (p5–p95) | Tuned % | Drift c | HNR dB | Delivery read [M plus I] | Backing [M] / credits [V] | Tempo, key |
|---|---|---|---|---|---|---|---|
| Kralın Kızı | F3 (C♯3–G♯3) | 51 | 23 | 16.4 | Low, narrow, half-spoken, close and clean | sub 0.65, perc 0.30 | 89, F minor |
| AYRILIYORUZ | A3 (E3–C4) | 61 | 14 | 10.3 | Mid-high male, sits **5 dB under** the backing | sub 0.54 | 120 half-time (60), E minor |
| Yüreğime mi Sorsam? | C4 (F♯3–E4) | 47 | **25** | 13.5 | **High male, strained, loose pitch**; most drift among new songs; vibrato on 24% of long notes | Keys, cello, strings, drums, bass, guitar ([video credits](https://www.youtube.com/watch?v=GEP8WwFblF8)) | reported 146 (felt ~73), B♭ minor |
| Umrumdışı | D♯4 (A3–F♯4) | 62 | 10 | **5.0** | **Breathiest** (jitter 2.7%, shimmer 19%): airy and intimate | sub 0.65, perc 0.26 | 116 half-time, B minor |
| Döndüm | A♯3 (G3–D4) | 47 | **28.5** | 12.8 | Loosest pitch; heavily compressed (6 dB range); singer-songwriter | sub 0.31, low-mid heavy; independent release via the Soundhorus platform ([description](https://www.youtube.com/watch?v=xkBYwVs5k5I)) | 131, B minor |
| Medcezir | E4 (A2–G4), duet | **70** | 9 | 9.0 | Most tuned; rap plus sung duet | prod. trvmen × samed nalbant ([description](https://www.youtube.com/watch?v=iDOeUqaoHKA)) | 91, A minor |
| Gonca Mualla | E4 (C4–A4) | 47 | 13 | 11.3 | **Highest male**; belted | perc **0.74** (most percussive) | 120, D minor |
| Gamsız Hayat | A4 (E4–C♯5), female | 42 | 19 | 15.7 | Wide dynamics (23 dB) | 90–300 Hz heavy, 2002 production | reported 180 (felt 90), F♯ minor |
| Beyaz | D4 (A3–G♯4), female | **34** | 20 | 12.5 | Arabesk melisma, little quantisation; vocal **3.5 dB above** the backing | perc 0.13 (sparse) | reported 174 (felt 87), G minor |
| Kırgınım | **C♯3** (A2–E3) | 56 | 17 | 10.9 | **Lowest**; intimate, up front (+3.7 dB) | perc **0.09**, sub **0.84**: almost only bass and pads | 100, C♯ minor |
| Sebebi Yar | F3 (C♯3–G3) | 55 | 19 | 11.7 | Low male, no vibrato | sub 0.49, perc 0.48 | 94, E♭ minor |
| Hileli | G4 (D4–G♯4), female | 67 | 9 | 8.1 | Tuned pop | **ud** and guitar; prod. Nushadow ([description](https://www.youtube.com/watch?v=kXKhNI4DLHM)) | 114, F minor |
| Eller Üzer | C♯4 (G♯3–E4) | 51 | 17 | 11.8 | High male; **most vibrato** (40% of long notes): arabesk | sub 0.62, perc 0.53 | ~81 est., F♯ minor est. |
| Selam | preview mostly instrumental; no valid vocal metrics | – | – | – | – | – | ~103 est., G minor est. |
| Yangın Yeri | E4 (C4–F♯4), female | 54 | 14 | 12.9 | – | sub 0.67 | ~92 est., E minor est. |
| En Büyük Aşkım | A3 (F3–D4) | 49 | 12 | 14.5 | – | perc 0.64 | ~81 est., A minor est. |
| Beni Al (Afro House) | F♯4 (C♯4–A4) | 67 | 16 | 9.9 | High (possibly a pitched or female vocal; unverified) | sub 0.77, 4-on-the-floor | ~123 est., F♯ minor est. |
| En Derine | E4 (C♯3–F5) | 41 | 16 | 7.4 | Rap plus a high sung part (27-semitone range) | sub 0.84, perc 0.29 | ~81 est., F♯ minor est. |
| Yar Gözlerin Ağlar Gibi | no vocal in the preview | – | – | – | – | **bağlama, zurna**, guitars, backing vocal ([description](https://www.youtube.com/watch?v=wwrbRhtNX9I)) | ~112 est., E minor est. |
| El clasico | E3 (B2–G3), rap | 30 | 15 | 5.4 | Shouted and rough | sub 0.87 | ~72/144 est., G♯ minor est. |
| Misafir | F♯4 (D4–A4), female | 61 | 13 | 13.4 | Tightly tuned 2011 pop | – | ~129 est., G♯ minor est. |
| Oy Dedim | F♯3 (D♯3–A♯3) | 44 | 12 | 8.2 | – | sub 0.53 | 118, **F♯ major** (the only major key) |

**Instrumentation summary.** Credits loaded for only 4 songs. Where they exist, the emotion carriers are:
- a Turkish-coloured melodic instrument: ud in Hileli; bağlama and zurna in Yar Gözlerin;
- or live strings and cello plus keys: Yüreğime mi Sorsam.

These sit over a dominant low end. In the backing, the median share of energy below 90 Hz is 0.62 (IQR 0.49–0.69), and the low-mids (90–300 Hz) carry only 0.26 [M]. The artist answers are piano (Zeki Arkun) or acoustic guitar (Bora Duran, Serkan Nişancı) [V titles]. Instrument identities for the other songs were not verified, and nothing was heard by ear [gap].

---

## 5. Formats on Shorts, ranked by the reach we saw

Basis: [V] YouTube search pages, 16 Dec 2026. TikTok itself could not be read; Shorts are a proxy [I].

1. **Dizi fan edits**: a scene from a current series plus the song, often a sped-up or slowed version, with a caption naming the scene ("Uzay bu sahnede ağlattı").
   - Series seen: Altı Üstü İstanbul, Daha 17, Taşacak Bu Deniz, Eşref Rüya, Veliaht, Sahipsizler, Uzak Şehir, and The Mentalist.
   - Reach: 0.2–1.6M per edit.
   - This is the biggest *repeatable* format for male-voiced sad songs (BLOK3, WTFrank, Bora Duran) [V]. It needs a line that can stand as a character's inner voice [I].
2. **Covers and sing-to-camera**: Mert Yan's Umrumdışı cover (13.6M); classroom sing-alongs (5.1M, 659K); İstiklal street musicians; "which cover is better" (1.4M). This matches Aposto's claim [V YouTube; S/V Aposto]. It needs a melody that is easy to sing over a simple chord loop [I].
3. **Lyric Shorts and "Spotify-clone" lyric visualizers** (#muzikhub #speedup #lyrics): 0.1–2.7M. These quote the hook line as text, so the line must read well on screen [I].
4. **Hook-titled "TikTok remixes"** by Turkish DJ-producers:
   - The producers: Ferhat Güneş, Ali Güneş, Berat Can, Erdem Düzgün, Erhan Boraer, Mrc Music.
   - Typical reach: 0.1–2.9M per remix.
   - **The remix title is the used line, not the song title.** That is our best proxy for "which segment" [V titles]. The genre is old: Erhan Boraer's Misafir remix has 68M views over 8 years [V].
5. **Meme, POV and vlog**: Döndüm moto-vlog (14M) and the meme (4.3M). These are unpredictable but the biggest single hits [V].
6. **Dance**: only Hileli in our set (20M "Special Dance Video") [V].
7. **Artist-seeded teasers**: "nasıl buldunuz?" posts, release-day Shorts, piano or acoustic Shorts. Reach is modest (10–300K), but they precede the fan formats [V].

---

## 6. Sped-up and slowed

- **On Spotify TR they almost never chart** [V, kworb all-time TR entries].

  | Version | Peak | Time on chart |
  |---|---|---|
  | "Tuar - Yağmur - Speed Up" | #120 | 2 days |
  | slow//reverb "İmdat" (a third-party slowed version of Çakal's song) | #55 | 2 days |
  | "cankat - Gözler (Reverb & Slowed)" | #71 | – |
  | "Helyos - Gözler (Reverb & Slowed)" | #141 | – |
  | ATLXS "PASSO BEM SOLTO - Slowed" | #110 | – |
  | Isabel LaRosa "i'm yours sped up" | #112 | – |

  By contrast, remixes and alternate versions chart regularly:
  - "Sakla - Erhan Boraer Remix" #144 now;
  - "Yavrum Nerdesin - Arabesk Version";
  - live versions.
- **On Shorts they are everywhere, but they are fan-made.** Dizi edits label the audio "(Speed Up)" or "(Slowed)". Speed-up lyric channels re-upload chart songs.
  - Fan sped-up and slowed uploads of Sebebi Yar get 0.4–8K views each.
  - The edits that *use* those versions get 0.25–1.2M [V].
- **Official catalogues show the pattern** [V kworb artist song lists].
  - None of the 22 analysed artists has an official sped-up or slowed version on Spotify.
  - They do have:
    - acoustic versions: Bora Duran "Döndüm - Akustik"; Simge "Akustik"; Gökhan Namlı "Acoustic Live Sessions", including "Yar Gözlerin Ağlar Gibi";
    - DJ remixes: "Döndüm - Emir Luca Remix" with 4.26M Spotify streams;
    - live versions: Ahiyan, Elif Buse Doğan;
    - alternative versions: Mabel Matiz.
- **Use** [I]:
  - Sped-up versions carry *energy* edits: fights, rivalry, "who would win".
  - Slowed versions carry *grief* edits: a character crying, a loss.
  - Both come from creators. An official sped-up version mainly helps creators who need a clean file, not Spotify.

---

## 7. Vocal analysis: the hits against our demo

**Method** [M]:
- Separation: demucs htdemucs (two stems) on the 15–30 s Spotify previews of the 22 songs.
- Demo, same pipeline: two 25-second slices of `mix_orijinal_vokal.wav`, the opening (0:00–0:25) and the chorus (0:39–1:04). This file is the instrumental plus the synthetic guide vocal; we confirmed the offset is 0 by correlating it with `vokal_orijinal.wav`.
- The dry guide vocal was also measured on its own.
- Metrics: pYIN pitch and Praat HNR, jitter and shimmer, in `scripts/vmetrics.py`. Results are in the scratchpad file `tiktok/vmetrics.jsonl`.
- Valid comparison set: 20 songs. Selam's preview is mostly instrumental, and Yar Gözlerin's preview has no vocal.

| Metric | Hits: median (IQR; min–max), n = 20 | Demo chorus (separated) | Demo opening (separated) | Dry guide vocal (0:39–1:04) |
|---|---|---|---|---|
| Frames within ±15 c of a semitone | **51%** (46–61; 30–70) | **77%** | **82%** | 83% |
| Median absolute deviation from the semitone grid | 14.7 c (11.7–18.5) | 6.3 c | 7.0 c | 6.1 c |
| Within-note pitch movement (detrended std) | **15.2 c** (12.5–19.0; min 9.2) | **8.1 c** | **6.9 c** | 9.4 c |
| Frames with near-zero pitch change ("flat") | 52% (47–57; max 65) | 72% | 77% | 78% |
| HNR (higher = cleaner, less breath or grit) | **11.5 dB** (8.8–13.0; max 16.4) | **18.2 dB** | **17.6 dB** | 21.6 dB |
| Shimmer (amplitude irregularity) | 11.8% (9.3–13.2) | 8.1% | 7.7% | 4.9% |
| Jitter | 1.2% (1.2–1.6) | 1.0% | 1.1% | 0.5% |
| Long notes with vibrato | ~12% (8–18%) | 20% | 7% | 25% |
| Median sung note, male hits (n = 11) | **A3**; p95 top **C4** (tops range E3–A4) | D♯3; top A♯3 | D3; top A4 (likely an octave error; the dry vocal tops out at F3 here) | D3; top A3 |
| Vocal level against the backing | −1.1 dB (−3.8 to +1.5) | +0.8 dB | +1.8 dB | – |

**Findings:**
1. **Pitch is too perfect** [M]. The demo is outside the range of all 20 hits on three measures:
   - frames on the semitone grid: 77–82%, against a hit maximum of 70% (Medcezir, the most tuned);
   - within-note movement: 7–8 c, below the hit minimum of 9.2 c;
   - flat frames: 72–77%, above the hit maximum of 65%.

   The hits scoop into notes, drift and fall off them. The most "emotional" new hits are the loosest: Yüreğime mi Sorsam has 25 c of drift and Döndüm 28.5 c [M]. This is the measurable side of the user's "AI ve duygusuz" [I].
2. **The tone is too clean** [M]. Demo HNR is 18 dB; the hits' maximum is 16.4 and their median 11.5. The breathy end of the hits is Umrumdışı (5 dB, jitter 2.7%, shimmer 19%); the rough end is El clasico (5.4 dB). Breath, rasp and air are part of the sound.
3. **The register is too low** [M]. The male hits' median sung note is A3 and their p95 tops sit around C4 (E3–A4). The demo's median is D3–D♯3: 6–7 semitones lower. Only Kırgınım sits as low (C♯3), and it is deliberately whisper-close over almost nothing (percussive share 0.09). Most male TikTok lines sit in the upper-middle of the chest voice, where effort audibly shows: Yüreğime mi Sorsam C4–E4, Eller Üzer up to E4, Gonca Mualla up to A4 [M; I on "effort shows"].
4. **Vibrato is not the issue.** The demo has about as much as the hits. Over-use is not the problem; the problem is static pitch *inside* notes [M].
5. **The level balance is fine.** The demo vocal sits within the hits' range against the backing [M].
6. **The backing balance differs** (approximate; the demo is unmastered).

   | Backing measure | Hits (median, IQR) | Demo |
   |---|---|---|
   | Share below 90 Hz | 0.62 (0.49–0.69) | 0.34–0.38 |
   | Share at 90–300 Hz | 0.26 (0.19–0.32) | 0.41–0.43 |

   The hits are sub-heavy with a cleaner low-mid; the demo is heavy in the low-mids [M; I that this reads as "muddy" on phone speakers].

**Caveats:**
- These are short previews, not always the TikTok segment.
- Separation leaves artefacts that lower the "tuned %" and HNR of both sides somewhat. The dry guide vocal scores even more "perfect" than its separated version, so the gap is not caused by separation.
- pYIN octave errors are possible on wide-range duets (Medcezir, En Derine).
- We did not count breaths: the detector found almost none in the separated stems, so the method was unreliable.

---

## 8. Patterns

1. **One line, about 4 words, addressed to "sen".** Across 18 used lines: median 4 words (3–6). [M]
   - About 12 of 18 address "you" or a named person.
   - 4 of 18 are questions: Gonca Mualla, Yüreğime mi Sorsam, Selam, Gamsız Hayat.
   - The rest are confessions or pleas: "Döndüm…", "Hâlâ dönmedin geri", "Ta ki seni görene kadar", "Sen dermanımın sahibi".

   Our draft hook "Ağlaya ağlaya dans ediyorum" is a self-description addressed to nobody. That fits `soz_zanaati.md` §3. [I]
2. **Recurring emotional cues** [I, from the lines and Short captions]:
   - return and waiting (Döndüm, Yangın Yeri, Beni Al);
   - burning and ash (Yangın Yeri, "küle döndüm", Yanarım);
   - fate or the heart as the culprit (Yüreğime mi Sorsam);
   - pride hiding pain (Gamsız Hayat, Umrumdışı);
   - the beloved's eyes and gaze (Yar Gözlerin, the Kralın Kızı chorus);
   - arabesk vocabulary (yâr, derman, kader, ah).
3. **The used line usually is not at 0:00.** It first arrives at a median of ~0:57 (0:04–1:37), and in the chorus or pre-chorus. It is therefore easy to cut into a 15-second clip with 2–4 s of lead-in. [M]

   TikTok's default identification preview starts **29 s** into the track unless the distributor sets another start ([RouteNote](https://support.routenote.com/kb-article/can-i-change-the-start-and-end-time-of-my-audio-on-tiktok/)) [V]. DistroKid, TuneCore and Label Worx offer the same setting; TuneCore says to allow about 2 weeks for TikTok to apply a change [S, search results].
4. **Every song needs a second engine.** The chart converters added at least one of these: [V/I]
   - a dizi edit wave (BLOK3, WTFrank, Bora Duran);
   - a cover wave (Umrumdışı, Aykut Aksöz);
   - DJ remixes titled with the hook (nearly all of them);
   - an official acoustic or live answer (Bora Duran, Serkan Nişancı, Gökhan Namlı, Zeki Arkun).

   Pure TikTok sounds without one ("Karpuz", "Aşkın Ertesi") did not convert.
5. **Lag is bimodal** [M, kworb]:
   - fast, 6–20 days (Kralın Kızı, Yüreğime mi Sorsam, Medcezir, Yangın Yeri, En Derine);
   - slow, 4–7 weeks (AYRILIYORUZ, Eller Üzer);
   - months (El clasico, Yar Gözlerin, Oy Dedim).

   Second waves come 3 months later (Umrumdışı). A debut without a fan base should plan for the slow mode [I].
6. **Raw beats polished in the vocal, polished beats raw in the low end.** Imperfect, breathy or strained vocals sit over clean, sub-heavy, often sparse backings with one Turkish-coloured melodic instrument. [M + V credits; I]
7. **Male register.** Male TikTok lines sit at about A3–E4. The strain at the top of the hook *is* the emotion (Yüreğime mi Sorsam, Eller Üzer, Gonca Mualla). The low, whispered alternative works only with near-empty backings (Kırgınım). [M; I]

---

## 9. Ten testable implications for our single

Each item ends with a pass/fail test we can run before release.

1. **Design one "TikTok line" of 3–6 words, sung to "sen".** It should be a question, reproach or confession, not a self-description. Make it the first line of the chorus, sung slower than the verse (≤2.3 syllables per second; `akis_tempo.md`), and give it a held vowel at the end for lip-sync acting.
   - *Test:* play the 15-second clip to 10 people who don't know the song. Ask which words they remember. At least 6 of 10 should name that line verbatim.
2. **Put the line where a 15-second clip can start 2–4 s before it, and set the distributor's TikTok/preview start time there.** The default is 29 s. With our chorus at 0:39, the default clip would land on the verse.
   - *Test:* after delivery, open the sound on TikTok and confirm the clip starts at the lead-in. Allow about 2 weeks for a change.
3. **The artist records the vocal himself. Tune only the notes that are clearly wrong; keep the scoops, falls and the drift inside notes.**
   - *Test:* run the scratchpad script `tiktok/scripts/vmetrics.py` on the final lead vocal (dry or separated). Targets: 45–65% of frames within ±15 c, and within-note movement ≥12 c. The demo fails both (77–82%, 7–8 c).
4. **Keep the air and the grit.** Sing close to the mic. Don't de-breath the hook. Don't layer clean doubles under the main hook line; put any doubles under the last chorus only. Let the voice thin or crack on the peak word.
   - *Test:* the hook's HNR should be ≤14 dB (hits 8.8–13 IQR; demo 18). Blind A/B two takes, clean against raw, with 10 listeners asking "which one means it?".
5. **Put the hook's peak at the top of his chest voice.** Male hits peak around C4–E4; the demo peaks at A♯3 with a median of D3. When his recording arrives, find his comfortable top. Then pick the key where the hook's sustained peak note is 1–2 semitones below it. That is likely +3 to +5 semitones from the current D minor [I].
   - *Test:* record the hook in 3 keys (current, +2, +4). Keep the one where 10 listeners rate the delivery most "içten" and the pitch is still controlled.
6. **Fix "ağla" by singing it as speech: [aː.la], a long first vowel and a light, clear l, with no inserted "y".** Do not place it on a fast melisma. The "alaya" sound came from the synthesis (`akis_tempo.md`, `soz_zanaati.md` §5c).
   - *Test:* 10 listeners write down the hook after one hearing. Nobody should write "alaya".
7. **Arrange the backing as "polished low end, one emotional colour".** Use a sub-heavy, sparse groove with a clean low-mid. Add **one** Turkish-coloured melodic instrument that plays a 2-bar motif in the intro and answers the hook: bağlama, ud, klarnet, or cello/strings. Avoid a dense pad wall under the hook.
   - *Test:* run `tiktok/scripts/bmetrics.py` on the mix. The share below 90 Hz should be ≥0.5 and the share at 90–300 Hz ≤0.32 (demo: 0.34–0.38 and 0.41–0.43). Check the 15-second clip on a phone speaker.
8. **Release versions in this order:**
   - (a) the main version;
   - (b) an **acoustic or piano version** within 2–4 weeks, or as soon as usage appears. This is what Bora Duran, Serkan Nişancı, Gökhan Namlı and Zeki Arkun did.
   - (c) the **instrumental**, for cover creators (AYRILIYORUZ's instrumental was used on TikTok);
   - (d) let or invite a Turkish "TikTok remix" producer to make a remix titled with the hook line.

   Do **not** spend effort on official sped-up or slowed Spotify releases: none charted beyond #55 in TR. Hand creators clean sped-up and slowed files instead (a TikTok-only sound or a drive link) [I].
   - *Test:* count weekly how many Shorts and TikToks use each version, and keep making the versions that get used.
9. **Seed the three formats that converted.**
   - (a) Cover-friendly: a 4-chord loop on guitar or piano, and the artist's own sing-to-camera clips. Post 10+ variations over 2 weeks.
   - (b) Dizi-edit-ready: the line must work as a character's inner voice. Check the current plots of Daha 17, Altı Üstü İstanbul and Taşacak Bu Deniz for "return, betrayal, waiting".
   - (c) Lyric-clip-ready: the line should read well as on-screen text without context.
   - *Test:* within 3 weeks, at least 20 non-artist uploads use the sound. Otherwise change the clip start and the seed line before spending on promotion.
10. **Plan for the slow mode and a second wave.** Budget 8–12 weeks of seeding, not a launch-week spike. New songs took from 6 days to 7 months to chart, and Umrumdışı reached #1 in its second wave, 3 months after release.
    - *Test:* track TikTok and Shorts usage against Spotify TR daily (kworb) weekly. When usage climbs, release the acoustic version and pitch the cover and remix creators within that week.

---

## 10. Gaps

- There is no current (Nov–Dec 2026) TikTok TR chart and no Year on TikTok 2026 Türkiye list. The mirror is frozen at mid-2026, and Creative Center needs a login or signature.
- The TikTok segment was inferred from remix and Short titles plus synced lyrics. We did not observe it on TikTok.
- Credits (instrumentation) loaded for only 4 of 22 songs (YouTube rate limit). No listening-based instrument notes.
- Vocal metrics come from 15–30 s previews and separated stems. They are good for between-group gaps (hits vs demo), not for fine ranking between hits. Breaths could not be counted reliably.
- Shorts views are a proxy for TikTok usage, not a measure of it.
