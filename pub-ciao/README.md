# Pub Ciao Energy (concept, pub non officielle)

Modèles 3D des canettes, étiquettes des 4 goûts et scripts de montage pour une pub d'entraînement de 30 s en 9:16.

## Contenu

- `canette/` : la canette 3D (Blender, script Python).
  - `can_fx.py` : script principal. Les modes se choisissent par variables d'environnement : `SPIN4` (rotation des 4 goûts), `HERO3`, `DIVE`, `PEEL`, `ANIM2`. `LOOK2=1` donne l'éclairage studio réaliste (panneaux clairs, drapeaux noirs, lumière de contre).
  - `can.py` : script de la canette d'ouverture (macro avec gouttes).
  - `flav/<goût>/` : étiquettes de Double Litchi (`litchi`), Abricot Framboise (`abricot`), Pêche Blanche (`peche`) et Pomme Rhubarbe (`pomme`). Chaque dossier contient la couleur, la rugosité, le masque métal et le script qui les génère (`label_gen.py`).
  - `drops_h.png`, `drops_mask.png` : gouttes de condensation, pour l'ouverture macro seulement.
  - `s4_final.sh` : commande du rendu final de la rotation des 4 goûts (64 échantillons, 100 %, débruitage OIDN, environ 1 min par image).
- `montage/` : compositing en Python (numpy, OpenCV, PIL, ffmpeg).
  - `spin4_comp.py` : montage de la rotation. `BG=studio` choisit le fond studio animé, qui glisse et bascule avec la canette. `S4DIR` indique le dossier des images rendues.
  - `fonds/studio.py` : fond studio retenu. `exo_anim.py`, `fonds.py` et `fonds4.py` sont les autres pistes.
- `ouverture/comp2.py` : montage de l'ouverture V2.
- `notes/apprentissage.md` : notes sur le rendu, le métal, les transitions et le son.

## Rendu

Blender 5.3 (module `bpy` installé avec pip sous Python 3.13, qui inclut OIDN). `s4_final.sh` utilise un chemin d'environnement virtuel à adapter.

```bash
cd canette && LOOK2=1 FLAGW=0.16 PMUL=1.8 SUNP=10 FORCEVT=Filmic SPIN4=1 OIDN=1 NOISE=0.01 python can_fx.py -- $PWD/s4_final/f_ 64 100
cd ../montage && S4DIR=../canette/s4_final BG=studio python3 spin4_comp.py ciao_4gouts_final.mp4
```

Les images rendues et les vidéos ne sont pas dans le dépôt (trop lourdes).
