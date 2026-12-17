#!/usr/bin/env python3
"""Okuyarak yapılan kodlamanın sayımı. Her satır: sanatçı, şarkı, suçlu (o/ben/belirsiz), neden düz cümleyle söylenmiş mi,
ortak geçmişten somut ayrıntı, şimdiki zamandan sahne, üçüncü kişi, engelin nedeni söylenmiş mi (None = engel yok),
bağlam nakaratta da var mı, bağlam satırı sayısı, ayrı satır sayısı, geçmiş ayrıntısının türü."""
import statistics as st, collections, json, sys
K = [
 ("BLOK3","Çok Güzel Gülüyorsun","o",1,1,1,0,1,1,6,21,"fotoğraf"),
 ("BLOK3","napıyosun mesela ?","belirsiz",0,1,0,0,1,0,6,21,"eski söz"),
 ("BLOK3","Değiştiremezsin Yazılmışsa","o",1,0,1,0,None,0,4,10,""),
 ("BLOK3","Sebebi Yar","o",1,1,0,0,None,0,6,14,"eski söz"),
 ("BLOK3","KUSURA BAKMA","ben",1,1,1,1,0,0,4,12,"ev"),
 ("BLOK3","Kayıp Kalp","o",1,0,1,0,None,0,4,20,""),
 ("BLOK3","Kırgınım","o",1,0,0,1,None,1,5,13,""),
 ("BLOK3","Keşke","ben",1,1,1,1,None,1,8,60,"yer"),
 ("BLOK3","SEVMEYİ DENEMEDİN","o",1,0,0,0,None,1,4,15,""),
 ("BLOK3","aklına ben gelicem","o",1,1,1,1,None,0,12,35,"olay"),
 ("BLOK3","git","o",1,1,0,1,None,1,7,18,"fotoğraf"),
 ("BLOK3","AFFETMEM","o",1,0,0,1,1,1,9,50,""),
 ("BLOK3","YOK ZATEN","belirsiz",1,1,0,0,None,0,3,21,"eski söz"),
 ("BLOK3","ZEHİRLİ GÜL","o",1,1,1,1,None,0,8,26,"eski söz"),
 ("BLOK3","GÜZEL KIZIM","o",1,1,1,0,None,0,7,20,"olay"),
 ("BLOK3","Mosmor Perde","o",1,1,1,1,None,0,8,23,"eski söz"),
 ("Poizi","Başımda Belalar","o",1,0,0,0,None,1,3,12,""),
 ("Poizi","UYUYAMADIN DİMİ?","belirsiz",0,0,1,1,None,0,4,16,""),
 ("Poizi","Olurmusun?","belirsiz",0,1,0,1,1,0,5,20,"olay"),
 ("Poizi","PERDE","ben",1,1,0,1,None,0,8,25,"olay"),
 ("Poizi","SONBAHAR","o",1,1,1,0,1,1,5,18,"olay"),
 ("Poizi","Y","ben",1,0,0,0,None,1,6,17,""),
 ("Poizi","YAPAR MISIN?","o",1,0,1,1,1,0,6,22,""),
 ("Poizi","bi kahve yaptım","o",0,0,1,1,None,1,3,10,""),
 ("Poizi","KİMSELER DUYMASIN","belirsiz",0,1,0,1,None,0,3,9,"olay"),
 ("Poizi","BİR KEZ DAHA","o",1,0,0,1,1,0,5,17,""),
 ("Poizi","PARE PARE","belirsiz",1,1,1,1,1,1,8,20,"fotoğraf"),
 ("Poizi","AKLIM ERMİYOR","o",1,0,1,0,1,1,4,15,""),
 ("Poizi","GEÇMİŞİMDEN KAÇTIM","o",1,1,1,0,None,1,7,20,"olay"),
 ("Poizi","ONCA YIL","o",1,1,0,0,1,1,8,23,"süre"),
 ("Poizi","SENİ BİR ŞEY SANDIM","o",1,0,0,1,None,0,4,24,""),
 ("Poizi","Bİ RÜYAYMIŞ","o",1,0,1,0,None,1,3,20,""),
 ("Çakal","Aşk Olsun","o",1,1,1,1,None,1,7,30,"yer"),
 ("Çakal","Mahvettim","ben",1,1,1,1,1,1,14,40,"olay"),
]
n = len(K); pc = lambda x: "%d/%d (%%%d)" % (x, n, round(100 * x / n))
print("şarkı", n, collections.Counter(k[0] for k in K))
print("suçlu", collections.Counter(k[2] for k in K))
print("neden düz cümleyle", pc(sum(k[3] for k in K)))
print("ortak geçmişten somut ayrıntı", pc(sum(k[4] for k in K)), collections.Counter(k[11] for k in K if k[11]))
print("şimdiden sahne", pc(sum(k[5] for k in K)))
print("üçüncü kişi", pc(sum(k[6] for k in K)))
e = [k[7] for k in K if k[7] is not None]; print("engel var", len(e), "nedeni söylenmiş", sum(e))
print("bağlam nakaratta da", pc(sum(k[8] for k in K)))
b = [k[9] for k in K]; o = [k[9] / k[10] for k in K]
q = lambda v: [round(x, 2) for x in st.quantiles(v, n=4)]
print("bağlam satırı", st.median(b), q(b), "pay", round(st.median(o), 2), q(o))
print("en az bir ayrıntı (geçmiş ya da sahne ya da üçüncü kişi)", pc(sum(1 for k in K if k[4] or k[5] or k[6])))
print("ben suçlu olanlar", [k[1] for k in K if k[2] == "ben"])
for a in ("BLOK3", "Poizi"):
    s = [k for k in K if k[0] == a]; print(a, "neden", sum(k[3] for k in s), "/", len(s), "geçmiş", sum(k[4] for k in s), "sahne", sum(k[5] for k in s), "üçüncü", sum(k[6] for k in s), "suçlu", dict(collections.Counter(k[2] for k in s)))
