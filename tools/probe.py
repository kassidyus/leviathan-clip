import sys, time, os, traceback; sys.path.insert(0, "."); os.environ["LEVIATHAN_CLIP_DATA"] = os.path.abspath("data")
from pathlib import Path
from app import media, chat
import yt_dlp
print(yt_dlp.version.__version__, media.FFMPEG)
with yt_dlp.YoutubeDL({"quiet": True, "extract_flat": True, "playlistend": 2}) as y: L = list(y.extract_info("https://www.twitch.tv/kassidytv/videos?filter=archives", download=False)["entries"])
u = L[0]["url"]
with yt_dlp.YoutubeDL({"quiet": True}) as y:
    i = y.extract_info(u, download=False)
    for f in i["formats"]: print(f["format_id"], f.get("ext"), f.get("protocol"), f.get("vcodec"), f.get("acodec"), f.get("height"))
for a, b in ((1000, 1030), (5000, 5040)):
    t = time.time()
    try:
        p = media.download_section(u, Path("data/cache/fr%d" % a), a, b); print("OK", p, p.stat().st_size, media.duration(p), media.audio_streams(p), media.video_size(p), round(time.time() - t, 1))
    except BaseException as e: print("ОШИБКА", round(time.time() - t, 1), e)
try:
    m = chat.fetch_window(chat.twitch_video_id(u), 1000, 1400); print("ЧАТ", len(m), [sorted(x) for x in m[:1]])
except BaseException: traceback.print_exc()
