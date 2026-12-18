"""read_asset / db ile gelen JSON parçalarından dosyayı kur.
Kullanım: python3 -I coz.py <çıktı klasörü> <kaydedilmiş araç çıktısı>...
Her girdide {"ad","mime","parca","toplam","sha256","b64"} biçiminde bir JSON nesnesi aranır
(aracın eklediği sarmalayıcı metin atlanır). Parçalar sıraya dizilir, birleştirilir, sha256 denetlenir."""
import sys, json, base64, hashlib, os, re

def nesne_bul(s):
    i = s.find('{"ad"')
    if i < 0: raise SystemExit("JSON nesnesi yok")
    return json.JSONDecoder().raw_decode(s[i:])[0]

def main():
    cikti, girdiler = sys.argv[1], sys.argv[2:]
    os.makedirs(cikti, exist_ok=True)
    gruplar = {}
    for g in girdiler:
        o = nesne_bul(open(g, encoding="utf-8").read())
        gruplar.setdefault((o.get("grup", ""), o["ad"]), []).append(o)
    for (grup, ad), ps in gruplar.items():
        ps.sort(key=lambda o: o["parca"])
        top = ps[0]["toplam"]
        if [p["parca"] for p in ps] != list(range(top)):
            print("EKSIK PARCA", ad, [p["parca"] for p in ps], "/", top); continue
        veri = b"".join(base64.b64decode(p["b64"]) for p in ps)
        h = hashlib.sha256(veri).hexdigest()
        beklenen = ps[0].get("sha256")
        guvenli = re.sub(r"[^A-Za-z0-9._-]", "_", os.path.basename(ad))[-80:] or "kayit"
        yol = os.path.join(cikti, (grup + "_" if grup else "") + guvenli)
        open(yol, "wb").write(veri)
        print(yol, len(veri), "bayt", ps[0].get("mime"), "sha256", "TAMAM" if beklenen in (None, h) else "UYUSMUYOR", h[:16])

main()
