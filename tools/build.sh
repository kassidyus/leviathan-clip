# Сборка на Windows (GitHub Actions): программа + ffmpeg + deno → установщик
set -euo pipefail
VER=$(tr -d '\r\n ' < VERSION)
grep -q "'$VER'" version_info.txt
python -m pip install -q -r requirements.txt
python -m PyInstaller --noconfirm --clean leviathan-clip.spec > build.log 2>&1 || { tail -60 build.log; exit 1; }
D=dist/LEVIATHAN-Clip
curl -sSfL -o ff.7z https://github.com/GyanD/codexffmpeg/releases/download/7.1.1/ffmpeg-7.1.1-full_build-shared.7z
7z x -y -ooff ff.7z > /dev/null
mkdir -p $D/ffmpeg && cp off/*/bin/ffmpeg.exe off/*/bin/ffprobe.exe off/*/bin/*.dll $D/ffmpeg/ && cp off/*/LICENSE* $D/ffmpeg/LICENSE.txt
curl -sSfL -o deno.zip https://github.com/denoland/deno/releases/latest/download/deno-x86_64-pc-windows-msvc.zip
7z x -y -o$D deno.zip > /dev/null
rm -rf ff.7z off deno.zip
du -sm $D
choco install nsis -y --no-progress > /dev/null
"/c/Program Files (x86)/NSIS/makensis.exe" -INPUTCHARSET UTF8 -V2 "-DVERSION=$VER" installer/clip.nsi
ls -la installer/LEVIATHAN-Clip-Setup.exe
