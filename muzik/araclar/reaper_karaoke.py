"""Kayıtta söz ekranı: REAPER'ın çalma konumunu okuyup sözü hece hece yakan sayfa (prova sayfasındaki karaoke gibi).

REAPER'ın kendi web arayüzü sayfayı sunar ve çalma konumunu verir (/_/TRANSPORT). Sayfa bunu saniyede on kez sorar;
o anki satırı büyük, bir önceki ve sonrakini küçük yazar, heceyi zamanında yakar. Kayıtta geriye atlayışları sayıp
kaçıncı turda olduğunu gösterir. Satır öncesinde geri sayar.

Kullanım:
  python3 reaper_karaoke.py <sarki_klasoru> <cikti.html> [--kayma SN] [--ses YOL]
--kayma: altyapının başına eklenen sayım (sn); bütün zamanlar o kadar kayar.
--ses: sayfanın yanındaki altyapı dosyası (ör. Ses/altyapi_sol.mp3). Verilirse sayfa dosya olarak açıldığında (REAPER'sız)
altyapıyı kendisi çalar: Başlat (boşluk) ile çalar, sözü aynı biçimde yakar, her başlatışı bir tur sayar. Kayıt o sırada
başka bir programla alınır (Windows Ses Kaydedicisi, REAPER, Audacity); hizayı kayit_sec.py tara kendisi bulur.
REAPER ile: dosya REAPER'ın kaynak klasöründeki reaper_www_root/ içine konur ve Tercihler → Control/OSC/web'de
"Web browser interface" eklenir (varsayılan sayfa: bu dosyanın adı). Tarayıcıda http://localhost:<port>/ açılır.
"""
import json, os, sys

KUCUK = str.maketrans({"I": "ı", "İ": "i"})


def kucuk(c): return c.translate(KUCUK).lower()


def parcala(text, syl):
    """Satır metnini hecelere böler: [(parça, bas, son)]. Heceler metindeki harflerle eşleşmezse None."""
    parca, i = [], 0
    for h in syl:
        n = h["n"]; s, e = min(x[1] for x in n), max(x[2] for x in n); t = h["t"]; on = ""
        while i < len(text) and not text[i].isalpha(): on += text[i]; i += 1
        al = ""
        for c in t:
            if i < len(text) and kucuk(text[i]) == c: al += text[i]; i += 1
            elif i > 0 and kucuk(text[i - 1]) == c: continue              # söylerken ikizlenen ünsüz: "si-li" → "sil-li"
            else: return None
        parca.append([on + al, round(s, 3), round(e, 3)])
    if not parca: return None
    parca[-1][0] += text[i:]                                            # satır sonundaki noktalama
    return parca


def veri(sarki):
    Z = json.load(open(os.path.join(sarki, "zamanlama_orijinal.json"), encoding="utf-8"))
    T = json.load(open(os.path.join(sarki, "tanim.json"), encoding="utf-8"))
    spb = 60 / float(Z["bpm"]); L = []
    for x in Z["satirlar"]:
        p = parcala(x["text"], x["syl"])
        n = [y for h in x["syl"] for y in h["n"]]; s, e = min(y[1] for y in n), max(y[2] for y in n)
        L.append({"s": round(s, 3), "e": round(e, 3), "t": x["text"], "p": p or [[x["text"], round(s, 3), round(e, 3)]]})
    b, BOL = 0, []
    for s in T["SONG"]:
        BOL.append([s[1], round(b * 4 * spb, 3)]); b += s[2]
    return L, BOL


SAYFA = r"""<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Utanmasam · söz</title>
<style>
:root{color-scheme:dark}
html,body{height:100%}
body{margin:0;background:#0e0e10;color:#ece9e3;font:16px/1.3 -apple-system,BlinkMacSystemFont,"Segoe UI",system-ui,sans-serif;display:flex;flex-direction:column}
header{display:flex;justify-content:space-between;align-items:baseline;padding:16px 26px;color:#9b988f;font-size:17px;gap:16px}
#bolum{font-weight:600;color:#cfcac0}
#durum{font-variant-numeric:tabular-nums}
#durum.kayit{color:#ff5a52;font-weight:650}
main{flex:1;display:flex;flex-direction:column;justify-content:center;padding:0 6vw 4vh;gap:2.6vh}
.k{font-size:clamp(18px,3vw,40px);min-height:1.3em}
#onceki{color:#57554f}
#sonraki{color:#8f8b83}
#simdi{font-size:clamp(30px,5.4vw,84px);font-weight:680;line-height:1.18;min-height:2.4em;letter-spacing:-.01em}
#simdi span{color:#6d6a64}
#simdi span.g{color:#f6f2ea}
#simdi span.a{color:#ffcf5a}
#simdi.bekle span{color:#8f8b83}
#cubuk{height:6px;background:#242428;border-radius:3px;overflow:hidden}
#cubuk i{display:block;height:100%;width:0;background:#ffcf5a}
#geri{font-size:clamp(16px,2.2vw,30px);color:#ffcf5a;min-height:1.3em;font-variant-numeric:tabular-nums}
footer{padding:10px 26px 14px;color:#6c6962;font-size:13px}
#yerel{display:flex;align-items:center;gap:18px;padding:0 6vw 3vh;color:#9b988f;font-size:15px}
#yerel[hidden]{display:none}
#bas{font:inherit;font-size:22px;font-weight:650;padding:12px 26px;border-radius:12px;border:0;background:#ffcf5a;color:#1a1608;cursor:pointer}
#bas.calar{background:#3a3a40;color:#ece9e3}
#baglanti.yok{color:#ff8a80}
</style></head><body>
<header><span id="bolum">Utanmasam</span><span id="durum">■ duruyor</span></header>
<main>
<div class="k" id="onceki"></div>
<div id="simdi" class="bekle"></div>
<div id="cubuk"><i id="dol"></i></div>
<div class="k" id="sonraki"></div>
<div id="geri"></div>
</main>
<div id="yerel" hidden><button id="bas">▶ Başlat</button><span id="ipucu">Önce kaydı başlat, sonra buradan Başlat'a bas (boşluk tuşu da olur). Şarkı bitince kaydı durdur.</span></div>
<footer><span id="baglanti">REAPER'a bağlanıyor…</span> · Kayıt Ctrl+R (Mac ⌘R) · Dur: boşluk · Kaydet Ctrl+S (⌘S)</footer>
<script>
const L=__L__, BOL=__BOL__, SES=__SES__;
const $=id=>document.getElementById(id);
let poz=0, durum=0, zaman=performance.now(), tur=1, oncekiDurum=0, sonPoz=0, hata=0, ciz=-2;
function esc(s){return s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
async function sor(){
  try{
    const r=await fetch('/_/TRANSPORT',{cache:'no-store'}); const t=await r.text();
    const x=t.split('\n').find(l=>l.startsWith('TRANSPORT')); if(!x) throw 0;
    const f=x.split('\t'), d=+f[1], p=+f[2];
    if(d===5&&oncekiDurum!==5) tur=1;
    if(d===5&&p<sonPoz-2) tur++;
    oncekiDurum=d; sonPoz=p; durum=d; poz=p; zaman=performance.now(); hata=0;
    $('baglanti').textContent='REAPER bağlı'; $('baglanti').className='';
  }catch(e){ if(++hata>8){$('baglanti').textContent="REAPER'a bağlanılamadı: REAPER açık mı?"; $('baglanti').className='yok'} }
  setTimeout(sor,100);
}
function simdiki(){ return (durum===1||durum===5) ? poz+(performance.now()-zaman)/1000 : poz }   // REAPER'da 100 ms'de bir sorulan konumdan, yerelde ses öğesinin konumundan
function bul(p){ let c=-1; for(let i=0;i<L.length;i++){ if(p>=L[i].s-0.3&&p<=L[i].e+0.45) c=i } return c }
function sonrakiSatir(p){ for(let i=0;i<L.length;i++) if(L[i].s>p) return i; return -1 }
function satirHTML(i){ return L[i].p.map((h,k)=>`<span data-k="${k}">${esc(h[0])}</span>`).join('') }
function kare(){
  const p=simdiki(); let c=bul(p), bekle=false;
  if(c<0){ c=sonrakiSatir(p); bekle=true }
  if(c!==ciz){
    ciz=c;
    $('simdi').innerHTML = c>=0 ? satirHTML(c) : '';
    $('onceki').textContent = c>0 ? L[c-1].t : '';
    $('sonraki').textContent = c>=0&&c+1<L.length ? L[c+1].t : '';
  }
  $('simdi').className = bekle ? 'bekle' : '';
  if(c>=0){
    const sp=$('simdi').children; L[c].p.forEach((h,k)=>{ if(sp[k]) sp[k].className = bekle ? '' : (p>=h[2] ? 'g' : (p>=h[1]-0.04 ? 'a' : '')) });
    const ln=L[c]; $('dol').style.width = bekle ? '0%' : Math.max(0,Math.min(100,100*(p-ln.s)/(ln.e-ln.s)))+'%';
    const kalan=ln.s-p; $('geri').textContent = bekle&&kalan<6 ? (kalan>0.5 ? 'girişe '+Math.ceil(kalan)+' sn' : 'şimdi') : '';
  } else { $('dol').style.width='0%'; $('geri').textContent='' }
  let b=BOL[0][0]; for(const x of BOL) if(p>=x[1]-0.05) b=x[0]; $('bolum').textContent=b;
  const dk=Math.floor(p/60), sn=(p%60).toFixed(1).padStart(4,'0');
  $('durum').textContent = durum===5 ? `● KAYIT · ${tur}. tur · ${dk}:${sn}` : durum===1 ? (window.durumYazi?`${durumYazi()} · ${dk}:${sn}`:`▶ ${dk}:${sn}`) : `■ duruyor · ${dk}:${sn}`;
  $('durum').className = durum===5 ? 'kayit' : '';
  requestAnimationFrame(kare);
}
const YEREL = SES && location.protocol==='file:';
if(YEREL){
  const a=new Audio(SES); a.preload='auto'; tur=0;
  $('yerel').hidden=false; document.querySelector('footer').innerHTML='<span id="baglanti">Altyapıyı bu sayfa çalıyor (REAPER gerekmez) · Başlat/Durdur: boşluk</span>';
  const guncelle=()=>{ poz=a.currentTime; zaman=performance.now(); durum=a.paused?0:1;
    $('bas').textContent=a.paused?(a.currentTime>0.1&&!a.ended?'▶ Devam':'▶ Başlat'):'❚❚ Durdur'; $('bas').className=a.paused?'':'calar' };
  const dugme=()=>{ if(a.paused){ if(a.ended||a.currentTime<0.1){ a.currentTime=0; tur++ } a.play() } else a.pause() };
  $('bas').onclick=dugme;
  document.addEventListener('keydown',e=>{ if(e.code==='Space'){ e.preventDefault(); dugme() } });
  a.addEventListener('ended',()=>{ a.currentTime=0; $('ipucu').textContent=tur+'. tur bitti. Kaydı durdur; yeni tur için kaydı yeniden başlat ve Başlat\'a bas.' });
  a.addEventListener('error',()=>{ $('baglanti').textContent='Altyapı açılamadı: '+SES+' bu sayfanın yanında olmalı'; $('baglanti').className='yok' });
  ['play','pause','timeupdate','seeked','ended'].forEach(ev=>a.addEventListener(ev,guncelle));
  window.durumYazi=()=>`▶ ${tur}. tur`;
} else sor();
requestAnimationFrame(kare);
</script></body></html>
"""

def kaydir(L, BOL, d):
    for x in L:
        x["s"], x["e"] = round(x["s"] + d, 3), round(x["e"] + d, 3)
        for h in x["p"]: h[1], h[2] = round(h[1] + d, 3), round(h[2] + d, 3)
    for b in BOL: b[1] = round(b[1] + d, 3)
    if d > 0: BOL.insert(0, ["Sayım", 0.0])


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument("sarki"); ap.add_argument("cikti")
    ap.add_argument("--kayma", type=float, default=0.0); ap.add_argument("--ses", default="")
    A = ap.parse_args(); sys.argv = [sys.argv[0], A.sarki, A.cikti]
    L, BOL = veri(sys.argv[1])
    if A.kayma: kaydir(L, BOL, A.kayma)
    bozuk = [i for i, x in enumerate(L) if len(x["p"]) == 1 and len(x["t"].split()) > 1]
    html = SAYFA.replace("__L__", json.dumps(L, ensure_ascii=False)).replace("__BOL__", json.dumps(BOL, ensure_ascii=False)).replace("__SES__", json.dumps(A.ses))
    open(sys.argv[2], "w", encoding="utf-8").write(html)
    print(f"{sys.argv[2]}: {len(L)} satır, hecesi eşleşmeyen satır: {bozuk or 'yok'}")
