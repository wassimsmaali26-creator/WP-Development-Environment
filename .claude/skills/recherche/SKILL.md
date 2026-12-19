---
name: recherche
description: Raccourci vers la recherche approfondie. Quand l'utilisateur tape /recherche suivi d'un sujet, faire une recherche complète sur ce sujet (plusieurs sources, comparaison, synthèse) en lançant le skill anthropic-skills:deep-research.
---

# /recherche

Ce skill est un raccourci : il fait exactement la même chose que
`anthropic-skills:deep-research`, avec un nom plus court.

## Ce qu'il faut faire

1. Prendre le sujet écrit après `/recherche` (les arguments du skill).
   S'il n'y a pas de sujet, demander en une phrase : « Tu veux que je recherche quoi ? »
2. Lancer le skill `anthropic-skills:deep-research` avec ce sujet comme argument,
   puis suivre ses instructions jusqu'au bout.
3. Écrire le résultat final en français, avec des mots simples.
