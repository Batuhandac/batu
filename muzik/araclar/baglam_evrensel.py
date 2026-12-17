#!/usr/bin/env python3
"""baglam_kod.py'deki 34 ayrılık şarkısında ayrıntı ne kadar kişiye özel: sayıyla süre, ad, yer adı, saat, eşya kaç şarkıda geçiyor.
Sözler depoda değil; indirilmiş söz dosyaları argümanla verilir. Kalıplar kaba: ham sayı yanlış eşleşme içerir,
baglam.md'deki sayılar eşleşen satırlar okunup ayıklandıktan sonraki hâlidir.
Kullanım: python3 -I baglam_evrensel.py korpus.json ek_sozler.json baglam_kod.py [goster]
(goster: her şarkıdan eşleşen ilk satırı ve ilk söylenen satırları da yazar; o çıktıyı depoya koyma)"""
import json, sys, re, collections, unicodedata, ast
K, E, KOD = sys.argv[1], sys.argv[2], sys.argv[3]; GOSTER = len(sys.argv) > 4
k = json.load(open(K, encoding='utf-8')); e = json.load(open(E, encoding='utf-8'))
def nrm(s): return re.sub(r'[^a-z0-9]', '', s.lower().translate(str.maketrans("ığüşöçİ", "igusoci")))
def norm(s):
    s = s.replace("İ", "i").replace("I", "ı").lower()
    s = s.translate(str.maketrans("ığüşöçâîû", "igusocaiu"))
    s = unicodedata.normalize("NFKD", s); s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^a-z0-9 \n]+", " ", s); return re.sub(r"[ \t]+", " ", s)
S = collections.OrderedDict()
for ad, soz in k.items():
    if re.match(r'(blok3|cakal|poizi)', ad, re.I):
        a, t = ad.split('__', 1); key = nrm(a)[:5] + nrm(t)[:12]
        if key not in S or len(soz) > len(S[key][1]): S[key] = (ad, soz)
for ad, v in e.items():
    a, t = ad.split('__', 1); key = nrm(a)[:5] + nrm(t)[:12]
    if 'Cimilli' in v['sanatci']: continue
    if key not in S: S[key] = (ad, v['soz'])
# kod tablosundaki 34 başlık (dosyayı çalıştırmadan, yalnız K listesini okuyarak)
src = open(KOD, encoding='utf-8').read(); m = re.search(r'\nK = \[(.*?)\n\]', src, re.S)
kod = ast.literal_eval('[' + m.group(1) + ']')
sec = []
for row in kod:
    key = nrm(row[0])[:5] + nrm(row[1])[:12]
    hit = [v for kk, v in S.items() if kk == key] or [v for kk, v in S.items() if nrm(row[1])[:8] in kk and kk.startswith(nrm(row[0])[:5])]
    if hit: sec.append((row[1], hit[0][1]))
    else: print('BULUNAMADI', row[0], row[1])
print('eşleşen şarkı', len(sec), '/', len(kod))
SAYI = r'\b(bi|bir|iki|uc|dort|bes|alti|yedi|sekiz|dokuz|on|[0-9]+|kac)'
R = collections.OrderedDict([
 ('sayıyla süre (N yıl/sene/ay/gün/hafta)', SAYI + r' (yil|sene|ay|gun|hafta)(dir|lik|\b)'),
 ('sayısız süre (yıllar, aylar, günler)', r'\b(yillar|aylar|gunler|seneler|haftalar)|onca (yil|sene)'),
 ('saat (saat N / gece yarısı / sabaha)', r'\bsaat\b|gece yarisi|sabaha'),
 ('sigara', r'sigara|duman|\bpaket|izmarit|kul tabla'),
 ('içki', r'\bict(i|im|in|ik)\b|\bicmis|\biciyo|\bicip\b|\bicer(im|ken)|sarhos|\braki|viski|sarap|kadeh|\bsise|\bbira\b|alkol|votka|\bkafam (iyi|guzel)'),
 ('fotoğraf / resim', r'foto|resim|resmin'),
 ('telefon / mesaj / arama', r'telefon|mesaj|\bara(ma|sa|r mi|di|ya|yi|yip|yan)|\byaz(ma|sa|arsa|ip sil)|ekran|numara|engel|story|cevrimici|son gorul|\bdm\b|whatsapp|insta'),
 ('ev / oda / yatak', r'\bev(e|de|im|in)?\b|\boda|yatak|yastik|perde|duvar|kapi'),
 ('şehir / semt / mekân adı', r'istanbul|ankara|izmir|bogaz|besiktas|kadikoy|taksim|bodrum|berlin|almanya|adana|antalya|bursa|karakoy|moda\b|nisantasi'),
 ('uyuyamamak', r'uyu(ya|mu|ma)|uykusuz|uyku'),
 ('sevgilinin adı (sık 44 kadın adı)', r'\b(ayse|fatma|zeynep|elif|merve|busra|esra|kubra|selin|ece|defne|ceren|melis|asli|derya|leyla|ebru|gamze|gizem|irem|nazli|sena|seda|sibel|tugba|yagmur|damla|cansu|burcu|pinar|ozge|hande|beyza|dilara|nisa|azra|eda|ela|ilayda|melisa|simge|hazal|duygu|deniz)\b'),
])
for ad, rx in R.items():
    rxx = re.compile(rx); n = 0; ornek = []
    for t, soz in sec:
        ls = [l.strip() for l in norm(soz).split('\n') if rxx.search(l)]
        if ls: n += 1; ornek.append((t, ls[0][:70]))
    print('%2d / %d  %s' % (n, len(sec), ad))
    if GOSTER:
        for t, l in ornek: print('        ', t, '::', l)
# ilk söylenen satır: sayı, ad, yer var mı
ilk = []
for t, soz in sec:
    ls = [l.strip() for l in soz.replace('\r', '').split('\n') if l.strip() and not l.strip().startswith(('[','#','(')) and len(l.split())>=3]
    ilk.append((t, ls[0] if ls else ''))
if GOSTER:
    print('--- ilk satırlar');
    for t, l in ilk: print('   ', t, '::', l[:80])
