#!/usr/bin/env bash
# Altyapıda kullanılan gerçek enstrüman örneklerini indirir. Hepsi FreePats'ten. Çoğu CC0 (kamu malı);
# çelik telli gitar GPL ve "şarkıda kullanım serbest" istisnası. Ayrıntı: ../LISANSLAR.md
# Kullanım: araclar/ornekleri_indir.sh <hedef_klasor>
set -euo pipefail
DEST="${1:?hedef klasör ver}"; mkdir -p "$DEST"; cd "$DEST"
get() { [ -f "$2" ] || curl -sSL -o "$2" "$1"; }
get "https://freepats.zenvoid.org/Piano/UprightPianoKW/UprightPianoKW-SF2-20220221.7z" piano.7z
get "https://freepats.zenvoid.org/Guitar/SpanishClassicalGuitar/SpanishClassicalGuitar-SF2-20190618.7z" gitar.7z
get "https://github.com/freepats/synth-strings-1/releases/download/2020-05-28/SynthStrings1-SF2-20200528.7z" yayli.7z
get "https://github.com/freepats/world-percussion/releases/download/2020-09-05/WorldPercussion-SF2-20200905.7z" perkusyon.7z
get "https://github.com/freepats/electric-bass-YR/releases/download/2019-09-30/FingerBassYR-SF2-20190930.7z" bas.7z
get "https://freepats.zenvoid.org/Guitar/FSS-SteelStringGuitar/FSS-SteelStringGuitar-SF2-20200521.tar.xz" celik.tar.xz
get "https://freepats.zenvoid.org/Reed/Clarinet1/Clarinet-SF2-20190818.tar.xz" klarnet.tar.xz
mkdir -p x; for f in *.tar.xz; do tar -xf "$f" -C x; done
python3 -c "import py7zr" 2>/dev/null || pip install -q py7zr
python3 - <<'EOF'
import glob, py7zr
for f in glob.glob("*.7z"):
    with py7zr.SevenZipFile(f) as z: z.extractall("x")
EOF
find x -name "*.sf2"
