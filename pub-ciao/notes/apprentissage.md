# Notes d'apprentissage : rendu, Blender, transitions (15/12)

## Vitesse de rendu (mesuré sur notre canette, 25 %, gouttes actives)
| Réglage | Temps | Écart vs 512 spp |
|---|---|---|
| Blender 4.0, 64 spp | 8,6 s | 10,4 |
| sans light tree | 5,7 s | 12,6 (même efficacité au final) |
| path guiding | aucun effet ici | |
| rebonds 4 au lieu de 6 | aucun gain | |
| Blender 5.3 + OIDN 16 spp | 2,7 s | image propre |
| Blender 5.3 + OIDN 32 spp | 4,0 s | image propre |
| Blender 5.3, 512 spp sans débruitage | 57 s | référence |

- Blender 5.3.1 avec OIDN existe sur PyPI (`pip install bpy`) : venv `scratchpad/bpyenv`.
  Lancer : `bpyenv/bin/python script.py -- args`. Pas besoin d'accès à blender.org.
- OIDN lisse la buée fine (gouttes de 0,05–0,16 mm). Le garder pour les plans en mouvement
  (rotation rapide, étiquette qui se déroule, rectangle). Gros plan gouttes : pas de débruitage
  ou mélange brut/débruité.
- Le flou de mouvement cache le bruit : dans la rotation rapide on peut descendre en échantillons.
- Clamp indirect : rend un peu plus vite mais assombrit.

## Métal et reflets
- Un métal poli ne montre que ce qu'il reflète. Surface plate face caméra = reflète ce qui est
  derrière la caméra. Il faut une carte lumineuse derrière la caméra (invisible à la caméra),
  sinon l'argent devient gris foncé.
- Une barre lumineuse animée derrière la caméra = un reflet qui balaie le produit (« glint »).
  Ça donne un moment premium sans rien changer à l'objet.
- Côtés : grandes boîtes à lumière en bande. Éviter les murs colorés (ils teintent le métal).

## Gouttes / condensation
- Méthode rapide retenue : carte de hauteur en UV -> bump sur le vernis (coat IOR 1,33).
  37 s par image en gros plan. Les vraies gouttes en géométrie en verre : 27 min, trop lent.
- Les pros : positions et tailles aléatoires, buée fine + gouttes moyennes + grosses + coulures.

## Animation de forme image par image (shape keys)
- Une shape key par image, valeur 1 à son image, 0 aux voisines, interpolation linéaire.
- La Basis doit être la pose de départ, sinon le flou de mouvement à l'image 0 tire les sommets vers
  (0,0,0) et l'objet paraît transparent.

## Transitions canette -> texte (idées, de la plus naturelle à la plus simple)
1. L'étiquette se décolle, se déroule comme un parchemin, s'aplatit face caméra (on lit les
   ingrédients) puis se compresse dans le rectangle lumineux. Prototype : v3/proto_etiquette.mp4.
   Lien avec le texte « Tu sais ce que tu bois ? ».
2. Plongée dans le O de CIAO : la caméra fonce dans le trou violet du O, le violet remplit
   l'écran et devient le fond du rectangle (raccord par la couleur).
3. Raccord par la forme (match cut) : la silhouette de la canette devient le rectangle
   (ce qu'on a en V2).
- Principe général du match cut : un élément commun (forme, couleur, mouvement) relie les
  deux plans ; le mouvement doit continuer dans la même direction et à la même vitesse.

## Blender 5 (pièges appris)
- Looks AgX : noms complets « AgX - Medium High Contrast », « AgX - Punchy »… L'ancien nom
  « Medium High Contrast » est ignoré sans erreur (mon try/except le masquait).
- `action.fcurves` n'existe plus (5.0) : passer par anim_utils.action_get_channelbag_for_slot.
- `mat.use_nodes` inutile (toujours vrai). Compositeur : scene.compositing_node_group.
- Caméra très proche (macro) : `cam.data.clip_start=0.0005`, sinon la surface est coupée.

## Couleur de la marque (mesuré : médiane du violet sur la canette)
| Vue | Violet RGB |
|---|---|
| Photo réelle (capture produit) | 47, 38, 69 |
| AgX - Punchy | 53, 42, 99 (le plus proche) |
| AgX - Medium High Contrast | 63, 52, 123 |
| Khronos PBR Neutral | 72, 36, 129 |
| Filmic Medium High Contrast | 85, 56, 138 |
- Notre canette validée est plus vive que la photo : choix « pub », à garder sauf avis contraire.

## Son (recherches)
- Les sons d'ouverture et de versement changent la perception du goût : on entend la
  carbonatation, la température, et ça fait paraître la boisson plus premium (Spence & Wang,
  Flavour 2015). Pepsi Zero Sugar « Sound and Bubbles » : snap de la canette, glaçons, bulles.
- Un son de marque dans les 2 premières secondes aide le plus la mémorisation (étude System1 x TikTok).
- Méthode de montage : caler la transition sur un changement de la musique, avec une montée
  (riser ou whoosh avec réverbération) juste avant, et un effet visuel sur l'impact.
- Pour nous : « psst » d'ouverture + pétillement très proche (ASMR) au début ou sur le CLAC,
  whoosh sur la rotation rapide, impact grave + scintillement quand le rectangle s'ouvre.

## Plongée dans le O (prototype v3/proto_plongee_O.mp4)
- Distance caméra en exponentielle (d = D0·(D1/D0)^e) : vitesse perçue constante, effet « on
  fonce dedans ». Finir à 6,5 mm de la surface pour être entièrement dans le violet.
- Au bout, les gouttes deviennent de grosses perles : très beau en macro, bon fond pour le texte.
- Dézoom vers le rectangle : l'image intérieure ne doit jamais être plus petite que le cadre
  (sinon bandes noires).
