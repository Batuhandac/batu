"""Mırıltıdan nota: mirilti.py ses.wav [çıkış.mid]  -> notalar (Spotify basic-pitch, Apache-2.0; yerelde çalışır, ses dışarı gitmez)
Kurulum: pip install --no-deps basic-pitch mir_eval pretty_midi resampy mido six importlib_resources; ayrıca librosa, onnxruntime"""
import sys, os, logging; logging.disable(50)
import basic_pitch
from basic_pitch.inference import predict
M=os.path.join(os.path.dirname(basic_pitch.__file__),"saved_models/icassp_2022/nmp.onnx"); AD="Do Do# Re Re# Mi Fa Fa# Sol Sol# La La# Si".split()
_,mid,ev=predict(sys.argv[1],M,onset_threshold=0.5,frame_threshold=0.3,minimum_note_length=90,minimum_frequency=70,maximum_frequency=900,melodia_trick=True)
ev=sorted(ev); 
if len(sys.argv)>2: mid.write(sys.argv[2])
for a,b,p,g,_ in ev: print(f"{a:.2f} {b:.2f} {p} {AD[p%12]}{p//12-1} {g:.2f}")
