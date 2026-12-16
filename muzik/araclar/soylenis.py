"""Yazılan Türkçe sözü ağızdan çıktığı haline çevirir ve heceyi ona göre sayar.

Söz doğru yazımla yazılır ("bir şey diyecektin"), ama şarkıda "bi şey dicektin" diye söylenir.
Melodi ağızdan çıkan heceye kurulur; bu yüzden hece sayısı yazılıştan değil söylenişten hesaplanır.

Kullanım: python3 soylenis.py "Bir şey diyecektin"   ya da   python3 soylenis.py < sozler.txt
Kurallar şarkılarda en sık duyulan kısaltmalar; söyleyen kişi kendi ağzına göre değiştirebilir.
"""
import re, sys

UNLU = "aeıioöuüâîû"
KURALLAR = [
    (r"\bhiçbir\b", "hiçbi"),
    (r"\bbir\b", "bi"),
    (r"\bne yapayım\b", "napayım"), (r"\bne yapıyorsun\b", "napıyosun"), (r"\bne yapalım\b", "napalım"),
    (r"\bne oldu\b", "n'oldu"), (r"\bne olur\b", "n'olur"), (r"\bne olursun\b", "n'olursun"),
    (r"\bdeğil mi\b", "di mi"),
    (r"\b(d|y)iyecek", r"\1icek"),                   # diyecek -> dicek, yiyecek -> yicek
    (r"\b(d|y)iyeceğ", r"\1iceğ"),
    (r"eyecek", "icek"), (r"ayacak", "ıcak"),        # söyleyecek -> söylicek, anlayacak -> anlıcak
    (r"eyeceğ", "iceğ"), (r"ayacağ", "ıcağ"),
    (r"acağım\b", "ıcam"), (r"eceğim\b", "icem"),    # yapacağım -> yapıcam, gideceğim -> gidicem
    (r"\bdakika", "dakka"),
    (r"yorum\b", "yom"), (r"yorsun\b", "yosun"), (r"yor\b", "yo"),   # diyorum -> diyom, yazıyor -> yazıyo
]

def kucuk(t): return t.replace("I", "ı").replace("İ", "i").lower()

def soyle(t):
    s = kucuk(t)
    for a, b in KURALLAR: s = re.sub(a, b, s)
    return s

def hece(t): return sum(1 for c in kucuk(t) if c in UNLU)

if __name__ == "__main__":
    satirlar = sys.argv[1:] or [l.rstrip("\n") for l in sys.stdin]
    for l in satirlar:
        if not l.strip() or l.startswith("["): print(l); continue
        print(f"{hece(soyle(l)):>3} hece (yazılışta {hece(l):>2})  {l}  →  {soyle(l)}")
