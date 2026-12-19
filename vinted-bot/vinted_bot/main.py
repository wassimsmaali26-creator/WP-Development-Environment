"""Point d'entrée du bot.

  python -m vinted_bot.main              lance le bot en continu
  python -m vinted_bot.main --une-fois   fait un seul tour et s'arrête
  python -m vinted_bot.main --essai      affiche les affaires sans rien envoyer
  python -m vinted_bot.main --test-telegram   envoie un message de test
"""

from __future__ import annotations

import argparse
import logging
import random
import time
from pathlib import Path

import requests

from .config import Config, charger_config, charger_env
from .notify import Telegram, envoyer_webhook, texte_alerte
from .scoring import evaluer
from .storage import Memoire
from .vinted import ClientVinted, SiteChange

log = logging.getLogger("vinted_bot")
DOSSIER = Path(__file__).resolve().parent.parent


def traiter_clics(telegram: Telegram | None, memoire: Memoire) -> None:
    if not telegram:
        return
    try:
        decalage = int(memoire.lire("telegram_offset", "0"))
        clics, decalage = telegram.lire_clics(decalage)
        memoire.ecrire("telegram_offset", str(decalage))
        for annonce_id, choix in clics:
            memoire.decider(annonce_id, choix)
            log.info("Décision pour %s : %s", annonce_id, choix)
    except requests.RequestException as err:
        log.warning("Impossible de lire les clics Telegram : %s", err)


def un_tour(config: Config, client: ClientVinted, memoire: Memoire, telegram: Telegram | None, essai: bool) -> int:
    trouvees = 0
    for i, recherche in enumerate(config.recherches):
        if i:
            time.sleep(config.pause_entre_recherches + random.uniform(0, 3))
        try:
            annonces = client.chercher(recherche.mots_cles, recherche.prix_max)
        except (requests.RequestException, SiteChange, ValueError) as err:
            log.warning("Recherche « %s » impossible : %s", recherche.nom, err)
            continue
        cle_init = f"initialisee:{recherche.nom}"
        if not essai and memoire.lire(cle_init) != "oui":
            # Premier passage : on mémorise ce qui est déjà en ligne sans l'envoyer,
            # pour ne recevoir ensuite que les NOUVELLES annonces.
            for annonce in annonces:
                memoire.marquer_vue(annonce.id)
            memoire.ecrire(cle_init, "oui")
            log.info("Recherche « %s » initialisée (%d annonces mémorisées).", recherche.nom, len(annonces))
            continue
        for annonce in annonces:
            if memoire.deja_vue(annonce.id):
                continue
            affaire = evaluer(annonce, recherche, config)
            if affaire is None:
                memoire.marquer_vue(annonce.id)
                continue
            if essai:
                print("\n" + texte_alerte(affaire) + f"\n{annonce.url}")
                trouvees += 1
                continue  # en mode essai, on ne mémorise rien
            try:
                if telegram:
                    telegram.envoyer_affaire(affaire)
                if config.webhook_url:
                    envoyer_webhook(config.webhook_url, affaire)
            except requests.RequestException as err:
                log.warning("Alerte non envoyée (%s), je réessaierai au prochain tour.", err)
                continue
            memoire.marquer_vue(annonce.id)
            memoire.enregistrer_affaire(annonce.id, annonce.titre, annonce.prix, affaire.marge, annonce.url)
            trouvees += 1
        traiter_clics(telegram, memoire)
    return trouvees


def main() -> None:
    parser = argparse.ArgumentParser(description="Bot qui surveille les bonnes affaires sur Vinted.")
    parser.add_argument("--config", default=str(DOSSIER / "config.yaml"))
    parser.add_argument("--une-fois", action="store_true", help="un seul tour puis arrêt")
    parser.add_argument("--essai", action="store_true", help="affiche les affaires sans rien envoyer")
    parser.add_argument("--test-telegram", action="store_true", help="envoie un message de test")
    args = parser.parse_args()

    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    charger_env(DOSSIER / ".env")
    config = charger_config(Path(args.config))

    telegram = None
    if not args.essai:
        if not (config.telegram_token and config.telegram_chat_id):
            raise SystemExit("Il manque TELEGRAM_BOT_TOKEN ou TELEGRAM_CHAT_ID dans le fichier .env.")
        telegram = Telegram(config.telegram_token, config.telegram_chat_id)

    if args.test_telegram:
        telegram.envoyer_texte("✅ Le bot Vinted est bien connecté à ton Telegram.")
        print("Message de test envoyé.")
        return

    memoire = Memoire(str(DOSSIER / config.base_de_donnees))
    client = ClientVinted()

    while True:
        n = un_tour(config, client, memoire, telegram, args.essai)
        log.info("Tour terminé : %d bonne(s) affaire(s).", n)
        if args.une_fois or args.essai:
            break
        fin = time.time() + config.intervalle_secondes + random.uniform(0, 60)
        while time.time() < fin:
            traiter_clics(telegram, memoire)
            time.sleep(10)


if __name__ == "__main__":
    main()
