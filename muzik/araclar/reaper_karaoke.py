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
--gom: altyapının diskteki yolu. Verilirse altyapı sayfanın yanına (--ses ile aynı ad, .js) gömülür ve sayfa kaydı da alır:
"Mikrofonu aç" → "Kaydı başlat". Altyapı ve mikrofon aynı ses saatinden gider; kayıt altyapının ilk örneğiyle başlar
(tarayıcının bildirdiği çıkış ve giriş gecikmesi düşülür), sesi işlenmez (yankı/gürültü bastırma, otomatik seviye kapalı),
24 bit WAV olarak İndirilenler'e iner. Bölüm seçilirse yalnız o bölüm (ya da bölüm aralığı) kaydedilir: 2 ölçü önceden
çalmaya başlar, bölüm bitince 1 ölçü sonra durur; dosya adında bölüm, WAV yorumunda (ICMT) kaydın altyapıdaki başlangıcı yazar.
"Bitince aynı bölümü yeniden al" ile bölüm art arda kaydedilir. Adres #dongu ile açılırsa mikrofon yerine altyapı kaydedilir: hiza denemesi.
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
#yerel{display:flex;flex-direction:column;gap:12px;padding:0 6vw 3vh;color:#9b988f;font-size:15px}
#yerel[hidden],#yerel [hidden]{display:none}
.sira{display:flex;align-items:center;gap:16px;flex-wrap:wrap}
#yerel button{font:inherit;font-size:20px;font-weight:650;padding:11px 22px;border-radius:12px;border:0;background:#ffcf5a;color:#1a1608;cursor:pointer}
#yerel button.ikinci{background:#2c2c31;color:#ece9e3}
#yerel button.calar{background:#3a3a40;color:#ece9e3}
#yerel button:disabled{opacity:.35;cursor:default}
#kayitBas{background:#ff5a52!important;color:#fff!important}
#kayitBas.calar{background:#3a3a40!important}
#aygit{font:inherit;font-size:15px;background:#1c1c20;color:#ece9e3;border:1px solid #333;border-radius:8px;padding:7px 9px;max-width:340px}
#olcer{width:240px;height:12px;background:#242428;border-radius:6px;overflow:hidden}
#olcer i{display:block;height:100%;width:0;background:#5ad17a}
#tepe{font-variant-numeric:tabular-nums;min-width:12em}
#tepe.cok{color:#ff8a80;font-weight:650}
#turlar div{color:#cfcac0}
#turlar a{color:#ffcf5a}
.uyari{color:#ff8a80}
#bolSira label{display:flex;align-items:center;gap:8px}
#bolSira select{font:inherit;font-size:16px;background:#1c1c20;color:#ece9e3;border:1px solid #333;border-radius:8px;padding:8px 10px;max-width:420px}
#bolSira input{width:18px;height:18px;accent-color:#ffcf5a}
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
<div id="yerel" hidden>
<div class="sira" id="mikSira" hidden><button id="mik" class="ikinci">🎤 Mikrofonu aç</button><select id="aygit" hidden></select><div id="olcer"><i id="seviye"></i></div><span id="tepe"></span></div>
<div class="sira" id="bolSira"><label>Bölüm <select id="bolBas"></select></label><label id="bolSonEt">→ <select id="bolSon"></select></label><label id="tekrarEt" hidden><input type="checkbox" id="tekrar"> bitince aynı bölümü yeniden al</label></div>
<div class="sira"><button id="kayitBas" hidden disabled>● Kaydı başlat</button><button id="bas" class="ikinci">▶ Sadece dinle</button><span id="ipucu"></span></div>
<div id="turlar"></div>
</div>
<footer><span id="baglanti">REAPER'a bağlanıyor…</span> · Kayıt Ctrl+R (Mac ⌘R) · Dur: boşluk · Kaydet Ctrl+S (⌘S)</footer>
__SESJS__<script>
const L=__L__, BOL=__BOL__, SES=__SES__, OLCU=__OLCU__, SURUM=__SURUM__;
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
function simdiki(){ if(window.zamanFn) return zamanFn(); return (durum===1||durum===5) ? poz+(performance.now()-zaman)/1000 : poz }   // REAPER'da 100 ms'de bir sorulan konumdan, yerelde ses öğesinin konumundan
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
// Yerel kip: sayfa dosya olarak açıldı. Altyapıyı sayfa çalar. Ses/….js (altyapının kendisi) varsa kaydı da sayfa alır:
// altyapı ve mikrofon aynı AudioContext saatinden gider, kayıt altyapının ilk örneğiyle başlar (aygıt gecikmesi düşülür).
const KAYIT = YEREL && typeof ALTYAPI==='string' && !!navigator.mediaDevices && !!window.AudioWorkletNode;
const DONGU = location.hash==='#dongu';   // deneme: mikrofon yerine altyapının kendisi kaydedilir, hiza örneği örneğine sınanır
let kayit=null, bekleyen=null;
const kayitta=()=>kayit&&!kayit.bitti;
// Bölümler: sözü olan her bölüm (adı tekrarlanana sıra no). Bölüm kaydı bölümden 2 ölçü önce başlar, bittikten 1 ölçü sonra durur.
const BOLUMLER=[]; { const top={}, say={}; BOL.forEach(b=>top[b[0]]=(top[b[0]]||0)+1);
  const ascii=t=>t.replace(/[çÇğĞıİöÖşŞüÜ]/g,c=>({ç:'c',Ç:'C',ğ:'g',Ğ:'G',ı:'i',İ:'I',ö:'o',Ö:'O',ş:'s',Ş:'S',ü:'u',Ü:'U'}[c])).replace(/\s+/g,'-');
  for(let k=0;k<BOL.length;k++){ const [ad,t]=BOL[k], t2=k+1<BOL.length?BOL[k+1][1]:1e9;
    const sat=L.map((x,i)=>i).filter(i=>L[i].s>=t-0.3&&L[i].s<t2-0.3); if(!sat.length) continue;
    say[ad]=(say[ad]||0)+1; const tam=top[ad]>1?`${ad} ${say[ad]}`:ad;
    BOLUMLER.push({ad:tam,dosya:ascii(tam),bas:t,son:t2,ilk:sat[0],sonSatir:sat[sat.length-1]}) } }
const sure=sn=>Math.floor(sn/60)+':'+String(Math.floor(sn%60)).padStart(2,'0');
if(YEREL){
  const a=new Audio(SES); a.preload='auto'; tur=0;
  $('yerel').hidden=false; document.querySelector('footer').innerHTML='<span id="baglanti">Altyapıyı bu sayfa çalıyor (REAPER gerekmez)</span>';
  $('ipucu').textContent = KAYIT ? 'Önce "Mikrofonu aç", sonra "Kaydı başlat". Kayıt bitince dosya İndirilenler klasörüne iner.'
                                  : 'Önce kaydı başlat, sonra buradan Başlat\'a bas (boşluk tuşu da olur). Şarkı bitince kaydı durdur.';
  if(!KAYIT) $('bas').textContent='▶ Başlat';
  $('bolBas').innerHTML='<option value="tam">Tam şarkı</option>'+BOLUMLER.map((b,i)=>`<option value="${i}">${esc(b.ad)} · ${sure(b.bas)} · ${esc(L[b.ilk].t.slice(0,26))}…</option>`).join('');
  $('bolSon').innerHTML=BOLUMLER.map((b,i)=>`<option value="${i}">${esc(b.ad)}</option>`).join('');
  let altyapi=null, dp=null;
  function pencere(){ const dur=(altyapi&&altyapi.duration)||(isFinite(a.duration)&&a.duration>0?a.duration:1e9), v=$('bolBas').value;
    if(v==='tam') return {pb:0,pe:dur,ad:'Tam',etiket:'Tam şarkı'};
    const i=+v, j=Math.max(i,+$('bolSon').value), A=BOLUMLER[i], Z=BOLUMLER[j];
    const pb=Math.max(0,Math.min(A.bas,L[A.ilk].s)-2*OLCU), pe=Math.min(dur,Math.max(Z.son,L[Z.sonSatir].e+0.5)+OLCU);
    return {pb,pe,ad:i===j?A.dosya:A.dosya+'_'+Z.dosya,etiket:i===j?A.ad:A.ad+' → '+Z.ad} }
  function secim(){ const v=$('bolBas').value; $('bolSonEt').hidden=v==='tam';
    if(v!=='tam'&&+$('bolSon').value<+v) $('bolSon').value=v;
    if(!a.paused) a.pause(); dp=null; if(!kayitta()){ poz=pencere().pb; zaman=performance.now(); durum=0; guncelle() } }
  $('bolBas').onchange=()=>{ if(+$('bolBas').value>=0) $('bolSon').value=$('bolBas').value; secim() }; $('bolSon').onchange=secim;
  $('bolSonEt').hidden=true;
  function guncelle(){ if(kayitta()) return; if(dp||!a.paused){ poz=a.currentTime; zaman=performance.now() } durum=a.paused?0:1;
    $('bas').textContent=a.paused?(dp?'▶ Devam':(KAYIT?'▶ Sadece dinle':'▶ Başlat')):'❚❚ Durdur'; $('bas').classList.toggle('calar',!a.paused) }
  const dinle=()=>{ if(kayitta()) return; if(a.paused){ if(!dp||a.ended){ dp=pencere(); a.currentTime=dp.pb; tur++ } a.play() } else a.pause() };
  a.addEventListener('timeupdate',()=>{ if(dp&&!a.paused&&a.currentTime>=dp.pe-0.05){ a.pause(); dp=null; guncelle() } });
  $('bas').onclick=dinle;
  a.addEventListener('ended',()=>{ dp=null; if(!KAYIT) $('ipucu').textContent=tur+'. tur bitti. Kaydı durdur; yeni tur için kaydı yeniden başlat ve Başlat\'a bas.' });
  a.addEventListener('error',()=>{ $('baglanti').textContent='Altyapı açılamadı: '+SES+' bu sayfanın yanında olmalı'; $('baglanti').className='yok' });
  ['play','pause','timeupdate','seeked','ended'].forEach(ev=>a.addEventListener(ev,guncelle));
  window.durumYazi=()=>KAYIT?'▶ dinleme':`▶ ${tur}. tur`;
  document.querySelectorAll('#yerel button').forEach(b=>b.addEventListener('click',()=>b.blur()));

  let ctx=null, akis=null, kaynak=null, isci=null, tepeTut=0, tepeZaman=0; const sayac={};
  const ISCI=`class K extends AudioWorkletProcessor{constructor(){super();this.b=new Float32Array(2048);this.z=new Float32Array(128);this.n=0;this.f=0;this.pk=0}
process(g){const c=(g[0]&&g[0][0])||this.z;if(this.n===0)this.f=currentFrame;
for(let i=0;i<c.length;i++){const v=c[i];this.b[this.n+i]=v;const m=v<0?-v:v;if(m>this.pk)this.pk=m}this.n+=c.length;
if(this.n>=2048){this.port.postMessage({f:this.f,d:this.b,pk:this.pk},[this.b.buffer]);this.b=new Float32Array(2048);this.n=0;this.pk=0}return true}}
registerProcessor('kaydedici',K)`;
  const db=x=>x>1e-6?20*Math.log10(x):-120;
  function parca(e){
    const {f,d,pk}=e.data, t=performance.now();
    if(pk>=tepeTut||t-tepeZaman>1500){ tepeTut=pk; tepeZaman=t }
    const g=db(pk); $('seviye').style.width=Math.max(0,Math.min(100,(g+60)/60*100))+'%';
    $('seviye').style.background = pk>0.89?'#ff5a52':pk>0.5?'#ffcf5a':'#5ad17a';
    const gt=db(tepeTut); $('tepe').textContent = tepeTut<0.003 ? 'ses gelmiyor' : `en yüksek ${gt.toFixed(0)} dB` + (tepeTut>0.89?' · çok yüksek, kıs':tepeTut<0.06?' · düşük, aç':'');
    $('tepe').className = tepeTut>0.89||tepeTut<0.003 ? 'cok' : '';
    const k=kayit; if(!k||k.kapandi) return;
    if(f+d.length>k.bas) k.parcalar.push([f,d]);
    if(f>=k.bas&&pk>k.tepe) k.tepe=pk;
    if(k.son&&f+d.length>=k.son){ k.kapandi=true; wavYap(k) }
  }
  async function mikAc(){
    try{
      $('mik').disabled=true; $('ipucu').textContent='Mikrofon açılıyor…';
      if(!ctx){ ctx=new AudioContext({latencyHint:'interactive'});
        try{ await ctx.audioWorklet.addModule('data:text/javascript;charset=utf-8,'+encodeURIComponent(ISCI)) }   // dosyadan açılan sayfada blob: yüklenmiyor, data: yükleniyor
        catch(e){ await ctx.audioWorklet.addModule(URL.createObjectURL(new Blob([ISCI],{type:'text/javascript'}))) }
        isci=new AudioWorkletNode(ctx,'kaydedici',{numberOfInputs:1,numberOfOutputs:1,outputChannelCount:[1],channelCount:1,channelCountMode:'explicit'});
        const sus=ctx.createGain(); sus.gain.value=0; isci.connect(sus).connect(ctx.destination); isci.port.onmessage=parca }
      await ctx.resume();
      if(akis) akis.getTracks().forEach(t=>t.stop()); if(kaynak) kaynak.disconnect();
      const id=$('aygit').value;
      akis=await navigator.mediaDevices.getUserMedia({audio:{deviceId:id?{exact:id}:undefined,echoCancellation:false,noiseSuppression:false,autoGainControl:false,voiceIsolation:false}});
      kaynak=ctx.createMediaStreamSource(akis); if(!DONGU) kaynak.connect(isci);
      const sec=akis.getAudioTracks()[0].getSettings().deviceId;
      const ay=(await navigator.mediaDevices.enumerateDevices()).filter(d=>d.kind==='audioinput'&&d.deviceId!=='default'&&d.deviceId!=='communications');
      $('aygit').innerHTML=ay.map(d=>`<option value="${esc(d.deviceId)}"${d.deviceId===sec?' selected':''}>${esc(d.label||'Mikrofon')}</option>`).join('');
      $('aygit').hidden=ay.length<2;
      if(!altyapi){ $('ipucu').textContent='Altyapı hazırlanıyor…';
        const s=atob(ALTYAPI), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
        altyapi=await ctx.decodeAudioData(u.buffer) }
      $('mik').textContent='🎤 Mikrofon açık'; $('kayitBas').disabled=false;
      secim(); $('ipucu').textContent='Söyle, göstergeye bak: en yüksek yerde sarıya çıksın, kırmızıya çıkmasın. Sonra "Kaydı başlat" (boşluk).';
    }catch(err){
      $('mik').disabled=false; $('mik').textContent='🎤 Mikrofonu aç';
      $('ipucu').innerHTML='<span class="uyari">Mikrofon açılamadı ('+esc(err.name||String(err))+'). Adres çubuğundaki mikrofon simgesinden izin ver, mikrofon takılı mı bak, sonra yeniden dene.</span>';
    }
  }
  function gecikmeler(){ const tr=akis.getAudioTracks()[0].getSettings();
    const cikis=(ctx.baseLatency||0)+(ctx.outputLatency||0), giris=tr.latency||0; return DONGU?{cikis:0,giris:0}:{cikis,giris} }
  function kayitBaslat(){
    if(kayitta()||!altyapi) return;
    if(bekleyen){ clearTimeout(bekleyen); bekleyen=null }
    a.pause(); dp=null;
    const sr=ctx.sampleRate, G=gecikmeler(), P=pencere();
    const src=ctx.createBufferSource(); src.buffer=altyapi; src.connect(ctx.destination); if(DONGU) src.connect(isci);
    const t0=ctx.currentTime+0.3; src.start(t0,P.pb); src.stop(t0+(P.pe-P.pb));
    tur=sayac[P.ad]=(sayac[P.ad]||0)+1;
    kayit={src,t0,sr,G,tur,P,bas:Math.round((t0+G.cikis+G.giris)*sr),son:0,parcalar:[],tepe:0,bitti:false,kapandi:false};
    src.onended=()=>kayitBitir(true);
    window.zamanFn=()=>Math.max(0,ctx.currentTime-t0-G.cikis)+P.pb; durum=5;
    $('bolBas').disabled=true; $('bolSon').disabled=true;
    $('kayitBas').textContent='■ Kaydı bitir'; $('kayitBas').classList.add('calar'); $('bas').disabled=true; $('mik').disabled=true; $('aygit').disabled=true;
    $('ipucu').textContent='Kayıtta. Bitince kendiliğinden kaydeder. Yarıda kesmek için boşluk.';
  }
  function kayitBitir(tamam){
    const k=kayit; if(!k||k.bitti) return; k.bitti=true; k.tamam=tamam;
    k.src.onended=null; if(!tamam) try{ k.src.stop() }catch(e){}
    k.son=Math.round((ctx.currentTime+k.G.cikis+k.G.giris+(tamam?0.5:0))*k.sr);
    window.zamanFn=null; durum=0; poz=k.P.pb; zaman=performance.now();
    $('kayitBas').textContent='● Kaydı başlat'; $('kayitBas').classList.remove('calar'); $('kayitBas').disabled=true;
    $('ipucu').textContent='Kaydediliyor…';
    setTimeout(()=>{ if(!k.kapandi){ k.kapandi=true; wavYap(k) } },4000);
  }
  function wav24(x,sr,yorum){
    const n=x.length, veri=n*3, ic=new TextEncoder().encode(yorum+'\0'), icp=ic.length+(ic.length&1), list=4+8+icp;
    const b=new ArrayBuffer(12+24+8+list+8+veri+(veri&1)), v=new DataView(b), u8=new Uint8Array(b); let o=0;
    const s4=t=>{for(let i=0;i<4;i++)u8[o++]=t.charCodeAt(i)}, u32=y=>{v.setUint32(o,y,true);o+=4}, u16=y=>{v.setUint16(o,y,true);o+=2};
    s4('RIFF');u32(b.byteLength-8);s4('WAVE');s4('fmt ');u32(16);u16(1);u16(1);u32(sr);u32(sr*3);u16(3);u16(24);
    s4('LIST');u32(list);s4('INFO');s4('ICMT');u32(ic.length);u8.set(ic,o);o+=icp;
    s4('data');u32(veri);
    for(let i=0;i<n;i++){ let q=Math.round((x[i]>1?1:x[i]<-1?-1:x[i])*8388607); if(q<0)q+=16777216; u8[o++]=q&255;u8[o++]=(q>>8)&255;u8[o++]=(q>>16)&255 }
    return new Blob([b],{type:'audio/wav'});
  }
  function wavYap(k){
    const n=Math.max(0,k.son-k.bas), x=new Float32Array(n);
    for(const [f,d] of k.parcalar){ const i0=f-k.bas; for(let j=Math.max(0,-i0);j<d.length&&i0+j<n;j++) x[i0+j]=d[j] }
    k.parcalar=null;
    const y=`Utanmasam kayit; bolum=${k.P.ad}; ornek 0 = altyapi_sol t=${k.P.pb.toFixed(4)} sn; cikis_gecikme=${k.G.cikis.toFixed(4)} giris_gecikme=${k.G.giris.toFixed(4)} sr=${k.sr}${SURUM?'; surum='+SURUM:''}`;
    const url=URL.createObjectURL(wav24(x,k.sr,y)), d=new Date(), hm=String(d.getHours()).padStart(2,'0')+String(d.getMinutes()).padStart(2,'0');
    const ad=`Utanmasam_${k.P.ad}_tur${k.tur}${k.tamam?'':'_yarim'}_${hm}.wav`;
    const el=document.createElement('a'); el.href=url; el.download=ad; document.body.appendChild(el); el.click(); el.remove();

    const uy = k.tepe>0.98 ? ' <span class="uyari">· kırpıldı, mikrofonu biraz kıs</span>' : k.tepe<0.06 ? ' <span class="uyari">· çok kısık, mikrofonu aç</span>' : '';
    $('turlar').insertAdjacentHTML('beforeend',`<div>✓ ${esc(k.P.etiket)} · ${k.tur}. tur${k.tamam?'':' (yarım)'} · ${sure(n/k.sr)} · <a href="${url}" download="${ad}">${ad}</a>${uy}</div>`);
    window.sonKayit={ad,n,sr:k.sr,tepe:k.tepe,G:k.G,pb:k.P.pb};
    $('kayitBas').disabled=false; $('bas').disabled=false; $('mik').disabled=false; $('aygit').disabled=false; $('bolBas').disabled=false; $('bolSon').disabled=false;
    $('ipucu').textContent=`${k.P.etiket}: ${k.tur}. tur kaydedildi (İndirilenler). Yeni tur için "Kaydı başlat".`;
    if(k.tamam&&$('tekrar').checked){ $('ipucu').textContent+=' 2 sn sonra yeniden başlıyor; durdurmak için boşluk.';
      bekleyen=setTimeout(()=>{ bekleyen=null; if(!kayitta()) kayitBaslat() },2000) }
  }
  if(KAYIT){
    $('mikSira').hidden=false; $('kayitBas').hidden=false; $('tekrarEt').hidden=false;
    $('mik').onclick=mikAc; $('aygit').onchange=mikAc;
    $('kayitBas').onclick=()=>kayitta()?kayitBitir(false):kayitBaslat();
    window.addEventListener('beforeunload',e=>{ if(kayitta()){ e.preventDefault(); e.returnValue='' } });
  }
  document.addEventListener('keydown',e=>{ if(e.code!=='Space'||e.target.tagName==='SELECT') return; e.preventDefault();
    if(bekleyen){ clearTimeout(bekleyen); bekleyen=null; $('ipucu').textContent='Durdu. Yeni tur için "Kaydı başlat".' } else if(kayitta()) kayitBitir(false); else if(!a.paused) a.pause(); else if(KAYIT&&altyapi&&!$('kayitBas').disabled) kayitBaslat(); else dinle() });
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
    ap.add_argument("--surum", default="", help="kaydın WAV yorumuna (ICMT) yazılır: hangi düzenin altyapısıyla alındığı (ör. duzen2)")
    ap.add_argument("--gom", default="", help="altyapı dosyası (diskteki yol): sayfanın yanına --ses ile aynı adda .js olarak gömülür; sayfa kaydı da alır")
    A = ap.parse_args(); sys.argv = [sys.argv[0], A.sarki, A.cikti]
    L, BOL = veri(sys.argv[1])
    olcu = round(4 * 60 / float(json.load(open(os.path.join(sys.argv[1], "zamanlama_orijinal.json"), encoding="utf-8"))["bpm"]), 4)
    if A.kayma: kaydir(L, BOL, A.kayma)
    bozuk = [i for i, x in enumerate(L) if len(x["p"]) == 1 and len(x["t"].split()) > 1]
    html = SAYFA.replace("__L__", json.dumps(L, ensure_ascii=False)).replace("__BOL__", json.dumps(BOL, ensure_ascii=False)).replace("__SES__", json.dumps(A.ses)).replace("__OLCU__", str(olcu)).replace("__SURUM__", json.dumps(A.surum)).replace("__SESJS__", f'<script src="{os.path.splitext(A.ses)[0]}.js"></script>\n' if A.gom else "")
    open(sys.argv[2], "w", encoding="utf-8").write(html)
    if A.gom:
        import base64
        js = os.path.join(os.path.dirname(os.path.abspath(sys.argv[2])), os.path.splitext(A.ses)[0] + ".js")
        open(js, "w", encoding="ascii").write('window.ALTYAPI="' + base64.b64encode(open(A.gom, "rb").read()).decode() + '";\n')
        print(f"{js}: altyapı gömüldü ({os.path.getsize(js) // 1024} KB)")
    print(f"{sys.argv[2]}: {len(L)} satır, hecesi eşleşmeyen satır: {bozuk or 'yok'}")
