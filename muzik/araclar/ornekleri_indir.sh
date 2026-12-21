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
# 19 Aralık: hype.py'nin kaydedilmiş davul / 808 / pad / Rhodes sesleri (ortam değişkenleriyle açılır; ayrıntı ../LISANSLAR.md)
# SampleRadar paketleri telifsiz ama yeniden dağıtılamaz: yalnız bu betikle indirilir, depoya ve başka yere konmaz.
get "https://cdn.mos.musicradar.com/audio/samples/musicradar-trap-samples.zip" trap.zip
get "https://cdn.mos.musicradar.com/audio/samples/musicradar-808-weight-samples.zip" 808w.zip
for z in trap.zip 808w.zip; do python3 -c "import zipfile,sys; zipfile.ZipFile(sys.argv[1]).extractall('x')" "$z"; done
get "https://github.com/freepats/synth-pad-bowed/releases/download/2019-07-19/SynthPadBowed-SF2-20190719.7z" pad_bowed.7z
python3 -c "import py7zr,sys; py7zr.SevenZipFile(sys.argv[1]).extractall('x')" pad_bowed.7z
[ -d x/jRhodes3d ] || git clone -q --depth 1 https://github.com/sfzinstruments/jlearman.jRhodes3d x/jRhodes3d
# 21 Aralık (5): IMZA=1 düzeni için VSCO-2 Community Edition (Versilian Studios, CC0): yalnız kullanılan yedi çalgı çıkarılır
get "https://s3.amazonaws.com/VersilianStudios/VSCO-2.1-XRNI-20170216.zip" vsco.zip
python3 - <<'EOP'
import zipfile, io, os
z = zipfile.ZipFile("vsco.zip")
for ad in ("SViolinVib", "ViolinEnsSusVib", "ViolaEnsSusVib", "CelloEnsSusVib", "Harp", "Glockenspiel", "SViolinPizz",
           "ContrabassSusVB", "ContrabassPizz", "ContrabassSusNV",    # kontrbas: 21 Aralık (6)
           "FluteSusVib", "FluteSusNV", "FluteStac"):                # giriş kancası flüt: 21 Aralık (7)
    x = zipfile.ZipFile(io.BytesIO(z.read(ad + ".xrni")))
    for n in x.namelist():
        h = os.path.normpath(os.path.join("x/vsco", ad, n))
        if n.endswith("/") or not h.startswith("x/vsco/"): continue
        os.makedirs(os.path.dirname(h), exist_ok=True); open(h, "wb").write(x.read(n))
# 21 Aralık (6): gerçek ziller ve tef (GM-StylePerc içinden yalnız bunlar, tek klasöre: x/vsco/Zil)
x = zipfile.ZipFile(io.BytesIO(z.read("GM-StylePerc.xrni"))); os.makedirs("x/vsco/Zil", exist_ok=True)
for n in x.namelist():
    b = os.path.basename(n)
    if b.endswith(".flac") and any(k in b for k in ("cymbal-crash1", "suscymb1", "tamb1", "triangle6-hit")):
        open(os.path.join("x/vsco/Zil", b), "wb").write(x.read(n))
EOP
cat <<EOT
hype.py için:
  DAVUL_ORNEK="$PWD/x/musicradar-trap-samples/Drum_Hits"
  ORNEK_808="$PWD/x/musicradar-808-weight-samples/Type D/808W_OneShot_D-01.wav" SURUS_808=1.8
  PAD_SF2="$(find "$PWD/x" -name 'SynthPadBowed*.sf2' | head -1)"
  RHODES="$PWD/x/jRhodes3d/jRhodes3d-mono"   INTRO_LP=2400 INTRO_HP=120
  IMZA=1 VSCO="$PWD/x/vsco"     (21 Aralık: imza ezgisi ve zengin eşlik)
EOT
