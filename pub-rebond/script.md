# Pub Rebond Motion — script v1 (à valider)

Format : vertical 1080×1920, 30 i/s, environ 42 s. Grille musicale de 120 BPM, soit 1 temps = 0,5 s et 1 mesure = 2 s. Il se passe quelque chose à chaque temps ou à chaque demi-mesure.
Style : celui de la vidéo d'entraînement. La caméra ne s'arrête jamais. Les objets se transforment au lieu d'apparaître et de disparaître. Pastilles en verre, textes de 2 mots qui arrivent avec un flou et une glissade. Fonds noir satiné, bleu nuit et blanc bleuté.
Fil rouge : une bille lumineuse qui rebondit (le « rebond » de Rebond Motion). Elle traverse toute la vidéo et relie les plans entre eux.

## Voix off (à générer sur ElevenLabs)

> Votre produit a une seconde.
> Une seconde, avant le scroll.
> Une photo posée ? On passe.
> Une image qui bouge ?
> On s'arrête.
> Une boisson, un parfum, une appli…
> Quel que soit votre produit, il peut prendre vie.
> Vous avez déjà l'idée ? On la construit avec vous.
> Pas encore ? On la trouve ensemble.
> Vous expliquez votre besoin. On s'adapte.
> Et là, le pouce s'arrête. Sur vous.
> Rebond Motion.
> Le portfolio est sur le profil. Écrivez-moi.

(78 mots. Ton posé et sûr, un peu complice. Laisser une vraie respiration avant « On s'arrête. » et avant « Rebond Motion. »)

## Plan par plan

| Temps | Image | Texte à l'écran | Son |
|---|---|---|---|
| 0,0–2,0 | Fond noir satiné. Une bille lumineuse tombe et rebondit 3 fois. À chaque rebond, un morceau du logo Rebond Motion se dessine. | — | 3 rebonds de balle, de plus en plus courts. Une nappe grave monte. |
| 2,0–4,0 | La bille file vers le haut et la caméra la suit dans un fil de cartes photo (produits posés sur fond blanc) qui défilent très vite, avec un flou vertical. | « Une seconde. » puis la pastille minuteur « 0:01 » | Woosh vertical, tics de scroll sur les temps. |
| 4,0–7,0 | Le fil freine d'un coup. Une carte reste au centre : une photo de produit plate et grise. La pastille « Photo posée » se barre, la carte se fait éjecter sur le côté. | « Photo posée. » barrée | Coup de frein, trait de feutre, swipe. |
| 7,0–8,0 | La bille revient et percute la carte. Montée de tension. | « Ça bouge ? » | Montée qui finit 0,1 s avant l'impact. |
| **8,0** | **DROP.** La canette sort de la carte en 3D et tourne. Le fond passe au bleu nuit. | « On *s'arrête*. » (trait bleu lumineux) | Impact + drop de la musique. |
| 8,0–12,0 | La canette tourne, la caméra tourne autour en continu. Gouttes et reflets. | — | Musique pleine, petit souffle sur le passage de caméra. |
| 12,0–19,0 | Transformations sur les temps : canette → flacon de parfum → téléphone (avec une appli qui s'anime à l'écran). Chaque objet se transforme dans le suivant, sans coupe. La pastille d'étiquette glisse : Boisson · Parfum · Appli. | « Votre produit. » → « prend *vie*. » | Un « morph » sonore par transformation, des pops sur les pastilles. |
| 19,0–20,0 | L'objet se contracte en bille lumineuse. | — | Aspiration, puis silence court. |
| 20,0–24,0 | Fond blanc bleuté. La bille devient le curseur d'une barre de recherche en verre qui tape « Votre idée ». Sous la barre, une esquisse en fil de fer (la canette en gris) se remplit de couleur. | « On la *construit*. » | Clavier, un clic sur le bouton bleu. |
| 24,0–28,0 | La barre se vide. Des pastilles pop les unes après les autres : « Votre idée ? », « On cherche », « On trouve ». Puis une coche. | « On *s'adapte*. » | Pops qui montent en hauteur, une coche à la fin. |
| 28,0–34,0 | La caméra recule : tout ça était sur l'écran d'un téléphone posé dans un fil TikTok. Le fil défile… et s'arrête sur la vidéo du produit. Une icône de pouce se pose et ne bouge plus. | « Le pouce *s'arrête*. » | Petite cassure musicale à 28 s puis relance. Swipe, puis un arrêt net. |
| 34,0–40,0 | La bille sort du téléphone, rebondit et devient le logo Rebond Motion. La pastille « @rebondmotion » se tape lettre par lettre. | « Faites bouger *votre* produit. » | La musique s'arrête sur la mesure. Une note seule et chaude. Clavier doux sur le pseudo. |
| 40,0–42,0 | Tenue sur le logo, la bille finit de rebondir. | — | Fin de la note jusqu'au silence. |

## Pourquoi ça accroche (psychologie)
- **Peur de perdre** : « une seconde » transforme l'attention en quelque chose qui manque au client.
- **Contraste immédiat** : photo plate qu'on passe contre produit qui bouge qu'on regarde. La vidéo est la preuve de ce qu'elle dit.
- **Le client se reconnaît** : chaque phrase commence par lui (« votre produit », « vous avez l'idée », « pas encore ? »). Il se situe dans l'une des deux cases.
- **Pas de promesse inventée** : aucun chiffre, aucun faux client.
- **Une seule action à la fin** : le profil, puis un message.

## Prompt musique (ElevenLabs Music, en anglais pour plus de précision)

> Instrumental only, 42 seconds, 120 BPM, modern minimal electronic for a premium product ad.
> 0–8 s: soft pulsing sub bass and muted plucks, tension slowly building, a short riser into 8 s.
> 8 s: clean punchy drop, confident groove with crisp hi-hats and a warm bass, steady until 28 s.
> 28 s: one-bar breakdown, then lift again until 34 s.
> 34 s: everything stops on the bar, one single warm synth note with a long reverb tail fading to silence at 42 s.
> No vocals. Keep the mids clean to leave room for a voice-over.

Si la musique générée ne tombe pas exactement sur ces temps, je la recoupe sur les mesures pour que le drop tombe à 8,0 s.

## Point à régler
Les rendus de canette qu'on a portent l'étiquette Ciao. Pour une pub Rebond Motion, il faut soit refaire l'étiquette avec une marque inventée, soit garder la canette grise (esquisse) puis la colorer sans logo.
