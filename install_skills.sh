#!/usr/bin/env bash
# Installs the 4 outside skill packs at the exact commits Tantoons was tested with, into <kit>/.claude/skills
# (+ the line-art reference into <kit>/_refs/line-art-animation). Run from the kit folder:  bash install_skills.sh [kit_dir]
set -euo pipefail
KIT=${1:-$PWD}
T=$(mktemp -d /tmp/tantoons_skills.XXXXXX)
cleanup() { case "$T" in /tmp/tantoons_skills.*) rm -rf -- "$T" ;; esac; }
trap cleanup EXIT
mkdir -p "$KIT/.claude/skills" "$KIT/_refs/line-art-animation"
get() { git clone -q "https://github.com/$1.git" "$T/$2" && git -C "$T/$2" checkout -q "$3"; }
get remotion-dev/skills remotion 5aa7ec5
get CloudAI-X/threejs-skills threejs 0e18186
get haidrrrry/claude-remotion-skill motion f76b998
get JDhruv14/line-art-animation lineart f9be468
cp -r "$T/remotion/skills/"* "$KIT/.claude/skills/"
cp -r "$T/threejs/skills/"* "$KIT/.claude/skills/"
cp -r "$T/motion/remotion-motion-graphics" "$KIT/.claude/skills/"
cp -r "$T/lineart/skills/line-art-animation" "$KIT/.claude/skills/"
tar -C "$T/lineart" --exclude=.git --exclude=media --exclude=node_modules -cf - . | tar -C "$KIT/_refs/line-art-animation" -xf -
echo "installed: $(ls "$KIT/.claude/skills" | wc -l) skill folders into $KIT/.claude/skills"
