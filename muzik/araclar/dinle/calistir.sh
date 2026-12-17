#!/bin/bash
# Bir klasördeki kesitleri kanallara ayırır, ölçer, etiketler.
# Kullanım: calistir.sh <calisma_dizini>
#   <calisma_dizini>/songs.json   : [{"id","set","artist","title","bpm"}, ...]
#   <calisma_dizini>/prev/<id>.mp3: kesitler (depoya konmaz)
#   <calisma_dizini>/model_ast/   : AST AudioSet modeli (config.json + model.onnx)
# PY: torch, demucs, librosa, onnxruntime kurulu Python (varsayılan python3).
set -e
W="$1"; PY="${PY:-python3}"; H="$(cd "$(dirname "$0")" && pwd)"
[ -d "$W/prev" ] || { echo "kullanım: calistir.sh <calisma_dizini>"; exit 1; }
mkdir -p "$W/out"
for f in "$W"/prev/*.mp3; do
  id=$(basename "$f" .mp3); [ -s "$W/sep/htdemucs/$id/drums.wav" ] && continue
  "$PY" -m demucs -n htdemucs -o "$W/sep" "$f" >/dev/null && echo "ayrıldı $id" || echo "HATA $id"
done
"$PY" -I "$H/olc.py" "$W/songs.json" "$W/sep/htdemucs" "$W/out/olcum.jsonl"
"$PY" -I "$H/ozet.py" "$W/out/olcum.jsonl"
if [ -d "$W/model_ast" ]; then
  "$PY" -I "$H/etiket.py" "$W/model_ast" "$W/out/etiket.jsonl" "$W"/sep/htdemucs/*/other.wav
  "$PY" -I "$H/etiket_ozet.py" "$W/out/etiket.jsonl" "$W/songs.json"
fi
