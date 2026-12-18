# Rebond Motion v5 — « La pub ratée » : brief complet

Ce document est la référence de fabrication. Toute décision de la vidéo s'appuie dessus. Une modification se fait ici d'abord, puis dans le code.

---

## 1. L'objectif

**Ce que la vidéo doit faire :** montrer à un commerçant ou une marque, en 30 secondes, la différence entre une pub qu'on scrolle et une pub qui arrête le pouce. Il doit se dire : « ma pub, c'est la mauvaise ». Ensuite, il écrit à Rebond Motion.

**La rupture :** la vidéo commence comme les pubs que tout le monde ignore (grises, logo géant, promo). Puis elle casse ce moule devant le spectateur. Elle prouve ce qu'elle dit : si on la regarde jusqu'au bout, c'est qu'elle applique les règles.

**Cible :** commerçants, petites marques, e-commerçants, restaurants, salons. Ce sont des gens qui font déjà de la pub et qui ne savent pas pourquoi elle ne marche pas.

**Plateformes :** TikTok, Reels, Shorts.

---

## 2. Règles à respecter (non négociables)

1. Vouvoiement partout (« vous »).
2. Aucune mention d'IA, ni dans l'image, ni dans la voix, ni dans la légende.
3. Aucune vraie marque. La « pub ratée » est fictive : « DUPONT & FILS, Leader depuis 1998 ». Aucun logo existant.
4. Aucun chiffre ni aucune promesse inventés (pas de « +300 % de ventes »). Le « -20 % » sert uniquement de décor dans la pub ratée.
5. Ne pas copier les vidéos de référence : on reprend la structure, le rythme et l'ambiance sonore, pas leurs images, leurs phrases ni leur marque.
6. Les images de banque viennent de Mixkit (licence Mixkit, libre d'usage). Elles sont créditées dans `CREDITS.md`.
7. Travailler étape par étape : attendre l'accord de l'utilisateur avant chaque gros rendu.

---

## 3. Les deux références et ce qu'on en garde

### Référence 1 : « Le Velours » (structure et style d'interface)

Fichier : `54c52502-…mp4`, 36,8 s, 16:9.

| Ce qu'elle fait | Mesure | Ce qu'on garde |
|---|---|---|
| Situation que tout le monde vit (« Ce soir, vous cherchez un restaurant ») | 0 à 2,8 s | On ouvre sur « Vous scrollez. » |
| Action qui fait mal (5 onglets → 1) | 2,9 à 5,6 s | « Pub. Pub. Pub. » puis « Personne ne s'arrête » |
| La vraie raison (« Pas parce que… parce que… ») | 6,5 à 11,2 s | « Même logo. Même promo. Même photo. » |
| Miroir (« Avouez, vous faites pareil ») | 12,4 à 15,2 s | Le spectateur se reconnaît dans le pouce qui scrolle |
| Point de lumière, puis 3 preuves montrées | 16 à 26,9 s | Les 3 règles montrées à l'écran |
| Phrase de fin + logo, **1 s de silence** avant | 26,9 à 33,6 s | « Votre pub. Pas celle de tout le monde. » |
| Palette | `#0D0F1B` 34 %, `#090A10` 25 %, `#111529` 20 %, `#1D2146` 10 % | Fond bleu nuit identique |
| Texte | 3 mots par sous-titre, mots secondaires en gris `#72758E`, mot clé en bleu | Même hiérarchie de couleurs |
| Son | glitch-hop minimal, bulles, sub-basse, glockenspiel, environ 6 sons/s | Densité de bruitages |

### Référence 2 : pub voiture « IA Motion Studio » (énergie, son, montage)

Fichier : `4b023863-ScreenRecording…mp4`, 25,2 s, vertical.

| Ce qu'elle fait | Mesure | Ce qu'on garde |
|---|---|---|
| Phrases de 2-3 mots (« Même lumière. Même texte. Même pub. ») | voix sûre et froide, silences | Même découpage des phrases |
| Coupe toutes les 1 à 1,5 s | environ 20 plans en 25 s | Même cadence au début |
| Sous-titres petits, gras, en MAJUSCULES, au centre | environ 4 % de la hauteur | Même style de sous-titres sur les plans de rue |
| Basse grave sur les phrases clés | vers 45-70 Hz | Une basse sur chaque mot fort |
| Whoosh sur chaque coupe, verre qui casse sur « Sauf ici » | environ 7 sons/s | Même logique, et le bris de verre est notre pivot |
| Musique sombre, tendue (techno / future bass) | environ 136 BPM ressenti en demi-temps, musique 10 dB sous la voix | Prompt musique ElevenLabs (section 7) |
| Volume final | -13,8 LUFS | -14 LUFS |

---

## 4. Format technique

- **Vertical 1080 × 1920, 30 images/s**, H.264 (CRF 14), son AAC 256 kbit/s, 48 kHz.
- **Durée : 30 s environ.** Elle est fixée par la vraie voix, et chaque repère est recalé sur ses mots.
- **Zones de sécurité TikTok :** aucun texte important dans les 220 px du haut, dans les 380 px du bas, ni dans les 140 px de droite.
- **Moteur :** HTML/JS image par image (comme la v4) + séquences 3D déjà rendues (parfum NOCTURNE, téléphone). Rendu en 4 morceaux.
- **Son final :** -14 LUFS intégré, crête vraie ≤ -1,5 dBTP.

---

## 5. Direction artistique

### Deux mondes qui s'opposent

| | Monde « pub ratée » | Monde « bonne pub » |
|---|---|---|
| Couleurs | Désaturé (saturation 15 %), gris-beige, jaune criard pour le « -20 % » | Bleu nuit `#0D0F1B` → `#111529`, accent bleu électrique `#3B5BFF`, reflets blancs |
| Police | Arial Black / Impact, texte trop gros, centré, ombre portée basique | Inter 600-800, serrée (letter-spacing -0,03 em) |
| Mouvement | Rien ne bouge, ou un zoom linéaire mou | Tout respire : micro-poussée de 2 %/s, entrées floues, rebonds légers |
| Lumière | Plate | Onde lumineuse bleue en bas d'écran, point de lumière qui guide l'œil |
| Son | Musique d'ascenseur étouffée, aucun bruitage | Sub-basses, whoosh, clics, scintillements |

### Typographie

- **Sous-titres « rue »** (plans de banque d'images) : Inter 800, MAJUSCULES, 46 px, letter-spacing 0,02 em, blanc, ombre `0 2px 12px rgba(0,0,0,.6)`, centrés vers y = 1150.
- **Titres de règle :** Inter 700, 92 px, blanc ; mot secondaire en gris `#72758E` ; mot clé en `#3B5BFF`.
- **Pub ratée :** Arial Black 120 px pour « DUPONT & FILS », 54 px pour « Leader depuis 1998 », et une étoile jaune `#FFD400` avec « -20 % » en rouge `#E10600`.

### Images de banque (Mixkit, déjà téléchargées dans `scratchpad/v4/stock_dl/`, à trier) et à chercher

- Rue de nuit sous la pluie, vitrines éclairées, passants avec parapluies.
- Pouce qui scrolle sur un téléphone, en gros plan.
- Photo de stock « corporate » (poignée de main, bureau) pour la pub ratée.

### Produit « bonne pub »

Le **parfum NOCTURNE** (rendu 3D maison, verre bleu nuit, 60 images de rotation). Il est fictif, donc aucun problème de marque.

---

## 6. Voix-off

**Voix :** Atma (ElevenLabs), modèle Eleven v3, stabilité Natural. 3 générations, on garde la meilleure.

```
[cold, confident] Vous scrollez.

[flat] Pub. [flat] Pub. [flat] Pub.

[unimpressed] Même logo. Même promo. Même photo.

[dry] Résultat ? [slowly] Personne ne s'arrête.

[knowing, a bit amused] Avouez... vous faites pareil.

[long pause] [low, intense] Sauf ici.

[confident] Une accroche, avant le logo.
Une image qui bouge.
[warmly] Un message qui parle de vous.

[softly, slowly] Et là... le pouce s'arrête.

[long pause] [warm, proud] Rebond Motion.
[confident, smiling] Votre pub. Pas celle de tout le monde.
```

**Intention :**
- De 0 à 9 s, froide et blasée : elle décrit ce que tout le monde fait.
- « Sauf ici » est grave et presque chuchoté, c'est le pivot.
- Ensuite elle devient chaleureuse et sûre d'elle.
- Elle finit sur un sourire.

**Montage voix :** la prise est découpée phrase par phrase. Chaque phrase est posée sur son plan. Les silences sont réglés au montage : 0,9 s avant « Sauf ici », 1 s avant « Rebond Motion ».

---

## 7. Musique

**Prompt ElevenLabs Music (35 s) :**

```
Dark, tense minimal electronic track for a premium ad, 35 seconds, around 136 BPM but with a sparse, half-time feel. Deep sub-bass hits around 50 Hz that land like heavy footsteps, glitchy textures, short metallic clicks, cold atmosphere like a city street at night in the rain. 0-11s: restrained and grey, filtered, almost no melody, tension slowly building. At 11s: a sudden hard drop with a huge sub-bass impact, the track opens up, wider and brighter, a subtle modern synth motif enters, confident and cool. 26-28s: a short riser, then complete silence for one second. 29-35s: one single deep warm note that fades out. Instrumental only, no vocals, no drums too busy, leaves space for a voice-over.
```

**Montage musique :**
1. Le « drop » de la musique est déplacé sur le mot « ici ». La coupe se fait sur une mesure.
2. Avant « ici », filtre passe-bas (environ 500 Hz) : son étouffé, comme sous l'eau, puis ouverture d'un coup.
3. Coupure nette sur « s'arrête », 1 s de silence total, puis une seule note grave sur « Rebond Motion ».
4. Musique 8 à 10 dB sous la voix. Elle baisse de 4 dB pendant chaque phrase (ducking de 120 ms).

---

## 8. Découpage plan par plan

Les temps sont indicatifs. Ils seront recalés sur les mots de la vraie voix (comme pour la v4, avec `align.py`).

| # | Temps | Voix | Image (ce qu'on voit, exactement) | Mouvement | Sons (banque sfx-kit) |
|---|---|---|---|---|---|
| 1 | 0,0 à 1,2 | « Vous scrollez. » | Faux fil vertical : 6 cartes de pubs grises défilent vers le haut, flou de vitesse | Défilement 3 200 px/s qui ralentit, flou vertical de 18 px | `swipe-fast-firm` à 0,0 ; `click-tap-soft` à chaque carte qui passe le centre |
| 2 | 1,2 à 1,7 | « Pub. » | Carte 1 : « DUPONT & FILS », logo géant, photo de poignée de main | Arrêt sec, pas d'animation (c'est voulu) | `bass-808-short` -6 dB |
| 3 | 1,7 à 2,2 | « Pub. » | Carte 2 : « MAISON LEBLANC », « -20 % » dans une étoile jaune | Coupe sèche | `bass-808-short` -6 dB, hauteur +3 % |
| 4 | 2,2 à 2,8 | « Pub. » | Carte 3 : « GARAGE MARTIN », photo de bureau | Coupe sèche | `bass-808-short` -6 dB, hauteur +6 % |
| 5 | 2,8 à 3,6 | « Même logo. » | Les 3 logos côte à côte, s'empilent en grille 3 × 3 | Zoom avant rapide (6 images), puis immobile | `whoosh-fast-medium` + `click-snap-soft` |
| 6 | 3,6 à 4,4 | « Même promo. » | 9 étoiles « -20 % » identiques | Même zoom | `whoosh-fast-medium` + `click-snap-soft` |
| 7 | 4,4 à 5,3 | « Même photo. » | 9 poignées de main identiques | Même zoom | `whoosh-fast-medium` + `click-snap-soft` |
| 8 | 5,3 à 6,5 | « Résultat ? » | Plan de banque : rue de nuit sous la pluie, vitrines avec la même affiche grise. Sous-titre « RÉSULTAT ? » | Poussée caméra 3 % | `bass-rumble-medium` -10 dB |
| 9 | 6,5 à 8,6 | « Personne ne s'arrête. » | Gros plan : un pouce balaie, les pubs filent. Sous-titre « PERSONNE NE S'ARRÊTE. » | Le défilement accélère, désaturation totale, l'image s'assombrit de 30 % | `swipe-fast-soft` × 3, `riser-1s-strong` qui finit à 9,6 |
| 10 | 8,6 à 9,6 | (silence) | Écran figé sur une pub grise, le grain monte | Rien ne bouge, sauf le grain | Musique coupée à 50 %, souffle seul |
| 11 | 9,6 à 10,8 | « Sauf ici. » | **L'écran se brise comme du verre** (environ 40 éclats triangulaires qui partent en rotation). Derrière : fond bleu nuit, le parfum NOCTURNE apparaît dans une lumière | Éclats : 14 images, ease-out, gravité légère. Flash blanc 30 % sur 3 images | **DROP** : `boom-hit-strong` + `bass-sub-drop-medium` + bris de verre (à trouver : Mixkit SFX « glass break ») + `shimmer-medium-sparkle` |
| 12 | 10,8 à 13,2 | « Une accroche, avant le logo. » | La pub ratée revient en petit, à gauche. Son logo géant est **éjecté** vers le haut. Une accroche blanche « Vous avez 2 secondes. » prend sa place | Éjection : 8 images, flou de mouvement. Accroche : entrée floue (flou 12 px → 0, échelle 0,96 → 1, 10 images) | `whoosh-fast-soft` + `pop-medium-in` |
| 13 | 13,2 à 15,2 | « Une image qui bouge. » | La photo figée de poignée de main **se transforme** en parfum NOCTURNE qui tourne lentement | Morph 10 images, puis rotation lente (24°/s) | `transform-morph` + `shimmer-short-soft` |
| 14 | 15,2 à 17,8 | « Un message qui parle de vous. » | Texte « Nous sommes leader depuis 1998 » ; un trait bleu le **barre** ; « Vous » arrive en grand en `#3B5BFF` | Barre : 8 images de gauche à droite. « Vous » : rebond 6 % | `click-latch-medium` sur le trait, `impact-light-firm` sur « Vous » |
| 15 | 17,8 à 20,8 | « Et là… le pouce s'arrête. » | Retour au fil vertical, mais cette fois la pub NOCTURNE est dedans. Le défilement **freine et s'arrête pile dessus**. Le pouce reste posé | Décélération exponentielle sur 1,2 s, puis une micro-secousse de 4 px | `swipe-medium-soft` qui ralentit, `click-snap-soft` à l'arrêt, `riser-1s-soft` |
| 16 | 20,8 à 21,8 | (silence 1 s) | Noir avec un seul point de lumière bleu au centre | Le point pulse une fois | **Silence total** (musique et bruitages coupés) |
| 17 | 21,8 à 23,4 | « Rebond Motion. » | Le point de lumière rebondit 3 fois et devient le point du « i » de « Rebond Motıon » | Rebonds amortis (240, 120, 50 px), atterrissage écrasé à 12 % | `impact-light-soft` à chaque rebond (-4, -9, -14 dB), `tone-ding-low` à l'atterrissage |
| 18 | 23,4 à 26,5 | « Votre pub. Pas celle de tout le monde. » | Sous le logo : « Votre pub. » en blanc, puis « Pas celle de tout le monde. » en gris `#72758E` | Entrées floues, décalage de 80 ms par mot | `pop-small-in` doux, `sting-warm-long` -12 dB |
| 19 | 26,5 à 30,0 | — | Pastille en verre « Écrivez-moi · @rebondmotion » qui se tape lettre par lettre | Frappe à 14 lettres/s, puis fondu au noir sur 0,5 s | `keyboard-letter-soft` -17 dB, queue de la note grave |

---

## 9. Règles de mouvement (le « peps »)

1. **Aucun plan immobile plus de 1,5 s**, sauf les plans 2 à 4 et 10, qui sont immobiles exprès (le monde ennuyeux).
2. **Entrées :** 6 à 10 images, courbe `cubic-bezier(.16,1,.3,1)` (sortie rapide, arrivée douce), flou 12 px → 0, échelle 0,96 → 1. Jamais d'apparition depuis une échelle 0.
3. **Sorties :** 2 fois plus rapides que les entrées (4 à 6 images), avec flou de mouvement.
4. **Rebonds :** dépassement de 6 % au maximum, un seul aller-retour.
5. **Coupes sur la voix :** chaque coupe tombe entre 0 et 2 images avant le début du mot.
6. **Chaque mot qui décrit une action est montré au même instant** : « bouge » → ça bouge, « s'arrête » → ça s'arrête, « avant » → l'accroche passe devant.
7. **Le flou de mouvement** (5 sous-images mélangées) est appliqué à tout ce qui va vite.
8. **Le point de lumière guide l'œil :** il est présent aux moments 11, 16 et 17, et c'est lui qui « choisit » ce qu'on regarde.

---

## 10. Son : le mixage

| Piste | Niveau | Remarques |
|---|---|---|
| Voix | référence, vers -16 LUFS sur la piste | Légère compression (ratio 3:1), passe-haut à 80 Hz |
| Musique | 8 à 10 dB sous la voix | Passe-bas avant « ici », ducking de 4 dB sur la voix |
| Bruitages | environ 7 événements/s au total (musique + bruitages) | Secs, centrés, sans grosse réverbération |
| Master | -14 LUFS, ≤ -1,5 dBTP | Normalisation finale (loudnorm) |

**Les 3 moments les plus forts du son :**
1. Le **drop** sur « ici », le moment le plus fort de toute la vidéo.
2. Le **silence total** de 1 s avant « Rebond Motion ».
3. La **note grave** sur le logo, environ 12 dB sous le drop.

**À trouver :** un vrai bruit de verre qui casse (Mixkit Sound Effects, licence libre), car la banque sfx-kit n'en a pas. Il faut le vérifier à l'écoute (earshot `realness`).

---

## 11. Légende TikTok (à publier avec la vidéo)

```
Votre pub dure 2 secondes. Après, c'est le pouce qui décide. 👇 Écrivez-moi en bio.
#publicite #motiondesign #commercant #marketing
```

---

## 12. Ordre de fabrication (avec un accord à chaque étape)

1. ☐ L'utilisateur génère la voix (section 6) et la musique (section 7), puis les envoie.
2. ☐ Transcription mot par mot, calage des repères (`align.py`).
3. ☐ Tri des images de banque et recherche du bruit de verre.
4. ☐ Images clés des plans 1, 11, 14 et 17 envoyées pour validation. **Attendre l'accord.**
5. ☐ Construction de tous les plans, puis planche de contrôle (12 images).
6. ☐ Bruitages + montage musique + mixage.
7. ☐ Rendu complet (environ 6 min), contrôle du volume, envoi.
8. ☐ Sauvegarde du code et du rendu sur la branche.

---

## 13. Vérifications avant envoi

- [ ] Chaque mot d'action est montré au moment exact où il est dit (écart ≤ 2 images).
- [ ] Le drop musical tombe sur « ici » (écart ≤ 1 image).
- [ ] La seconde de silence avant « Rebond Motion » est totale.
- [ ] Aucun texte dans les zones masquées par TikTok.
- [ ] Aucune vraie marque, aucune mention d'IA, aucun chiffre inventé.
- [ ] -14 LUFS (± 0,5), crête ≤ -1,5 dBTP.
- [ ] 900 images exactement pour 30 s (à ajuster selon la durée finale).
- [ ] Crédits Mixkit à jour dans `CREDITS.md`.
