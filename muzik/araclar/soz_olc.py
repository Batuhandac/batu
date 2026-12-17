"""Bir söz taslağını liste hitlerinin sözleriyle sayısal olarak karşılaştırır.

Kullanım: python3 soz_olc.py <korpus.json> <taslak.txt>
  korpus.json: {"Sanatçı__Şarkı": "söz metni", ...}. Telifli sözler depoya konmaz; korpusu kendin topla
  (bizimki 14 Aralık 2026 günlük listesinden, lrclib üzerinden toplanan 110 şarkı).
  taslak.txt: tekrarlar açılmış hâlde, satır satır söz.
Ölçtükleri: tekrar oranı, satır başına kelime, "sen"/"ben" geçen satır payı, ünlem/dolgu, soru satırı,
ve kelime dağarcığı: taslaktaki kelimelerin ne kadarı hitlerde yaygın (şarkıların >= %15'inde geçen kök),
ne kadarı nadir (en çok 2 şarkıda geçen kök). Kök = kelimenin ilk 5 harfi (kaba ama iki tarafa da aynı).
Neden: "yapay duruyor" eleştirisini kulağa değil ölçüye bağlamak. Yapay zekâ ajanlarının beğenisi ölçü
olmuyor; aynı panel gerçek hitleri en alta koymuştu.
"""
import json, re, statistics as st, collections, sys
K = json.load(open(sys.argv[1], encoding='utf-8'))
low = lambda s: s.replace('I','ı').replace('İ','i').lower()
def lines(txt):
    out=[]
    for l in txt.splitlines():
        l=l.strip()
        if not l or l.startswith('#') or l.startswith('['): continue
        l=re.sub(r'\([^)]*\)','',l).strip()
        if l: out.append(l)
    return out
def words(l): return re.findall(r"[a-zçğıöşüâîû']+", low(l))
STOP=set("ve bir bu da de ki mi mı mu mü ne o şu ben sen biz siz ile için gibi ama çok daha en her hiç ya ben beni bana sen seni sana benim senin var yok değil ile diye kadar bile".split())
stem=lambda w: w.replace("'",'')[:5]
songs={k:lines(v) for k,v in K.items()}
songs={k:v for k,v in songs.items() if len(v)>=12}
df=collections.Counter()
for k,L in songs.items():
    s=set(stem(w) for l in L for w in words(l) if w not in STOP and len(w)>2)
    df.update(s)
N=len(songs)
FILL=set("ah of oy ya be lan yeah ey hey vay aman oh uh la yo ha hadi yani işte".split())
YOU=re.compile(r"\b(sen|seni|sana|senin|sende|senden|sensiz|seninle)\b")
ME=re.compile(r"\b(ben|beni|bana|benim|bende|benden|bensiz)\b")
def feats(L):
    U=list(dict.fromkeys(L))
    W=[words(l) for l in U]
    cont=[stem(w) for ws in W for w in ws if w not in STOP and len(w)>2]
    return {
     'tekrar (toplam/tekil satır)': len(L)/len(U),
     'satır başına kelime': st.median(len(w) for w in W),
     '"sen" geçen satır %': 100*sum(bool(YOU.search(low(l))) for l in U)/len(U),
     '"ben" geçen satır %': 100*sum(bool(ME.search(low(l))) for l in U)/len(U),
     'ünlem/dolgu geçen satır %': 100*sum(any(w in FILL for w in ws) for ws in W)/len(U),
     'yaygın kelime % (>=%15 şarkıda)': 100*sum(df[c]>=0.15*N for c in cont)/max(len(cont),1),
     'nadir kelime % (<=2 şarkıda)': 100*sum(df[c]<=2 for c in cont)/max(len(cont),1),
     'soru satırı %': 100*sum(('?' in l) or bool(re.search(r"\b(mi|mı|mu|mü|neden|niye|nasıl|kim|nerde|nerede)\b", low(l))) for l in U)/len(U),
    }
F={k:feats(L) for k,L in songs.items()}
mine=lines(open(sys.argv[2],encoding='utf-8').read())
# tekrar eden bölümleri aç
M=feats(mine)
print(f"{'ölçü':38} {'hitler ortanca':>14} {'%25-%75':>14} {'bizim':>8}")
for key in M:
    v=sorted(f[key] for f in F.values()); q=lambda p: v[int(p*(len(v)-1))]
    print(f"{key:38} {st.median(v):14.1f} {q(.25):6.1f}-{q(.75):<6.1f} {M[key]:8.1f}")
U=list(dict.fromkeys(mine)); 
rare=sorted({w for l in U for w in words(l) if w not in STOP and len(w)>2 and df[stem(w)]<=2})
print('\nbizim nadir kelimeler (110 hitin en çok 2sinde):', ', '.join(rare))
top=[s for s,c in df.most_common(70)]
print('\nhitlerde en yaygın kökler:', ', '.join(f"{s}({c})" for s,c in df.most_common(70)))
