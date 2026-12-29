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
old = r"D:\\Моя папка\\KassidyCut_release"; os.makedirs(old + r"\data\music", exist_ok=True); open(old + r"\KassidyCut.exe", "w").close()
open(old + r"\data\settings.json", "w", encoding="utf-8").write(json.dumps({"watermark": "KASSIDY", "caption_size": 77}, ensure_ascii=False)); open(old + r"\data\music\трек.mp3", "w").close()
subprocess.run(["powershell", "-NoProfile", "-Command", "$s=(New-Object -ComObject WScript.Shell).CreateShortcut($env:APPDATA+'\\Microsoft\\Windows\\Start Menu\\Programs\\KassidyCut.lnk');$s.TargetPath='" + old + "\\KassidyCut.exe';$s.Save()"])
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
x = api("/api/settings"); print("Перенос настроек:", x["watermark"], x["caption_size"], api("/api/music"))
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
for u in ("https://www.youtube.com/watch?v=aqz-KE-bpKQ", "https://www.twitch.tv/videos/2"):
    j = api("/api/jobs", {"url": u})["id"]; t = time.time(); m = ""
    while time.time() - t < 150:
        s = next(x for x in api("/api/jobs") if x["id"] == j)
        if s["status"] in ("error", "done", "loudness", "transcribe", "pick", "render"): break
        time.sleep(1)
    print("ССЫЛКА", u, s["status"], s["message"][:600].replace("\n", " "), s.get("title")); api(f"/api/jobs/{j}/cancel", {})
import base64
for n in ("shot-splash", "shot-main"):
    subprocess.run([FF, "-v", "error", "-y", "-i", n + ".png", "-vf", "scale=900:-2", "-q:v", "7", n + ".jpg"]); print("B64", n, base64.b64encode(open(n + ".jpg", "rb").read()).decode())
print("ВСЁ ХОРОШО")
