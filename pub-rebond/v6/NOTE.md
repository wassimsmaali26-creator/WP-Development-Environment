# Rebond Motion v6 : « Suivez la balle »

27 s, 1080x1920, 30 i/s. Une seule balle, aucune coupe : à chaque rebond, elle devient le plan suivant.
Style : `teardowns/troiscoups-style/teardown.md`.

- Tout est calé sur 124 BPM : les rebonds tombent sur les temps 2, 5, 8, 11, le produit apparaît sur le temps 24, le logo sur le temps 44.
- Voix **provisoire** (Kokoro, voix française libre). `code/kvo2.py` recale une nouvelle voix sur les temps.
- Produits, balle et flacon : rendus 3D maison (Blender), marques fictives.
- Musique : Mixkit, piste 623 (licence gratuite Mixkit). Bruitages : SFX Kit (Wyzowl), CC0.

Rendu : `node r.js c <morceau> <total>`, puis assemblage ffmpeg avec `mix.wav`.
