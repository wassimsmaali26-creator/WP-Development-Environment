# Tirelire V2 — démo motion design

Film de 24,15 s (1080×1350, 30 i/s) pour une appli fictive d'arrondi d'épargne, « Tirelire ».
La page HTML est la vidéo : `window.seek(t)` dessine l'image au temps `t`, puis Chromium (Playwright) la capture et ffmpeg l'encode.

## Fichiers

| Fichier | Rôle |
|---|---|
| `index.html` | Toutes les scènes (CSS 3D + Three.js pour les pièces et le logo). |
| `render.js` | Rendu : `probe` (planche d'images) et `chunk k n` (morceau k sur n, avec flou de bouger). |
| `audio_v2.py` | Musique + bruitages calés sur la grille de beats (129,2 BPM). Écrit `out/music.npy`, `out/sfx.npy`, `out/mix_raw.wav`. |
| `audio_v3.py` | Mix avec la première voix-off (ancienne version). |
| `audio_v4.py` | Mix final avec `assets/vo2.mp3` : chaque phrase est calée sur son moment à l'écran. |
| `voix-off_tirelire.md` | Texte de la voix-off et repères de temps. |
| `assets/vo2.mp3` | Voix-off ElevenLabs. `vo2_words.json` = horodatage des mots (faster-whisper). |

## Fichiers à récupérer (non versionnés)

- `assets/cat-walk.mp3` : morceau « Cat Walk » de Mixkit (licence Mixkit : usage dans une vidéo autorisé, redistribution du fichier seul interdite).
- Bruitages : SFX Kit (CC0) dans `~/.cache/banque-sons/sfx-kit`, via `.claude/skills/banque-sons-motion/scripts/get_sounds.sh`.

## Rendu

```bash
npm install                                   # three 0.170
python3 -m http.server 8765 &                 # la page est lue sur http://localhost:8765/index.html
for k in 0 1 2 3; do node render.js chunk $k 4 & done; wait
ls out/chunk_*.mp4 | sort -V | sed "s/^out\///;s/.*/file '&'/" > out/list.txt
ffmpeg -f concat -safe 0 -i out/list.txt -c copy out/video.mp4

python3 audio_v2.py                           # musique + bruitages
python3 audio_v4.py                           # + voix-off
ffmpeg -i out/mix4_raw.wav -af loudnorm=I=-14:TP=-1.2:LRA=11 -ar 48000 out/mix4.wav
ffmpeg -i out/video.mp4 -i out/mix4.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest out/tirelire_v2_voix2.mp4
```

WebGL tourne en logiciel (SwiftShader) : Chromium est lancé avec
`--use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader --ignore-gpu-blocklist`.
`SUB=5` (défaut) = 5 sous-images par image pour le flou de bouger ; `SUB=1` pour un rendu rapide.
