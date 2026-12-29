# Сборка LEVIATHAN Clip: готовые модули app/*.pyd + библиотеки → папка с программой
import glob, os, sys
from pathlib import Path
from PyInstaller.utils.hooks import collect_all, copy_metadata

SRC = Path(SPECPATH).resolve()
sys.path.insert(0, str(SRC))
datas = [(str(SRC / "web"), "web"), (str(SRC / "assets"), "assets")]
binaries = []
hidden = ["app." + Path(p).name.split(".")[0] for p in glob.glob(str(SRC / "app" / "*.pyd"))]
hidden += (SRC / "imports.txt").read_text().split()
hidden += ["uvicorn.lifespan.on", "uvicorn.lifespan.off", "uvicorn.protocols.http.auto", "uvicorn.protocols.http.h11_impl",
           "uvicorn.protocols.websockets.auto", "uvicorn.loops.auto", "uvicorn.loops.asyncio"]
for pkg in ("faster_whisper", "ctranslate2", "onnxruntime", "onnx_asr", "av", "tokenizers", "huggingface_hub", "fastapi", "starlette",
            "multipart", "yt_dlp", "yt_dlp_ejs", "streamlink", "certifi", "webview", "clr_loader", "pythonnet"):
    try:
        d, b, h = collect_all(pkg)
        datas += d; binaries += b; hidden += h
    except Exception as e:
        print(f"[spec] {pkg}: {e}")
datas += copy_metadata("onnx-asr")
a = Analysis([str(SRC / "run.py")], pathex=[str(SRC)], binaries=binaries, datas=datas, hiddenimports=hidden,
             excludes=["tkinter", "matplotlib", "PyQt5", "PyQt6", "PySide6", "IPython", "pytest", "torch"], noarchive=False)
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, [], exclude_binaries=True, name="LEVIATHAN-Clip", console=False, upx=False,
          icon=str(SRC / "assets" / "icon.ico"), version=str(SRC / "version_info.txt"))
coll = COLLECT(exe, a.binaries, a.datas, name="LEVIATHAN-Clip", upx=False)
