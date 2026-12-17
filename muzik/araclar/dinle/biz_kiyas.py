"""Kendi kliplerimizi (kimliği BIZ ile başlayanlar) hit ortancalarıyla yan yana yaz.  python3 biz_kiyas.py olcum.jsonl [ek.jsonl ...]"""
import json, sys, statistics as st
rows = {}
for f in sys.argv[1:]:
    for l in open(f):
        r = json.loads(l); rows[r["id"]] = r
hit = [r for i, r in rows.items() if not i.startswith("BIZ")]
grp = [r for r in hit if 85 <= r["bpm"] <= 105]
biz = sorted(i for i in rows if i.startswith("BIZ"))
def q(v):
    v = sorted(x for x in v if x is not None)
    if not v: return "-"
    qs = st.quantiles(v, n=4) if len(v) > 3 else [v[0], st.median(v), v[-1]]
    return f"{st.median(v):.2f} ({qs[0]:.2f}–{qs[2]:.2f})"
ust = ["davul_db", "bas_db", "calgi_db", "vokal_db", "calgi_atak_sn"]
dav = ["kick_vurus", "trampet_vurus", "hat_vurus"]
vok = ["hece_sn", "hece_vurus", "nota_ortanca_vurus", "uzun_nota_pay", "uzun_nota_sure_pay", "aralik_ayni", "aralik_adim", "aralik_atlama",
       "ritim_tekrar_1olcu", "vokal_kaplama", "cumle_vurus", "sus_vurus", "carpma_10sn", "nota_hece", "bagli_gecis_pay", "nota_ici_cent"]
print(f"hit n={len(hit)}, 85-105 n={len(grp)}")
print("ölçü".ljust(22), "hit (hepsi)".ljust(22), "85-105 BPM".ljust(22), " ".join(b.replace("BIZ", "B")[:11].rjust(11) for b in biz))
for k in ust: print(k.ljust(22), q([r.get(k) for r in hit]).ljust(22), q([r.get(k) for r in grp]).ljust(22), " ".join(str(rows[b].get(k)).rjust(11) for b in biz))
for k in dav: print(k.ljust(22), q([r["davul"].get(k) for r in hit]).ljust(22), q([r["davul"].get(k) for r in grp]).ljust(22), " ".join(str(rows[b]["davul"].get(k)).rjust(11) for b in biz))
for k in vok: print(k.ljust(22), q([r["vok"].get(k) for r in hit]).ljust(22), q([r["vok"].get(k) for r in grp]).ljust(22), " ".join(str(rows[b]["vok"].get(k)).rjust(11) for b in biz))
for b in biz:
    d = rows[b]["davul"]; print(b, d["tip"], "K", d["K16"], "S", d["S16"], "H", d["H16"])
