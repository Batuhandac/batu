#!/usr/bin/env python3
"""Gemini'ye tek soru sorar (ikinci kulak / ikinci okuyucu). Yanıtı JSON olarak yazar.

Kullanım: python3 gemini_sor.py <istem.txt> [ses.mp3|ses.wav] > yanit.json
          MODELLER="gemini-4-hydrogen,gemini-3.8-flash" ile sıra değiştirilebilir.

Anahtar bu dosyada ve ortam değişkeninde yok: oturum ortamına ağ sırrı olarak kaydedilir
(generativelanguage.googleapis.com, Authorization: Bearer) ve ağ vekili isteğe kendisi ekler.
Bu yüzden OpenAI uyumlu uç kullanılıyor; Gemini'nin kendi ucu anahtarı başka bir başlıkta bekliyor.

Ücretsiz katmanda Google gönderileni ürünlerini geliştirmek için kullanır: kullanıcının ses kaydı ve
hikâyesi o izin vermeden gönderilmez; indirilmiş hit kayıtları hiç gönderilmez.
Yanıt bir görüştür: içindeki her bulgu uygulanmadan önce ölçümle doğrulanır.
"""
import sys, json, base64, os, time, urllib.request, urllib.error

UC = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
MODELLER = os.environ.get("MODELLER", "gemini-4-hydrogen,gemini-3.8-flash,gemini-flash-latest").split(",")


def sor(model, icerik, zaman=150):
    govde = json.dumps({"model": model, "messages": [{"role": "user", "content": icerik}]}).encode()
    req = urllib.request.Request(UC, data=govde, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=zaman) as r:
            return json.loads(r.read().decode("utf-8", "replace"))
    except urllib.error.HTTPError as e:
        return {"http": e.code, "govde": e.read().decode("utf-8", "replace")[:800]}
    except Exception as e:
        return {"hata": str(e)[:300]}


def main():
    icerik = [{"type": "text", "text": open(sys.argv[1], encoding="utf-8").read()}]
    if len(sys.argv) > 2:
        yol = sys.argv[2]
        icerik.append({"type": "input_audio", "input_audio": {
            "data": base64.b64encode(open(yol, "rb").read()).decode(),
            "format": "wav" if yol.lower().endswith(".wav") else "mp3"}})
    son = None
    for tur in range(3):                       # ücretsiz katman sık sık 503 (yoğunluk) döner
        for m in MODELLER:
            son = sor(m, icerik)
            if "choices" in son:
                json.dump(son, sys.stdout, ensure_ascii=False)
                print("yanıtlayan model:", son.get("model", m), file=sys.stderr)
                return 0
            print("tur %d %s: %s" % (tur + 1, m, json.dumps(son, ensure_ascii=False)[:160]), file=sys.stderr)
        time.sleep(30)
    json.dump(son, sys.stdout, ensure_ascii=False)
    return 1


if __name__ == "__main__":
    sys.exit(main())
