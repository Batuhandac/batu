#!/usr/bin/env bash
# Önizleme mp3'lerini üretir: MIDI -> fluidsynth, rehber vokal -> ffmpeg karışımı.
# Kullanım: araclar/karistir.sh <sarki_klasoru> <gecici_klasor>
# Önce: python3 araclar/sarki01.py <sarki_klasoru> <gecici_klasor>  (MIDI + vokal_orijinal.wav üretir)
# Gerekenler: apt install fluidsynth fluid-soundfont-gm ffmpeg
set -euo pipefail
SONG="$1"; TMP="$2"
SF=/usr/share/sounds/sf2/FluidR3_GM.sf2
OUT="$SONG/onizleme"; mkdir -p "$OUT"
KULUP_GECIKME_MS=31475   # kulüp versiyonunun 16 ölçülük girişi, 122 BPM

render() { fluidsynth -ni -q -g 0.7 -R 1 -C 1 -r 44100 -F "$2" "$SF" "$1" >/dev/null; }
render "$SONG/midi/orijinal_altyapi.mid" "$TMP/orijinal_altyapi.wav"
render "$SONG/midi/orijinal_melodi.mid"  "$TMP/orijinal_melodi.wav"
render "$SONG/midi/kulup_altyapi.mid"    "$TMP/kulup_altyapi.wav"

VOC="aresample=44100,highpass=f=90,acompressor=threshold=-18dB:ratio=3:attack=10:release=120,aecho=0.8:0.6:70|140:0.22|0.12"

# $1 altyapı, $2 vokal gecikmesi (ms), $3 vokal kazancı (dB, -90 = sessiz), $4 melodi kazancı, $5 çıktı wav
mix() {
  ffmpeg -v error -y -i "$1" -i "$TMP/vokal_orijinal.wav" -i "$TMP/orijinal_melodi.wav" -filter_complex \
    "[0:a]volume=-4dB[b];[1:a]$VOC,adelay=$2|$2,volume=$3dB[v];[2:a]adelay=$2|$2,volume=$4dB[m];[b][v][m]amix=inputs=3:duration=first:normalize=0" \
    "$5"
}
# Rehberli ve rehbersiz sürüm aynı kazançla çıksın diye ses seviyesi rehberli karışımdan ölçülür
lufs() { ffmpeg -nostats -i "$1" -af ebur128 -f null - 2>&1 | awk '/I:/{v=$2} END{print v}'; }
master() {   # $1 rehberli wav, $2 rehbersiz wav, $3 rehberli mp3, $4 rehbersiz mp3
  local g; g=$(python3 -c "print(round(-14 - float('$(lufs "$1")'), 2))")
  ffmpeg -v error -y -i "$1" -af "volume=${g}dB,alimiter=limit=0.89" -b:a 192k "$3"
  [ -n "$2" ] && ffmpeg -v error -y -i "$2" -af "volume=${g}dB,alimiter=limit=0.89" -b:a 192k "$4"
  echo "$(basename "$3"): kazanç ${g} dB"
}

mix "$TMP/orijinal_altyapi.wav" 0 2 -15 "$TMP/mix_orijinal_vokal.wav"
mix "$TMP/orijinal_altyapi.wav" 0 -90 -90 "$TMP/mix_orijinal_altyapi.wav"
master "$TMP/mix_orijinal_vokal.wav" "$TMP/mix_orijinal_altyapi.wav" "$OUT/orijinal_rehber_vokal.mp3" "$OUT/orijinal_altyapi.mp3"

mix "$TMP/kulup_altyapi.wav" $KULUP_GECIKME_MS 2 -90 "$TMP/mix_kulup_vokal.wav"
master "$TMP/mix_kulup_vokal.wav" "" "$OUT/kulup_rehber_vokal.mp3" ""
ls -la "$OUT"
