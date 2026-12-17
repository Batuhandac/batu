"""olcum.jsonl'ü özetler: hitlerin ortancası ve çeyrekleri, bizim kesitler yan yana."""
import sys, json, statistics as st, collections
rows = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8")]
biz = [r for r in rows if r["id"].startswith("BIZ")]; hit = [r for r in rows if not r["id"].startswith("BIZ")]
def get(r, k):
    for src in (r, r.get("davul") or {}, r.get("vok") or {}):
        if k in src and isinstance(src[k], (int, float)): return src[k]
    return None
def q(v):
    v = sorted(v); n = len(v)
    if n < 4: return "-"
    return f"{st.median(v):.2f} ({v[n // 4]:.2f}–{v[(3 * n) // 4]:.2f})"
KEYS = ["davul_db", "bas_db", "calgi_db", "vokal_db", "kick_vurus", "trampet_vurus", "hat_vurus", "hat_hizli_pay", "kick_senkop", "dort_dortluk_kick", "dembow",
        "bas_60alti", "bas_kayma_pay", "bas_nota_degisim_vurus", "calgi_atak_sn", "calgi_vurmali_pay", "calgi_agirlik_hz",
        "vokal_kaplama", "cumle_vurus", "sus_vurus", "hece_sn", "hece_vurus", "nota_hece", "nota_ortanca_vurus", "uzun_nota_pay", "uzun_nota_sure_pay", "en_uzun_nota_vurus",
        "ses_araligi_ys", "ortanca_nota_midi", "aralik_ayni", "aralik_adim", "aralik_atlama", "aralik_buyuk", "nota_ici_cent", "alttan_giris_pay", "carpma_10sn", "bagli_gecis_pay",
        "cumle_inen_pay", "cumle_inis_ys", "son_nota_kat", "cumle_basi_1de", "cumle_basi_auftakt", "cumle_basi_sonra", "hece_vurusta", "hece_arada8", "hece_16lik", "hece_sapma_ms",
        "ritim_tekrar_1olcu", "ritim_tekrar_2olcu", "nota_vurusta", "nota_arada8", "nota_16lik", "nota_sapma_ms", "nota_ritim_tekrar_1olcu", "nota_ritim_tekrar_2olcu", "nota_olcu_basi"]
def vokalli(r): return isinstance(r.get("vok"), dict) and "hece_sn" in r["vok"]
groups = collections.OrderedDict()
groups["hepsi"] = hit
groups["melodik"] = [r for r in hit if vokalli(r) and r["vok"]["hece_sn"] < 3.3]
groups["85-105"] = [r for r in hit if 85 <= r["bpm"] <= 105]
groups["referans4"] = [r for r in hit if r.get("set") and "referans" in r["set"]]
print("n:", {k: len(v) for k, v in groups.items()}, "biz:", [r["id"] for r in biz])
print(f"{'ölçü':26s} | " + " | ".join(f"{k:22s}" for k in groups) + " | " + " | ".join(r["id"][4:] for r in biz))
for k in KEYS:
    cells = [q([get(r, k) for r in g if get(r, k) is not None]) for g in groups.values()]
    b = [get(r, k) for r in biz]
    print(f"{k:26s} | " + " | ".join(f"{c:22s}" for c in cells) + " | " + " | ".join("-" if x is None else f"{x:.2f}" for x in b))
tip = collections.Counter((r.get("davul") or {}).get("tip", "davul yok") for r in hit)
print("\ndavul tipi:", dict(tip))
for name, g in groups.items():
    print(name, dict(collections.Counter((r.get("davul") or {}).get("tip", "davul yok").split(" + ")[0] for r in g)))
