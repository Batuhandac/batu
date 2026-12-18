{
/* Ses ve hikâye gönderme. Ses dosyası base64 olarak JSON parçalarına sarılır (depo ses türü kabul etmiyor),
   her parça ayrı bir varlık olarak yüklenir; "gonderiler" koleksiyonuna bir dizin satırı yazılır. */
const $=id=>document.getElementById(id);
const C=self.claude;
const yetenek=ad=>{try{return C&&typeof C.use==='function'?Promise.resolve(C.use(ad)).catch(()=>null):Promise.resolve(null)}catch(e){return Promise.resolve(null)}};
const assetsP=yetenek('assets'),dbP=yetenek('db');
const MB=1048576,PARCA=2250*1024,ASIL_SINIR=8*MB,UST_SINIR=30*MB,OKUMA_SINIR=150*MB,DOLGU_ALT=240000,WAV_HZ=32000;
const bekle=ms=>new Promise(r=>setTimeout(r,ms));
const boyutYaz=n=>n<MB?Math.max(1,Math.round(n/1024))+' KB':(n/MB).toFixed(1).replace('.',',')+' MB';
const sureYaz=t=>isFinite(t)&&t>0?Math.floor(t/60)+':'+String(Math.floor(t%60)).padStart(2,'0'):'';
const kimlik=on=>on+Date.now().toString(36)+Math.random().toString(36).slice(2,6);
const HATA={too_large:'Dosya çok büyük.',quota_or_state:'Sayfanın alanı dolu ya da şu an yazılamıyor.',rate_limited:'Çok sık denendi; biraz bekle.',upstream_auth:'Oturum doğrulanamadı; sayfayı yenile.',not_granted:'Bu görünümde yükleme izni yok.',capability_disabled:'Bu görünümde yükleme kapalı.',capability_removed:'Bu görünümde yükleme kapalı.',unsupported_type:'Alan bu dosya türünü kabul etmedi.',invalid_request:'Dosya okunamadı ya da boş.'};
const hataYaz=e=>{const k=e&&e.code,m=e&&e.message;return (HATA[k]||'Gönderilemedi.')+(m?' ('+m+')':'')};
const KAPALI='Bu görünümde yükleme kapalı. Sayfayı kendi Claude hesabınla aç; olmazsa sohbete yaz.';
function durumYaz(el,metin,hata){el.textContent=metin;el.classList.toggle('hata',!!hata)}
function b64(u8){let s='';for(let i=0;i<u8.length;i+=0x8000)s+=String.fromCharCode.apply(null,u8.subarray(i,i+0x8000));return btoa(s)}
async function sha256(buf){try{const h=await crypto.subtle.digest('SHA-256',buf);return [...new Uint8Array(h)].map(x=>x.toString(16).padStart(2,'0')).join('')}catch(e){return null}}
function dolgu(n){if(n<=0)return '';const u=new Uint8Array(Math.ceil(n*3/4));
 try{for(let i=0;i<u.length;i+=65536)crypto.getRandomValues(u.subarray(i,i+65536))}catch(e){for(let i=0;i<u.length;i++)u[i]=Math.random()*256|0}
 return b64(u)}
async function yukle(assets,nesne){
 const blob=new Blob([JSON.stringify(nesne)],{type:'application/json'});
 try{return await assets.upload(blob,{type:'application/json'})}
 catch(e){if(e&&e.code==='store_unavailable'){await bekle(1500);return await assets.upload(blob,{type:'application/json'})}throw e}
}
async function wavYap(buf){
 const AC=self.AudioContext||self.webkitAudioContext,OC=self.OfflineAudioContext||self.webkitOfflineAudioContext;
 if(!AC||!OC)throw new Error('ses çözücü yok');
 const ac=new AC();let ab;
 try{ab=await new Promise((res,rej)=>{const p=ac.decodeAudioData(buf.slice(0),res,rej);if(p&&p.catch)p.catch(rej)})}
 finally{try{ac.close()}catch(e){}}
 if(!ab||!ab.length)throw new Error('ses yok');
 const n=Math.max(1,Math.ceil(ab.duration*WAV_HZ)),off=new OC(1,n,WAV_HZ),src=off.createBufferSource();
 src.buffer=ab;src.connect(off.destination);src.start();
 const x=(await off.startRendering()).getChannelData(0);
 const out=new ArrayBuffer(44+x.length*2),v=new DataView(out);
 const yaz=(o,s)=>{for(let i=0;i<s.length;i++)v.setUint8(o+i,s.charCodeAt(i))};
 yaz(0,'RIFF');v.setUint32(4,36+x.length*2,true);yaz(8,'WAVE');yaz(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);
 v.setUint32(24,WAV_HZ,true);v.setUint32(28,WAV_HZ*2,true);v.setUint16(32,2,true);v.setUint16(34,16,true);yaz(36,'data');v.setUint32(40,x.length*2,true);
 for(let i=0;i<x.length;i++){const s=Math.max(-1,Math.min(1,x[i]));v.setInt16(44+i*2,s<0?s*32768:s*32767,true)}
 return out;
}

/* ---- gönderilenler listesi ---- */
let uzak=null,yerel=[],silOnay=null,silinen=null;
function satirlar(){const g=new Set((uzak||[]).map(x=>x.id));return [...yerel.filter(x=>!g.has(x.id)),...(uzak||[])]}
function ciz(){
 const ul=$('gonList'),S=satirlar();ul.textContent='';$('gonBos').hidden=S.length>0;
 for(const g of S){
  const li=document.createElement('li'),bilgi=document.createElement('div'),b=document.createElement('b'),sp=document.createElement('span');
  bilgi.className='bilgi';
  if(g.tur==='hikaye'){const m=String(g.metin||'');b.textContent='Hikâye: '+(m.length>70?m.slice(0,70)+'…':m)}
  else b.textContent='Ses: '+String(g.ad||'kayıt');
  let z='';try{const d=new Date(g.zaman);if(!isNaN(d))z=d.toLocaleString('tr-TR',{day:'numeric',month:'long',hour:'2-digit',minute:'2-digit'})}catch(e){}
  const par=[];if(g.tur!=='hikaye'){if(g.boyut>0)par.push(boyutYaz(+g.boyut));const s=sureYaz(+g.sure);if(s)par.push(s)}
  if(z)par.push(z);par.push(g.durum==='alindi'?'Claude aldı':'Gönderildi');
  sp.textContent=par.join(' · ');bilgi.append(b,sp);li.append(bilgi);
  const sil=document.createElement('button');sil.type='button';
  sil.textContent=silinen===g.id?'Siliniyor…':silOnay===g.id?'Emin misin? Sil':'Sil';sil.disabled=silinen===g.id;
  sil.addEventListener('click',()=>{if(silOnay!==g.id){silOnay=g.id;ciz();return}silOnay=null;sil1(g)});
  li.append(sil);
  if(g.cevap){const c=document.createElement('p');c.className='cvp';c.textContent='Claude: '+String(g.cevap);li.append(c)}
  ul.append(li);
 }
}
async function sil1(g){
 silinen=g.id;ciz();
 try{
  const assets=await assetsP,ids=(Array.isArray(g.parcalar)?g.parcalar:[]).filter(x=>typeof x==='string'&&/^[A-Za-z0-9_-]{8,64}$/.test(x));
  if(ids.length&&!assets)throw {code:'not_granted'};
  for(const id of ids)await assets.delete(id);
  const db=await dbP;if(db&&uzak&&uzak.some(x=>x.id===g.id))await db.doc('gonderiler/'+g.id).delete();
  yerel=yerel.filter(x=>x.id!==g.id);durumYaz($('gonNot'),'Silindi.');
 }catch(e){durumYaz($('gonNot'),'Silinemedi. '+hataYaz(e),true)}
 finally{silinen=null;ciz()}
}
async function listeyeYaz(id,kayit){
 const db=await Promise.race([dbP,bekle(8000).then(()=>null)]);
 if(db){try{await db.doc('gonderiler/'+id).set(kayit);return true}catch(e){}}
 yerel.unshift(Object.assign({id},kayit));ciz();return false;
}
dbP.then(db=>{
 if(!db)return;
 const zam=setTimeout(()=>durumYaz($('gonNot'),'Liste şu an okunamıyor; gönderdiklerin yine de ulaşır.'),10000);
 try{db.collection('gonderiler').orderBy('zaman','desc').limit(50).onSnapshot(s=>{
   if(!s.metadata||!s.metadata.fromCache){clearTimeout(zam);if($('gonNot').textContent.startsWith('Liste'))durumYaz($('gonNot'),'')}
   uzak=s.docs.map(d=>Object.assign({id:d.id},d.data()));ciz()},
  e=>{clearTimeout(zam);durumYaz($('gonNot'),'Liste okunamadı; gönderdiklerin yine de ulaşır.')})}catch(e){clearTimeout(zam)}
});

/* ---- ses ---- */
let sec=null,is=null,mesgul=false;
const sesBtn=$('sesGonder'),sesDur=$('sesDurum'),on=$('sesOn');
function sesBilgi(){if(!sec)return;const s=sureYaz(sec.sn);$('sesAd').textContent=(sec.dosya.name||'kayıt')+' · '+boyutYaz(sec.dosya.size)+(s?' · '+s:'')}
$('sesDosya').addEventListener('change',e=>{
 const f=e.target.files&&e.target.files[0];if(!f)return;
 if(sec&&sec.url)try{URL.revokeObjectURL(sec.url)}catch(x){}
 sec={dosya:f,url:null,sn:0};is=null;
 try{sec.url=URL.createObjectURL(f);on.src=sec.url;on.hidden=false}catch(x){on.hidden=true}
 sesBilgi();sesBtn.disabled=mesgul||!f.size;durumYaz(sesDur,f.size?'Dinleyip kontrol et, sonra "Gönder"e bas.':'Dosya boş görünüyor.',!f.size);
});
on.addEventListener('loadedmetadata',()=>{if(sec&&isFinite(on.duration)){sec.sn=on.duration;sesBilgi()}});
on.addEventListener('error',()=>{on.hidden=true;if(sec)durumYaz(sesDur,'Önizleme açılmadı; yine de gönderebilirsin.')});
{const au=$('au');if(au)au.addEventListener('play',()=>on.pause())}
on.addEventListener('play',()=>{const au=$('au');if(au)au.pause();document.querySelectorAll('.ab audio').forEach(a=>a.pause())});
async function hazirla(dosya){
 if(dosya.size>OKUMA_SINIR)throw {code:'too_large',message:'en çok 150 MB; yalnız nakaratı kaydet'};
 durumYaz(sesDur,'Dosya okunuyor…');
 let buf=await dosya.arrayBuffer(),ad=dosya.name||'kayit',mime=dosya.type||'application/octet-stream',asilAd=null,asilBoyut=null,ayrilmadi=false;
 const video=/^video\//.test(dosya.type)||(!dosya.type&&/\.(mov|m4v|mkv|avi)$/i.test(ad));
 if(video||dosya.size>ASIL_SINIR){
  durumYaz(sesDur,'Ses ayrılıyor…');
  let wav=null;try{wav=await wavYap(buf)}catch(e){}
  if(wav&&wav.byteLength<=UST_SINIR){asilAd=ad;asilBoyut=dosya.size;buf=wav;ad=ad.replace(/\.[^.]*$/,'')+'.wav';mime='audio/wav'}
  else if(dosya.size>UST_SINIR)throw {code:'too_large',message:'ses ayrılamadı ve dosya 30 MB üstünde; ses dosyası olarak kaydet'};
  else ayrilmadi=video;
 }
 const bayt=new Uint8Array(buf);
 if(!bayt.length)throw {code:'invalid_request',message:'dosya boş'};
 return {dosya,ad,mime,bayt,sha:await sha256(buf),toplam:Math.ceil(bayt.length/PARCA),ids:[],grup:kimlik('s'),zaman:new Date().toISOString(),asilAd,asilBoyut,ayrilmadi};
}
sesBtn.addEventListener('click',async()=>{
 if(mesgul||!sec)return;mesgul=true;sesBtn.disabled=true;
 try{
  durumYaz(sesDur,'Bağlanıyor…');
  const assets=await assetsP;
  if(!assets){durumYaz(sesDur,KAPALI,true);return}
  if(!is||is.dosya!==sec.dosya)is=await hazirla(sec.dosya);
  const not=$('sesNot').value.trim().slice(0,300);
  for(let k=is.ids.length;k<is.toplam;k++){
   durumYaz(sesDur,'Gönderiliyor… '+(k+1)+'/'+is.toplam);
   const n={ad:is.ad,mime:is.mime,grup:is.grup,parca:k,toplam:is.toplam,boyut:is.bayt.length,sha256:is.sha,zaman:is.zaman,not:k?'':not,b64:b64(is.bayt.subarray(k*PARCA,(k+1)*PARCA))};
   const eksik=DOLGU_ALT-n.b64.length;if(eksik>0)n.dolgu=dolgu(eksik);
   is.ids.push((await yukle(assets,n)).id);
  }
  const kayit={tur:'ses',ad:is.ad,mime:is.mime,boyut:is.bayt.length,sha256:is.sha,parcalar:is.ids.slice(),not,zaman:is.zaman,durum:'gonderildi'};
  if(sec.sn)kayit.sure=Math.round(sec.sn*10)/10;
  if(is.asilAd){kayit.asilAd=is.asilAd;kayit.asilBoyut=is.asilBoyut}
  await listeyeYaz(is.grup,kayit);
  durumYaz(sesDur,(is.ayrilmadi?'Ses ayrılamadı, video olduğu gibi gitti. ':'')+'Gönderildi. Sohbete "attım" yaz; kaydı alıp işleyeyim.');
  try{URL.revokeObjectURL(sec.url)}catch(x){}
  sec=null;is=null;on.pause();on.removeAttribute('src');on.hidden=true;$('sesDosya').value='';$('sesAd').textContent='Henüz dosya seçilmedi.';
  const nt=$('sesNot');nt.value='';nt.dispatchEvent(new Event('input',{bubbles:true}));
 }catch(e){durumYaz(sesDur,hataYaz(e)+(is&&is.ids.length?' "Gönder"e yeniden basınca kaldığı yerden sürer.':''),true)}
 finally{mesgul=false;sesBtn.disabled=!sec}
});

/* ---- hikâye ---- */
const hik=$('hikaye'),hikBtn=$('hikayeGonder'),hikDur=$('hikayeDurum'),TASLAK='prova-utanmasam-hikaye';
let mesgulH=false,tz=0;
try{const t=localStorage.getItem(TASLAK);if(t&&!hik.value)hik.value=t}catch(e){}
const hikGuncel=()=>{hikBtn.disabled=mesgulH||!hik.value.trim()};
hik.addEventListener('input',()=>{hikGuncel();clearTimeout(tz);tz=setTimeout(()=>{try{hik.value?localStorage.setItem(TASLAK,hik.value):localStorage.removeItem(TASLAK)}catch(e){}},600)});
hikGuncel();
hikBtn.addEventListener('click',async()=>{
 const metin=hik.value.trim().slice(0,4000);if(mesgulH||!metin)return;mesgulH=true;hikGuncel();
 try{
  durumYaz(hikDur,'Gönderiliyor…');
  const assets=await assetsP,id=kimlik('h'),zaman=new Date().toISOString(),parcalar=[];
  if(assets)parcalar.push((await yukle(assets,{tur:'hikaye',grup:id,zaman,metin})).id);
  const yazildi=await listeyeYaz(id,{tur:'hikaye',metin,parcalar,zaman,durum:'gonderildi'});
  if(!assets&&!yazildi){yerel=yerel.filter(x=>x.id!==id);ciz();durumYaz(hikDur,KAPALI,true);return}
  hik.value='';clearTimeout(tz);try{localStorage.removeItem(TASLAK)}catch(e){}
  hik.dispatchEvent(new Event('input',{bubbles:true}));clearTimeout(tz);
  durumYaz(hikDur,'Gönderildi. Sohbete "attım" yaz.');
 }catch(e){durumYaz(hikDur,hataYaz(e),true)}
 finally{mesgulH=false;hikGuncel()}
});

/* ---- konuşarak yazma (yalnız destekleyen görünümlerde görünür) ---- */
yetenek('dictation').then(d=>{
 if(!d)return;const b=$('hikayeMik'),canli=$('hikayeCanli');let acik=false,dilsiz=false;b.hidden=false;
 d.onPartial(e=>{canli.textContent=(e&&e.text)||''});
 d.onFinal(e=>{let t=String((e&&e.text)||'');if(!hik.value)t=t.replace(/^\s+/,'');if(!t)return;hik.value=(hik.value+t).slice(0,4000);hik.dispatchEvent(new Event('input',{bubbles:true}))});
 d.onState(e=>{const st=e&&e.state,r=e&&e.reason;acik=st!=='idle';b.setAttribute('aria-pressed',st==='listening');
  b.textContent=st==='listening'?'Dinliyorum (durdur)':st==='starting'?'Açılıyor…':st==='finishing'?'Bitiyor…':'Konuşarak yaz';
  if(st==='idle'){canli.textContent='';if(r==='not_granted'||(r==='unavailable'&&dilsiz))b.hidden=true}});
 b.addEventListener('click',()=>{
  if(acik){d.stop().catch(()=>{});return}
  (dilsiz?d.start():d.start({language:'tr'})).catch(e=>{const k=e&&e.code;
   if(k==='unavailable'&&!dilsiz){dilsiz=true;durumYaz(hikDur,'Türkçe dikte açılamadı; bir daha basarsan tarayıcının diliyle dener.')}
   else if(k==='unavailable'||k==='not_granted'){b.hidden=true;durumYaz(hikDur,'Dikte kullanılamıyor; yazarak devam et.')}
   else if(k==='rate_limited'||k==='upstream_error')durumYaz(hikDur,'Dikte şu an açılamadı; biraz sonra dene.')});
 });
});

$('gonderGit').addEventListener('click',()=>{const h=$('gonder');if(h)h.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'})});
ciz();
}
