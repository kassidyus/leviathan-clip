import subprocess, sys, time, io, base64, urllib.request
from PIL import ImageGrab, Image
for run in (1, 2):
    p = subprocess.Popen([sys.executable, "run.py"]); t = time.time(); S = []; up = 0
    while time.time() - t < 24:
        i = ImageGrab.grab().resize((320, 240)); S.append((round(time.time() - t, 1), i))
        if not up:
            try: urllib.request.urlopen("http://127.0.0.1:8766/api/status", timeout=.3).read(); up = round(time.time() - t, 1)
            except Exception: pass
        time.sleep(1.2)
    print("RUN", run, "сервер", up, [s[0] for s in S]); n = 4; sh = Image.new("RGB", (320 * n, 240 * ((len(S) + n - 1) // n)))
    for k, (_, i) in enumerate(S): sh.paste(i, (k % n * 320, k // n * 240))
    b = io.BytesIO(); sh.save(b, "JPEG", quality=60); print("B64 splash%d" % run, base64.b64encode(b.getvalue()).decode())
    subprocess.run(["taskkill", "/f", "/t", "/pid", str(p.pid)]); time.sleep(3)
try: print(open("data/error.log", encoding="utf-8").read())
except OSError: pass
