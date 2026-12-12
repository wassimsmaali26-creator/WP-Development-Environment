---
name: banque-sons-motion
description: Banque de sons libres de droits (CC0, usage commercial sans crédit) pour le motion design et les vidéos produit - whoosh, pops, clics, impacts, risers, shimmers, transitions, interface. Use whenever a motion design / promo / explainer / TikTok video needs sound effects, or the user asks for "sons", "bruitages", "SFX", "sound design", "banque de sons". Downloads the libraries in one command, then picks each sound from what happens on screen and places it on its sync point.
---

# Banque de sons motion design (CC0)

Les sites de sons habituels (Mixkit, Freesound, Pixabay, Kenney) peuvent être bloqués par le réseau : ces banques viennent de GitHub.

## 1. Installer (une fois par session, ~1 min)
```bash
bash .claude/skills/banque-sons-motion/scripts/get_sounds.sh          # ~180 Mo
bash .claude/skills/banque-sons-motion/scripts/get_sounds.sh --full   # + Meta Open Sound (~260 Mo)
```
Les sons arrivent dans `~/.cache/banque-sons/` (ou `$SFX_DIR`).

| Dossier | Contenu | Licence |
| --- | --- | --- |
| `sfx-kit/` | **La banque principale.** 320 sons faits pour le motion design (28 catégories), WAV 48 kHz 24 bits. `sounds.json` donne pour chaque son son usage, ce qu'il faut éviter et son **point de synchro**. `GUIDE.md` = quel son pour quelle action à l'écran. | CC0 (Wyzowl) |
| `editin/` | 57 sons de montage : whoosh, risers, glitches, clics, pops. | CC0 |
| `kenney/` | Interface Sounds, Impact Sounds, Digital Audio. | CC0 (Kenney) |
| `meta-open-sound/` | (--full) instruments + sons de jeu et de VR. | CC0 (Meta) |

## 2. Choisir et caler
1. Lire `sfx-kit/GUIDE.md` (tableau « À l'écran → sons ») et `sfx-kit/catalogue.md`.
2. Pour chaque action visible (texte qui apparaît, carte qui glisse, logo qui tombe, transition), un son, **calé sur son point de synchro** (`sounds.json`), pas sur le début du fichier. Un riser se cale sur sa fin.
3. Règles qualité :
   - le son tombe pile sur l'image, ni avant ni après ;
   - varier : ne pas répéter le même fichier deux fois de suite (prendre les variantes `-soft/-medium/-hard`) ;
   - environ 1 effet par seconde sur une vidéo rythmée, moins sur une vidéo « premium » ;
   - un lit sonore grave ou une musique sous les effets ; les effets restent au-dessus sans saturer ;
   - mixage final à −14 LUFS, true peak −1 dB.
4. Mixer en code (numpy / ffmpeg `adelay` + `amix`), puis `loudnorm=I=-14:TP=-1`.

## 3. Licences
Tout est CC0 : utilisable dans des vidéos clients et des pubs, sans crédit. Ne pas revendre les sons seuls comme banque de sons.
