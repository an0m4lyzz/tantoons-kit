#!/usr/bin/env bash
# One-time setup. Python 3.13 and ffmpeg (with rubberband) are expected.
set -e
cd "$(dirname "$0")"
python3 -m venv bpyenv && ./bpyenv/bin/pip install -q bpy==5.3.1 numpy
pip install --break-system-packages -q numpy scipy opencv-python-headless cairocffi pillow pocketsphinx
ffmpeg -hide_banner -filters 2>/dev/null | grep -q rubberband || echo "WARNING: this ffmpeg has no rubberband filter; build_voice.py needs it"
echo "export BPY=$PWD/bpyenv/bin/python"
