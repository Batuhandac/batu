"""Bir söz taslağını hem GERÇEK KONUŞMAYLA hem liste hitleriyle aynı cetvelde ölçer.

Neden: "Önce insanlar nasıl konuşuyor, sonra şarkı sözü nasıl yazılıyor" sorusuna sayıyla bakmak.
soz_olc.py yalnız hitlere bakıyordu; bu araç araya gerçek sohbeti koyar. Böylece bir taslağın
"yazı dili gibi" mi, "düz konuşma gibi" mi, yoksa "hit gibi" mi durduğu görülür.

Kullanım:
  1) Bir kez, sohbet özetini çıkar (veri depoya konmaz):
     python3 konusma_olc.py hazirla <bluesky.parquet> <sohbet_ozet.json>
     Veri: Hugging Face, Human-Convs/Bluesky-Turkish-Multi-Turn-Conversations
     (herkese açık Bluesky iletileri; kullanıcı adı içermez; yaklaşık 4,6 milyon kelime).
  2) Ölç:
     python3 konusma_olc.py olc <sohbet_ozet.json> <korpus.json> <taslak.txt> [taslak2.txt ...]
     korpus.json: {"Sanatçı__Şarkı": "söz metni"} (telifli; depoya konmaz, bkz. soz_olc.py).
     taslak.txt: tekrarlar açılmış, satır satır söz.

Ölçüler (hepsi kaba ama üç tarafa da aynı uygulanır):
  kelime/sözce, soru payı, yüklemi sonda sözce payı (devrik olmayan),
  düz satır payı: bütün kelimeleri sohbetin en sık 5000 kelimesinden olan satırlar,
  seyrek kelime payı: sohbette ilk 30.000'e girmeyen kelimeler,
  şarkı dili kelimeleri (kalp, aşk, dert, yara, yan-, öl-, hasret...), konuşma dolguları
  (yani, işte, falan, valla...), şarkıda da yaşayan ünlemler (ya, be, of, ah...), "sen" ve "ben".
"""
import sys, re, json, collections, statistics as st

low = lambda s: s.replace('I', 'ı').replace('İ', 'i').lower()
GURULTU = re.compile(r'https?://\S+|@[\w.\-]+|#\w+')
def words(s): return re.findall(r"[a-zçğıöşüâîû]+", re.sub(r"[’']", "", low(GURULTU.sub(' ', str(s)))))
def sozceler(s): return [p for p in re.split(r'(?<=[.!?…])\s+|\n+', str(s)) if words(p)]
def satirlar(txt):
    out = []
    for l in txt.splitlines():
        l = re.sub(r'\([^)]*\)', '', l.strip()).strip()
        if l and not l.startswith(('#', '[')): out.append(l)
    return list(dict.fromkeys(out))

YUKLEM = re.compile(r"(yor|yo)(um|m|sun|n|uz|z|lar|sunuz)?$|[dt][ıiuü](m|n|k|nız|niz|lar|ler)?$|m[ıiuü]ş(ım|im|sın|sin|ız|iz|lar|ler)?$|(acak|ecek)$|"
                    r"(acağım|eceğim|acağız|eceğiz|cam|cem|caz|cez)$|[ae]r(ım|im|sın|sin|ız|iz|lar|ler)?$|[ıiuü]r(ım|im|um|üm|sın|sin|sun|sün|ız|iz|lar|ler)?$|"
                    r"m[ae]z(sın|sin|lar|ler)?$|m[ae]m$|s[ae](m|n|k)?$|s[ıiuü]n$|^(var|yok|değil|lazım|gerek)$|d[ıi]r$|m[ıiuü]$")
SORU = re.compile(r"\?|\b(m[ıiuü]|m[ıiuü]s[ıiuü]n|neden|niye|nasıl|kim|kime|kimle|nerde|nerede|nerdesin|napıyo\w*|hangi|kaç)\b")
SARKI = re.compile(r"^(özl|kalb|kalp|yüre|aşk|der[dt]|yara|yan(d|ı|a)|öl(d|ü)|ağl|yaln[ıi]z|unut|hasret|ac[ıi]|göz(ler|ün|üm)|ömr|ömür|can(ım|ın)?$|gönl|gönül|sevd|ayrıl|veda|kader|yemin|gece)")
DOLGU = set("yani işte falan filan valla vallahi abi bence neyse zaten aynen galiba sanırım aslında baya cidden tabi tabii hani mesela".split())
UNLEM = set("ya be of off ay ah oh lan ulan ha hey ey vay aman".split())
SEN = set("sen seni sana senin sende senden senle seninle sensiz".split())
BEN = set("ben beni bana benim bende benden benle benimle bensiz".split())

def olc(U, rank):
    W = [w for w in (words(u) for u in U) if w]
    flat = [x for w in W for x in w]
    n = len(flat); per = lambda k: 1000 * k / n
    uz = [w for w in W if len(w) >= 3]
    r = collections.OrderedDict()
    r['kelime / sözce (ortanca)'] = st.median(len(w) for w in W)
    r['soru olan sözce %'] = 100 * sum(bool(SORU.search(low(u))) for u in U if words(u)) / len(W)
    r['yüklemi sonda sözce % (3+ kelime)'] = 100 * sum(bool(YUKLEM.search(w[-1])) for w in uz) / max(len(uz), 1)
    r['düz satır % (hepsi sohbetin ilk 5000 kelimesi)'] = 100 * sum(all(rank.get(x, 10**9) < 5000 for x in w) for w in W) / len(W)
    r['seyrek kelime % (sohbette ilk 30.000 dışı)'] = 100 * sum(rank.get(x, 10**9) >= 30000 for x in flat) / n
    r['şarkı dili kelimesi / 1000'] = per(sum(bool(SARKI.search(x)) for x in flat))
    r['konuşma dolgusu / 1000 (yani, işte, falan...)'] = per(sum(x in DOLGU for x in flat))
    r['ünlem / 1000 (ya, be, of, ah...)'] = per(sum(x in UNLEM for x in flat))
    r['"sen" / 1000'] = per(sum(x in SEN for x in flat))
    r['"ben" / 1000'] = per(sum(x in BEN for x in flat))
    return r

if sys.argv[1] == 'hazirla':
    import pandas as pd
    bs = pd.read_parquet(sys.argv[2])
    U = [u for m in bs['messages'] for x in m if x['content'] for u in sozceler(x['content'])]
    cnt = collections.Counter(w for u in U for w in words(u))
    rank = {w: i for i, (w, _) in enumerate(cnt.most_common(60000))}
    json.dump({'rank': rank, 'olcu': olc(U, rank), 'kelime': sum(cnt.values()), 'sozce': len(U)}, open(sys.argv[3], 'w', encoding='utf-8'), ensure_ascii=False)
    print('tamam:', len(U), 'sözce,', sum(cnt.values()), 'kelime')
else:
    O = json.load(open(sys.argv[2], encoding='utf-8')); rank = O['rank']
    K = json.load(open(sys.argv[3], encoding='utf-8'))
    S = {k: satirlar(v) for k, v in K.items()}
    H = [olc(v, rank) for v in S.values() if len(v) >= 12]
    T = [(y.split('/')[-1].replace('.txt', ''), satirlar(open(y, encoding='utf-8').read())) for y in sys.argv[4:]]
    M = [(ad, olc(L, rank)) for ad, L in T]
    print('| ölçü | sohbet | hitler: ortanca (çeyrekler) | ' + ' | '.join(ad for ad, _ in M) + ' |')
    print('|---|---|---|' + '---|' * len(M))
    for k in O['olcu']:
        v = sorted(h[k] for h in H); q = lambda p: v[int(p * (len(v) - 1))]
        print(f"| {k} | {O['olcu'][k]:.1f} | {st.median(v):.1f} ({q(.25):.1f}–{q(.75):.1f}) | " + ' | '.join(f'{m[k]:.1f}' for _, m in M) + ' |')
    for ad, L in T:
        print(f'\n{ad}: satır satır (* = sohbette seyrekleşen kelime; *** = sohbette yok denecek kadar az)')
        for l in L:
            print('   ', ' '.join(x + '*' * (0 if rank.get(x, 10**9) < 1000 else 1 if rank.get(x, 10**9) < 5000 else 2 if rank.get(x, 10**9) < 30000 else 3) for x in words(l)))
