"""Проверка установленной программы на настоящей Windows: запуск, модель речи, нарезка, поиск, правка, снимки окна."""
import json, os, subprocess, sys, time, urllib.request
A = "http://127.0.0.1:8766"
DIR = os.path.join(os.environ["LOCALAPPDATA"], "Programs", "LEVIATHAN Clip")
FF = os.path.join(DIR, "ffmpeg", "ffmpeg.exe")
def api(p, body=None, method=None):
    r = urllib.request.Request(A + p, None if body is None else json.dumps(body).encode(), {"Content-Type": "application/json"}, method=method or ("GET" if body is None else "POST"))
    with urllib.request.urlopen(r, timeout=300) as x: return json.loads(x.read())
def shot(n):
    subprocess.run(["powershell", "-NoProfile", "-Command", f"Add-Type -A System.Windows.Forms,System.Drawing;$b=[Windows.Forms.Screen]::PrimaryScreen.Bounds;$i=New-Object Drawing.Bitmap $b.Width,$b.Height;[Drawing.Graphics]::FromImage($i).CopyFromScreen(0,0,0,0,$i.Size);$i.Save('{n}.png')"])
def fail(t):
    print("СБОЙ:", t)
    for f in ("app.log", "error.log"):
        p = os.path.join(DIR, "data", f)
        if os.path.exists(p): print(f"--- {f}\n" + open(p, encoding="utf-8", errors="replace").read()[-6000:])
    shot("shot-fail"); sys.exit(1)
t = time.time(); r = subprocess.run([os.path.join(DIR, "LEVIATHAN-Clip.exe"), "--get-model", "0", "0"]).returncode
print("Модель из установщика: код", r, f"{time.time() - t:.0f} с")
if r: fail("модель не скачалась")
t = time.time(); p = subprocess.Popen([os.path.join(DIR, "LEVIATHAN-Clip.exe")])
time.sleep(2.5); shot("shot-splash")
for _ in range(120):
    try: st = api("/api/status"); break
    except Exception: time.sleep(0.5)
else: fail("программа не ответила")
print(f"Запуск: {time.time() - t:.1f} с", st)
if not st["deno"] or not st["ffmpeg"]: fail("нет deno или ffmpeg")
v = os.path.abspath("test.mkv")
subprocess.run([FF, "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc2=s=1280x720:r=30", "-stream_loop", "3", "-i", "tools/speech-test.wav",
                "-f", "lavfi", "-i", "anoisesrc=a=0.003", "-map", "0:v", "-map", "1:a", "-map", "2:a", "-t", "40", "-c:v", "libx264", "-preset", "ultrafast", "-c:a", "aac", v], check=True)
api("/api/settings", {"focus": "talk", "clip_count": 2, "bleep": "mat", "ai_api_key": "test-key"})
if "test-key" in open(os.path.join(DIR, "data", "settings.json"), encoding="utf-8").read() or api("/api/settings")["ai_api_key"] != "test-key": fail("ключ не зашифрован")
t = time.time(); j = api("/api/jobs", {"url": v})["id"]
while True:
    s = next(x for x in api("/api/jobs") if x["id"] == j)
    if s["status"] in ("done", "error", "cancelled") or time.time() - t > 900: break
    time.sleep(2)
print(f"Нарезка: {s['status']} · {s['message']} · {time.time() - t:.0f} с")
clips = api("/api/clips")
if s["status"] != "done" or not clips: fail("нарезка не дошла до клипов")
c = clips[0]; txt = api(f"/api/clips/{c['id']}/text"); print("Распознано:", txt["text"][:300], "| движок:", api("/api/status")["asr"])
if len(txt["text"]) < 20 or api("/api/status")["asr"] != "GigaAM-v4": fail("речь не распозналась через GigaAM")
api(f"/api/clips/{c['id']}/edit", {"hook": "Проверка", "title": "Проверка", "text": txt["text"].replace(".", "!"), "opts": {"subs": True, "zoom": True, "teaser": True}})
q = subprocess.run([FF.replace("ffmpeg.exe", "ffprobe.exe"), "-v", "error", "-show_entries", "stream=codec_name,width,height:format=duration", "-of", "json", c["path"]], capture_output=True, text=True).stdout
print("Клип:", " ".join(q.split())); assert '"height": 1920' in q
time.sleep(3); shot("shot-main")
print("Обновление:", api("/api/update")); print("Файл лога:", open(os.path.join(DIR, "data", "app.log"), encoding="utf-8", errors="replace").read()[-1500:])
r = subprocess.run(["powershell", "-NoProfile", "-Command", "Get-Process LEVIATHAN-Clip,msedgewebview2 -ea 0|select Name,MainWindowTitle,@{n='MB';e={[int]($_.WorkingSet64/1MB)}}|ft -auto|out-string"], capture_output=True, text=True).stdout; print(r)
if "LEVIATHAN Clip" not in r: fail("нет окна программы")
# обновление из программы: поддельный «релиз» 9.9.9 с тем же установщиком
import hashlib, http.server, threading
SETUP = os.path.abspath("installer/LEVIATHAN-Clip-Setup.exe"); sha = hashlib.sha256(open(SETUP, "rb").read()).hexdigest(); fake = {"sha": "0" * 64}
class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        if self.path == "/rel":
            d = json.dumps({"tag_name": "v9.9.9", "assets": [{"name": "LEVIATHAN-Clip-Setup.exe", "state": "uploaded", "size": os.path.getsize(SETUP),
                "digest": "sha256:" + fake["sha"], "browser_download_url": "http://127.0.0.1:8799/setup"}]}).encode()
        else: d = open(SETUP, "rb").read()
        self.send_response(200); self.send_header("Content-Length", str(len(d))); self.end_headers(); self.wfile.write(d)
threading.Thread(target=http.server.ThreadingHTTPServer(("127.0.0.1", 8799), H).serve_forever, daemon=True).start()
p.kill(); p.wait(); time.sleep(3)
p = subprocess.Popen([os.path.join(DIR, "LEVIATHAN-Clip.exe")], env={**os.environ, "LEVIATHAN_CLIP_UPDATE_URL": "http://127.0.0.1:8799/rel"})
def alive(old=0, sec=150):
    for _ in range(sec * 2):
        try:
            st = api("/api/status")
            if st["pid"] != old: return st
        except Exception: pass
        time.sleep(0.5)
    fail("программа не открылась")
old = alive()["pid"]; before = [c["id"] for c in api("/api/clips")]; lic = os.path.join(DIR, "LICENSE.txt"); os.remove(lic)
print("Найдено:", api("/api/update?force=true")); api("/api/update/install", {})
for _ in range(120):
    u = api("/api/update")
    if u["state"] == "error": break
    time.sleep(0.5)
print("Подмена файла:", u)
if "SHA-256" not in u["error"] or os.path.exists(lic): fail("подменённый установщик не отклонён")
fake["sha"] = sha; time.sleep(6); api("/api/update?force=true"); api("/api/update/install", {}); t = time.time()
time.sleep(9); shot("shot-update")
st = alive(old); print(f"Обновилась и открылась за {time.time() - t:.0f} с", st)
if not os.path.exists(lic) or [c["id"] for c in api("/api/clips")] != before or api("/api/settings")["ai_api_key"] != "test-key": fail("после обновления что-то пропало")
time.sleep(12); shot("shot-updated")
if os.path.exists(os.path.join(DIR, "data", "update")): fail("установщик не убран")
print("ВСЁ ХОРОШО")
