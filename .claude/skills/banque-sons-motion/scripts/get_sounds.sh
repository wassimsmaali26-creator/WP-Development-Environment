#!/usr/bin/env bash
# Télécharge les banques de sons CC0 (usage commercial libre, sans crédit) dans $SFX_DIR.
# Usage : bash get_sounds.sh [--full]   (--full ajoute Meta Open Sound, ~260 Mo)
set -euo pipefail
SFX_DIR="${SFX_DIR:-$HOME/.cache/banque-sons}"
mkdir -p "$SFX_DIR"; cd "$SFX_DIR"
get(){ [ -d "$2" ] && { echo "ok  $2 (déjà là)"; return; }; git clone -q --depth 1 "https://github.com/$1.git" "$2" && rm -rf "$2/.git" && echo "ok  $2"; }
get wyzowl/sfx-kit sfx-kit                                   # 320 sons motion design, 48 kHz/24 bits, avec point de synchro
get editin-labs/free-sound-effects-for-video editin          # 57 sons de montage vidéo (whoosh, risers, glitch)
if [ ! -d kenney ]; then
  get mge372585-png/kenney-audio-packs kenney-zip
  mkdir -p kenney; for z in kenney-zip/*.zip; do unzip -q -o "$z" -d "kenney/$(basename "$z" .zip)"; done; rm -rf kenney-zip; echo "ok  kenney"
fi
[ "${1:-}" = "--full" ] && get facebookincubator/Meta-open-sound meta-open-sound
echo "Sons dans : $SFX_DIR ($(find . -iregex '.*\.\(wav\|ogg\|mp3\)' | wc -l) fichiers)"
