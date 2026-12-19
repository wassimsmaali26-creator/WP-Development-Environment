# Bot Vinted : alertes de bonnes affaires sur Telegram

Le bot regarde régulièrement les nouvelles annonces Vinted pour une liste de
marques (sneakers, streetwear, outdoor, doudounes). Il garde seulement celles
qui sont en bon état, sans mot suspect, et assez sous le prix de revente estimé.
Pour chacune, tu reçois une notification Telegram avec :

- la photo, le prix, le coût total (frais Vinted + port) et la marge estimée ;
- un bouton **🛒 Ouvrir et acheter sur Vinted**, qui ouvre l'annonce dans
  l'appli : tu achètes en 2 clics, et la livraison part à l'adresse du compte ;
- deux boutons **✅ Je garde** / **❌ Je passe**, qui enregistrent ta décision.

Le bot **n'achète jamais tout seul**. C'est voulu : Vinted interdit les robots,
et un achat automatique est la meilleure façon de faire bloquer le compte.

## À savoir avant de l'utiliser

- Les conditions de Vinted interdisent les outils automatiques. Le bot va
  doucement (une recherche toutes les quelques secondes, un tour toutes les
  5 minutes environ) et n'achète rien, mais le risque de blocage existe.
  Ne baisse pas les délais.
- Acheter pour revendre demande un compte **Vinted Pro** (donc une entreprise).
  Voir le rapport « Vêtements qui se vendent sur Vinted ».
- Les prix de revente de `config.example.yaml` sont des estimations tirées du
  rapport. Ajuste-les avec les prix des articles vraiment vendus.
- Vinted peut changer son site à tout moment. Si les annonces n'arrivent plus,
  c'est le fichier `vinted_bot/vinted.py` qu'il faut adapter.

## Installation (une seule fois)

1. Installe Python 3.10 ou plus récent : https://www.python.org/downloads/
2. Dans ce dossier, installe les dépendances :
   ```
   pip install -r requirements.txt
   ```
3. Crée ton bot Telegram :
   - dans Telegram, écris à **@BotFather**, envoie `/newbot` et suis les étapes ;
   - il te donne un **token** (une longue suite de caractères) : garde-le secret.
4. Trouve ton **chat id** :
   - envoie un message quelconque à ton nouveau bot ;
   - ouvre dans ton navigateur `https://api.telegram.org/bot<TON_TOKEN>/getUpdates` ;
   - le nombre après `"chat":{"id":` est ton chat id.
5. Copie `.env.example` en `.env` et colle le token et le chat id dedans.
6. Copie `config.example.yaml` en `config.yaml` et ajuste les recherches.

## Utilisation

```
python -m vinted_bot.main --test-telegram   # vérifie que Telegram marche
python -m vinted_bot.main --essai           # affiche les affaires, n'envoie rien
python -m vinted_bot.main                   # lance le bot en continu
```

Arrête le bot avec `Ctrl + C`. Il retient les annonces déjà envoyées et tes
décisions dans le fichier `vinted_bot.db`.

## Brancher ton application plus tard

Mets l'adresse de ton application dans `WEBHOOK_URL` (fichier `.env`). Pour
chaque bonne affaire, le bot lui envoie en plus un message JSON :

```json
{"id": 123, "recherche": "Carhartt", "titre": "Veste Carhartt Detroit",
 "marque": "Carhartt", "taille": "M", "etat": "Très bon état",
 "prix": 15.0, "cout_total": 20.45, "revente_estimee": 40, "marge": 19.55,
 "url": "https://www.vinted.fr/items/123", "photo": "https://..."}
```

## Où le faire tourner

- **Ton ordinateur** : gratuit, mais le bot s'arrête quand l'ordinateur s'éteint.
- **Un petit serveur en ligne** (quelques euros par mois) : il tourne 24 h/24.
  Les mêmes commandes marchent dessus.

## Tests

```
pip install pytest
python -m pytest
```
