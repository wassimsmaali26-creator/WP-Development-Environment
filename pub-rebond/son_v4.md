# Rebond Motion v4 — le son (d'après la vidéo d'entraînement)

## Ce que j'ai entendu dans leur vidéo

Analyse : voix et musique séparées (Demucs), puis écoute par modèles (earshot : AudioSet + CLAP) et mesures. Les genres et les noms des sons sont des estimations des modèles, pas des certitudes.

### Leur musique

- **Style** : électro minimale, entre glitch-hop et beat lo-fi. Ambiance « futuriste » et « mystérieuse » (c'est ce que les modèles entendent le plus souvent).
- **Sons qui la composent** : des petits sons ronds et mouillés (« bulles », « gouttes d'eau », « plop »), une basse très grave (Sol, environ 50 Hz) qui pulse comme **un battement de cœur**, quelques notes de glockenspiel.
- **Tempo** : environ 90 BPM en sensation, que l'analyse lit aussi comme 122 BPM (rythme à mi-temps). Le rythme est **peu marqué** : pas de gros temps réguliers. C'est ce qui la rend intrigante, on ne sait jamais où tombe le prochain son.
- **Tonalité** : Mi mineur (estimation).
- **Volume** : la musique reste forte, à peine 3 dB sous la voix. Elle ne disparaît jamais derrière la voix.
- **Structure** : elle change de partie plusieurs fois (vers 18 s, 22 s, 64 s) et **se coupe net** pour souligner un moment (0,75 s, 73 s), puis repart avec un coup.

### Leurs bruitages

Environ **6 sons par seconde** (musique et bruitages ensemble). Chaque sorte d'action a son propre son :

| Ce qui se passe à l'image | Leur son |
|---|---|
| Ouverture, gros changement de plan | « Whoosh » rapide plus un coup sourd (kick) |
| Un texte ou un élément qui glisse | « Whip » court (passage d'air) |
| Un élément qui apparaît | Goutte d'eau, bulle, « plop » |
| Un interrupteur, un bouton | Petit « tap » d'interface |
| Une révélation | Note de glockenspiel, « ding » |
| Juste avant un changement | Souffle inversé (cymbale à l'envers) |
| Les moments forts | Coup sourd (kick) |

C'est cohérent avec ce que tu dis : la musique et les bruitages se mélangent tellement qu'on ne sait plus où finit l'une et où commencent les autres. Les bulles de la musique ressemblent aux bulles des bruitages.

## Prompt musique pour ElevenLabs Music (à coller tel quel)

> Instrumental, 38 seconds. Minimal electronic glitch-hop with a mysterious, futuristic, intriguing mood. 120 BPM in half-time feel (groove at 60), E minor. Sparse and playful: round wet plucks that sound like bubbles and water drops, a soft deep sub bass pulsing like a heartbeat, light glockenspiel notes, crisp clicky percussion, no heavy drums, no vocals, no melody that dominates. Clean, modern, premium tech-ad sound, mostly mono, punchy but not loud.
> Structure: 0:00 one muffled heartbeat hit then near silence. 0:01–0:07 sparse bubbly plucks and ticking clock-like hi-hats, building curiosity. 0:07 drop: sub bass and groove enter fully. 0:07–0:19 steady intriguing groove. 0:19–0:25 breakdown: almost silence, one sustained soft pad note, rising plucks. 0:25–0:29 groove returns. 0:29 hard stop, full silence for 3 seconds. 0:32–0:36 groove restarts lightly. 0:36 three short bouncing notes descending, then a single soft note fading out until 0:38.

## Les bruitages pour notre script v4

Même logique que chez eux : **un type d'action = un son**, et les sons sont choisis pour se fondre dans la musique (bulles, gouttes, tic-tac).

| Temps | Mot | Son |
|---|---|---|
| 0,0 | « Stop. » | Coup sourd grave et arrêt net de la musique |
| 0,8 | « prouve » | Tic d'horloge |
| 1,6 | « trente secondes » | Tic-tac qui démarre et devient le rythme de la musique |
| 3,0 | « scrollez » | « Swish » rapides, un par photo |
| 4,0 | « aussi » | Le même « swish », en écho |
| 5,0 | « posée » | Silence d'une demi-seconde (le vide fait le travail) |
| 5,5 | « passent » | « Swish » sec vers le haut |
| 6,0 | « ailleurs » | « Whoosh » qui part vers la droite (panoramique) |
| 7,0 | « regardez » | **Drop** + coup sourd + grosse goutte |
| 8,0 | « encore là » | Le tic-tac revient sur le rythme |
| 9,5–11,5 | « suit », « bouge » | Petits « plops » qui suivent la boule |
| 13 / 14,5 / 16 | « boisson », « parfum », « appli » | Aspiration puis bulle, à chaque morph |
| 19 | « imaginez » | Presque silence, une note tenue |
| 20,5 | « Ici. » | « Plop » de goutte |
| 21,5 / 22,5 / 23,5 | « tourne », « brille », « envie » | Trois notes de glockenspiel qui montent |
| 25 | « partait » | Le même « whoosh » qu'à 6 s (le cerveau fait le lien) |
| 26,5 | « reste. » | Petit « tap » de validation |
| 29 | « trente et une secondes » | Coupure totale, puis un seul « ding » |
| 31 | « Preuve faite. » | Coup sourd, comme un tampon |
| 32 | « Envoyez » | Son d'envoi de message |
| 35,5 | « Rebond » | 3 rebonds de bulle, sur le temps, puis la note finale |

## Les réglages du mixage

- La musique reste forte : environ 3 à 6 dB sous la voix, comme chez eux (pas 11 dB comme dans notre v2).
- Les bruitages sont au centre, secs (pas de grosse réverbération).
- Volume final : -14 LUFS, crête à -1,5 dB.
- On calera tout sur les vrais temps de la nouvelle voix.
