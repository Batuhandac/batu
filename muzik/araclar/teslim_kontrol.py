"""Bitmiş karışımı yayın dosyası olarak yazar ve teslimden önce ölçer.

research_notes/Yapanlar nasıl yapıyor/yayin_oncesi.md'deki 8-12. ölçütlerin otomatik hâli:
  8  mono toplamda bozulmuyor (sol-sağ bağıntısı sıfırın üstünde, mono kayıp küçük)
  9  yükseklik ve tepe bir karar: bütünleşik LUFS ve gerçek tepe (4 kat örnekleme) yazılır; Spotify'ın önerisi -1 dBTP
  10 sıkıştırılmış dosyada kırpma yok: karışım Ogg Vorbis (Spotify'ın biçimi) ve MP3 96k'ya (hit önizlemelerinin biçimi)
     kodlanıp geri açılır, gerçek tepe yeniden ölçülür. Ölçek: 117 hit önizlemesinde (MP3 96k) gerçek tepe ortanca -1,8 dBTP,
     dörtte üçü -0,3'ün altında, 24'ü 0'ın üstünde. AAC satırı yalnız bilgi: ffmpeg'in kendi AAC kodlayıcısı kaynağı
     -3,6 dBFS olan bir yerde +2,6 dBTP üretti (6 dB taşma, kodlayıcının kusuru); platformlar başka kodlayıcı kullanıyor
  11 teslim dosyası WAV, 44,1 kHz, 24 bit, MP3'ten çevrilmemiş (kaynak wav olmalı)
  12 baş, son ve ek yerleri temiz: ilk sese kadar süre, sondaki sessizlik, son 50 ms'nin seviyesi, ardışık tam ölçek örnek

Kullanım:
  python3 teslim_kontrol.py <karisim.wav> [--yaz <master.wav>] [--tepe -1.0] [--son_sessizlik 1.0]
  --yaz verilirse: baştaki ve sondaki fazla sessizlik kırpılır (sonda --son_sessizlik sn kalır, son 30 ms kısılır),
  gerçek tepe --tepe'yi aşıyorsa dosya o kadar kısılır (sıkıştırmaz, yalnız kazanç), 24 bit 44,1 kHz WAV yazılır
  ve yazılan dosya yeniden ölçülür. Kaydından üretilen dosya depo dışına yazılmalı (depo herkese açık).
Çıkış kodu: bütün ölçütler geçtiyse 0, biri kaldıysa 1.
Gerekenler: pip install soundfile pyloudnorm scipy; apt install ffmpeg
"""
import argparse, os, subprocess, sys, tempfile
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import resample_poly

ap = argparse.ArgumentParser()
ap.add_argument("karisim"); ap.add_argument("--yaz", default=None)
ap.add_argument("--tepe", type=float, default=-1.0, help="izin verilen en yüksek gerçek tepe, dBTP")
ap.add_argument("--son_sessizlik", type=float, default=1.0, help="--yaz: son sesten sonra bırakılacak süre, sn")
A = ap.parse_args()

db = lambda v: 20 * np.log10(max(float(v), 1e-12))
def gercek_tepe(x): return db(np.max(np.abs(resample_poly(x, 4, 1, axis=0))))
def kodla_ac(x, fs, kodek, ek):
    """x -> kayıplı dosya -> yeniden wav; kodlanmış dosyanın gerçek tepesi."""
    with tempfile.TemporaryDirectory() as d:
        a, b, c = os.path.join(d, "a.wav"), os.path.join(d, "b." + ek), os.path.join(d, "c.wav")
        sf.write(a, x, fs, subtype="PCM_24")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a] + kodek + [b], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", b, "-c:a", "pcm_f32le", c], check=True)
        return gercek_tepe(sf.read(c, always_2d=True)[0])

def olc(x, fs, bilgi, baslik):
    n = len(x); mono = x.mean(1); m = pyln.Meter(fs)
    lu = m.integrated_loudness(x); lu_mono = m.integrated_loudness(np.stack([mono, mono]).T)
    blok = int(3 * fs); kisa = [m.integrated_loudness(x[i:i + blok]) for i in range(0, n - blok, fs)]
    kisa = [v for v in kisa if np.isfinite(v)]
    tp = gercek_tepe(x); tam = np.abs(x) >= 0.9999
    ardisik = int(np.max(np.convolve(tam.any(1).astype(int), np.ones(3, int), "valid") == 3)) if n > 3 else 0
    zarf = np.abs(x).max(1); ses = np.where(zarf > 10 ** (-60 / 20))[0]
    bas = ses[0] / fs if len(ses) else 0.0; son = (n - 1 - ses[-1]) / fs if len(ses) else 0.0
    son50 = db(np.sqrt(np.mean(x[-int(0.05 * fs):] ** 2)))
    ilinti = float(np.corrcoef(x[:, 0], x[:, 1])[0, 1]) if x.shape[1] > 1 else 1.0
    dc = float(np.max(np.abs(x.mean(0))))
    R = [("Biçim", f"{bilgi}", bilgi.startswith("WAV") and fs >= 44100 and x.shape[1] == 2, "WAV ya da FLAC, 44,1 kHz ve üstü, stereo"),
         ("Süre", f"{n / fs:.1f} sn", True, ""),
         ("Yükseklik (bütünleşik)", f"{lu:.1f} LUFS", True, "karar: Spotify -14'te çalar, yükseği kısar"),
         ("Yükseklik (3 sn'lik en yüksek)", f"{max(kisa):.1f} LUFS" if kisa else "—", True, ""),
         ("Gerçek tepe", f"{tp:+.2f} dBTP", tp <= A.tepe + 0.05, f"en çok {A.tepe:+.1f}"),
         ("Kodlanmış gerçek tepe, Ogg Vorbis ~160k", f"{(v := kodla_ac(x, fs, ['-c:a', 'libvorbis', '-q:a', '5'], 'ogg')):+.2f} dBTP", v <= 0.0, "0'ın altında"),
         ("Kodlanmış gerçek tepe, MP3 96k", f"{(v := kodla_ac(x, fs, ['-c:a', 'libmp3lame', '-b:a', '96k'], 'mp3')):+.2f} dBTP", v <= 0.0, "0'ın altında (hit önizlemeleri: ortanca -1,8)"),
         ("Kodlanmış gerçek tepe, AAC 128k (ffmpeg)", f"{kodla_ac(x, fs, ['-c:a', 'aac', '-b:a', '128k'], 'm4a'):+.2f} dBTP", True, "yalnız bilgi: bu kodlayıcı taşırıyor"),
         ("Ardışık tam ölçek örnek (kırpma)", "var" if ardisik else "yok", not ardisik, "yok"),
         ("İlk sese kadar", f"{bas:.2f} sn", bas <= 1.0, "en çok 1 sn"),
         ("Son sesten sonra sessizlik", f"{son:.2f} sn", son <= 3.0, "en çok 3 sn"),
         ("Son 50 ms'nin seviyesi", f"{son50:.0f} dBFS", son50 <= -60, "-60'ın altında (kesik bitmiyor)"),
         ("Sol-sağ bağıntısı", f"{ilinti:.2f}", ilinti > 0, "sıfırın üstünde"),
         ("Mono toplamda kayıp", f"{lu_mono - lu:+.2f} LU", lu_mono - lu > -1.5, "-1,5'ten az"),
         ("Doğru akım kayması", f"{db(dc):.0f} dBFS", db(dc) < -50, "-50'nin altında")]
    print(f"\n## {baslik}\n\n| Ölçüt | Değer | Sonuç | Sınır |\n|---|---|---|---|")
    for ad, deger, gecti, sinir in R: print(f"| {ad} | {deger} | {'geçti' if gecti else '**kaldı**'} | {sinir} |")
    return all(g for _, _, g, _ in R), tp, bas, son

i = sf.info(A.karisim)
x, fs = sf.read(A.karisim, always_2d=True)
tamam, tp, bas, son = olc(x, fs, f"{i.format} {i.subtype}, {fs} Hz, {x.shape[1]} kanal", os.path.basename(A.karisim))
if A.yaz:
    if not A.karisim.lower().endswith((".wav", ".flac")): sys.exit("--yaz: kaynak wav ya da flac olmalı (MP3'ten çevrilmiş dosya teslim edilmez)")
    zarf = np.abs(x).max(1); ses = np.where(zarf > 10 ** (-60 / 20))[0]
    a = max(ses[0] - int(0.05 * fs), 0); b = min(ses[-1] + int(A.son_sessizlik * fs), len(x))
    y = x[a:b].copy(); f = int(0.03 * fs); y[-f:] *= np.linspace(1, 0, f)[:, None]
    if fs != 44100: y = resample_poly(y, 44100, fs, axis=0); fs = 44100
    kazanc = min(0.0, A.tepe - 0.05 - gercek_tepe(y)); y *= 10 ** (kazanc / 20)
    sf.write(A.yaz, y, fs, subtype="PCM_24")
    print(f"\nYazıldı: {A.yaz} (baştan {a / fs:.2f} sn, sondan {(len(x) - b) / fs:.2f} sn kırpıldı; kazanç {kazanc:+.2f} dB)")
    j = sf.info(A.yaz); z, _ = sf.read(A.yaz, always_2d=True)
    tamam, *_ = olc(z, fs, f"{j.format} {j.subtype}, {fs} Hz, {z.shape[1]} kanal", os.path.basename(A.yaz))
sys.exit(0 if tamam else 1)
