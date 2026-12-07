# La roue de la vie — mémoire du projet

Série de vidéos TikTok verticales (9:16). Ce fichier résume toutes les décisions prises.
Le lire en début de session et le mettre à jour à chaque nouvelle décision.

## L'utilisateur
- Parle français : toujours répondre en français, simplement.
- Il décide vite et dit souvent « fais ce qui te semble le mieux » : proposer une
  recommandation claire plutôt qu'une liste d'options.
- Lui proposer la commande (skill) adaptée quand il y en a une
  (/grill-me, /humanizer, /steal, /ffmpeg-skill).
- Ne rien générer (voix, vidéo) avant son feu vert.

## Le concept
- Une **roue** tourne au début et tire un **pays**.
- On suit **toute la vie** d'un personnage né dans ce pays, de la naissance à la mort.
- Narration à la **2e personne** (« Aujourd'hui, la roue décide où tu nais… »).
- **Contraste avec la France** à chaque étape, avec des chiffres.
- Ton **respectueux et factuel** : pas de moquerie, pas de misérabilisme.
- On **alterne** pays riches / pauvres, connus / surprenants.
- Titre à l'écran : **« LA ROUE DE LA VIE · ÉPISODE N »**.

## Format histoire (décidé après l'épisode 1)
- Une vie qui ne se passe pas comme prévu : à chaque âge, une **galère** amusante (inventée) puis une
  **solution** typique du pays, appuyée sur un **vrai chiffre sourcé**.
- Tampons « PROBLÈME ! » (rouge) et « SOLUTION ✓ » (vert), caméra qui zoome et secoue, bruitages.
- Beaucoup de **clichés affectueux** du pays dans les décors (objets, lieux), jamais de moquerie des gens.
- Fin : « Le pays le plus commenté sera le prochain épisode », avec bulles de commentaires.
- Script de référence : `episodes/01-japon/script-histoire.md` (l'ancien `script.md` est la version liste).

## Structure d'un épisode (~60 s)
1. La roue (~3 s) : drapeaux, ralentissement, arrêt sur le pays (choisi à l'avance).
2. 6 étapes de ~8 s : naissance, enfance (6 ans), ado (15 ans), jeune adulte (25 ans),
   famille (~30 ans), vieillesse. Les âges exacts peuvent suivre les données du pays
   (ex. âge moyen au mariage, espérance de vie).
3. Fin : espérance de vie vs France, puis la roue repart : « Quel pays ensuite ? »

## Le visuel
- Inspiré du style « 5 drogues · 1 gars » (compte @histoirecannabique) **sans le copier** :
  personnage cartoon 2D plat, grands yeux expressifs, une couleur de fond par étape,
  barre des âges en haut (icônes / points qui s'allument), chiffres énormes à l'écran,
  sous-titres mot par mot en bas avec le mot clé surligné.
- **Personnage validé : `personnage/planche_personnage.png`** (code : `personnage/character.js`).
  Garçon, cheveux bruns avec un épi, grands yeux ronds, joues rosées,
  **écharpe orange (signature de la série, à tous les âges)**.
  5 âges : bébé, enfant, ado, adulte, vieux (cheveux gris, lunettes, canne).
  6 expressions : neutre, joie, fier, surpris, épuisé, triste/ému.
  Seuls les vêtements, le décor et les objets changent selon le pays.
- Explorations refusées (dans `explorations/`) : 3D doux, néon, papier découpé,
  personnage neutre blanc. L'utilisateur a choisi de garder le premier personnage.

## Production
- Tout est fabriqué **en code** (SVG/HTML animé, rendu MP4 avec Playwright + ffmpeg).
- Voix off : **ElevenLabs** (en attente : clé API ou audio fourni par l'utilisateur).
- Animations et sous-titres calés mot par mot sur la voix (transcription faster-whisper).
- Chaque chiffre doit avoir une **source fiable**, listée dans le script de l'épisode.
- Avant de publier : vérifier avec ffmpeg-skill (`check.py --platform tiktok`),
  viser -14 LUFS et un true peak ≤ -1 dBTP.

## Avancement
- [x] Concept et structure
- [x] Personnage validé
- [x] Script épisode 1 Japon (`episodes/01-japon/script.md`), avec ses sources
- [ ] L'utilisateur veut ajouter des skills avant de générer quoi que ce soit
- [ ] Voix off épisode 1 (clé ElevenLabs refusée pour l'instant : erreur 401)
- [x] Animation de l'épisode 1, version histoire : `episodes/01-japon/video/` (anim.html, decor.js,
      scenes.js, sfx.py). Rendu : `node video/render.js rendu/episode.mp4 [voix.mp3]`, bruitages inclus.
      Sous-titres calés sur le minutage du script, à recaler sur la vraie voix. Les MP4 vont dans `rendu/`.

## Archives
- `archives/chagrin-d-amour/` : ancienne vidéo de l'utilisateur (avant ce concept),
  avec des sous-titres dynamiques ajoutés.

## Images
Les PNG ne sont pas forcément dans le dépôt (trop lourds) : ils se régénèrent depuis le code.
- Planche : ouvrir `personnage/planche.html` avec Playwright, viewport 2400×1500,
  deviceScaleFactor 2, capture d'écran → `personnage/planche_personnage.png`.
- Explorations : `explorations/da.html` et `explorations/neutre.html`, viewport 2040×1310.
