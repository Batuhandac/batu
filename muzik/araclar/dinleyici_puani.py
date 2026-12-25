"""Meta audiobox-aesthetics (CC BY 4.0) ile dinleyici puanı: CE keyif, PQ yapım kalitesi, PC karmaşıklık, CU kullanışlılık (1-10).
dinleyici_puani.py cikti.json etiket=dosya ...   10 sn pencereler, -14 LUFS'a eşitlenir.
Kurulum: pip install audiobox_aesthetics pyloudnorm safetensors; model: huggingface.co/facebook/audiobox-aesthetics (config.json, model.safetensors)
AUDIOBOX=<model klasörü>. Yalnız kendi sürümlerimizi kıyaslamak için: listedeki sırayla ilişkisi yok (research_notes/İkinci şarkı/dinleyici_modeli.md)."""
import os, sys, json, subprocess, numpy as np, torch; torch.set_num_threads(2)
from safetensors.torch import load_file
from audiobox_aesthetics.model.aes import AesMultiOutput
import pyloudnorm as pyln
MD=os.environ.get("AUDIOBOX","kulak")
C=json.load(open(os.path.join(MD,"config.json"))); T=C["target_transform"]
import inspect; arg={k:v for k,v in C.items() if k in inspect.signature(AesMultiOutput.__init__).parameters}
m=AesMultiOutput(**arg); print("eksik/fazla",m.load_state_dict(load_file(os.path.join(MD,"model.safetensors")),strict=False),file=sys.stderr); m.eval()
def oku(f):
    b=subprocess.run(["ffmpeg","-nostdin","-loglevel","error","-i",f,"-ar","16000","-ac","1","-f","f32le","-"],capture_output=True).stdout; y=np.frombuffer(b,np.float32).copy()
    L=pyln.Meter(16000).integrated_loudness(y); return y*10**((-14-L)/20)
R={}
for a in sys.argv[2:]:
    e,f=a.split("=",1); y=oku(f); n=max(1,int(np.ceil(len(y)/160000))); B=[int(b) for b in np.linspace(0,max(0,len(y)-160000),n)]; W=[np.pad(y[b:b+160000],(0,max(0,160000-len(y[b:b+160000])))).astype(np.float32) for b in B]   # sıfır doldurma yok: son pencere sona dayanır
    with torch.inference_mode():
        x=torch.from_numpy(np.stack(W))[:,None]; o=m({"wav":x,"mask":torch.ones_like(x,dtype=torch.bool)})
    R[e]={k:round(float((o[k].flatten()*T[k]["std"]+T[k]["mean"]).mean()),2) for k in ("CE","PQ","PC","CU")}; print(e,R[e],flush=True); json.dump(R,open(sys.argv[1],"w"),ensure_ascii=False)
