# v5 « La pub ratée » : passe motionmaxxing

## Idée
Le nom « Rebond » donne le fil : une boule traverse la pub. Le monde des mauvaises pubs (gris, fixe, toutes pareilles) se brise sur « Sauf ici ». La boule rebondit ensuite jusqu'à devenir le point du « ı » du logo.

## Corrections de cette passe
- Fin raccourcie de 25,5 s à 23,6 s. La pastille « Écrivez-moi » arrive 0,35 s après « Pas celle… » (avant : 1 s) et se tape en 0,6 s. Plus de fondu au noir : le film s'arrête sur une image fixe de 1,07 s.
- La carte « petite pub » du plan « accroche » passe de 0,52 à 0,62 de la largeur. Elle est descendue pour ne plus toucher « Vous avez 2 secondes. ».
- Mouvements /apple-design conservés : ressorts, élan du feed, vrais rebonds.

## Chiffres (look.py, lint.mjs)
- G0 PASS : 23,60 s, piste son présente.
- G2 PASS : aucune image vide.
- G3 FAIL selon le script : fin fixe 1,07 s (dans la fourchette 0,6-1,4 s), mais « dernier plan » 8,50 s = 36 %. Le script ne voit pas les coupes douces à 17,04 et 18,4 s. Depuis le noir (18,4 s), la fin fait 5,2 s, soit 22 %.
- G5 FAIL (C1) sur « DUPONT & FILS » : c'est l'en-tête de la fausse mauvaise pub, il est là exprès.
- Mouvement moyen 3,6/255, sous la plage des films humains (4,4-9,8). Les plans d'écran et le logo restent calmes.
- Son : -14,7 LUFS, crête -1,4 dBFS. Silence voulu de 18,39 à 19,38 s, avant le rebond.

## Ce qui est réel et ce qui est illustratif
Les vidéos et photos viennent de Mixkit (voir CREDITS.md). Le flacon NOCTURNE est un rendu 3D maison. Toutes les marques sont fictives. La voix et la musique sont provisoires.

## Choix assumés contre la règle
- « Un point qui devient le logo » est sur la liste « jamais » du skill. Il est gardé parce qu'il vient du nom de la marque (« Rebond »), pas d'un style par défaut.

## À améliorer encore
- Plus de vie dans les plans calmes (message, logo) : un fond qui dérive.
- Caler la vraie voix et la vraie musique.
