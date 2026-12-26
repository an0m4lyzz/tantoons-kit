#!/usr/bin/env bash
# One-time setup. Python 3.13, gcc and ffmpeg (with rubberband) are expected.
set -e
cd "$(dirname "$0")"
python3 -m venv bpyenv && ./bpyenv/bin/pip install -q bpy==5.3.1 numpy scipy shapely cairocffi opencv-python-headless
pip install --break-system-packages -q numpy scipy shapely opencv-python-headless cairocffi pillow pocketsphinx sherpa-onnx
gcc -O3 -march=native -ffast-math -shared -fPIC engine60/cel.c -o engine60/cel.so -lm
ffmpeg -hide_banner -filters 2>/dev/null | grep -q rubberband || echo "WARNING: this ffmpeg has no rubberband filter; build_voice.py needs it"
# speech-to-text model for the QA gate (about 640 MB)
M=sherpa-onnx-whisper-small.en; mkdir -p asr
[ -d asr/$M ] || curl -sSL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/$M.tar.bz2 | tar xj -C asr
echo "export BPY=$PWD/bpyenv/bin/python ASR=$PWD/asr/$M"
