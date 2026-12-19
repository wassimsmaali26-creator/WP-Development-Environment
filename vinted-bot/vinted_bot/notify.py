"""Envoi des alertes : Telegram (avec boutons) et, en option, ton application."""

from __future__ import annotations

import html
import logging

import requests

from .scoring import Affaire

log = logging.getLogger(__name__)

DECISIONS = {"garde": "✅ Gardée", "passe": "❌ Passée"}


def texte_alerte(affaire: Affaire) -> str:
    a = affaire.annonce
    e = html.escape
    return (
        f"<b>{e(affaire.recherche.nom)}</b> · bonne affaire\n"
        f"{e(a.titre)}\n"
        f"Taille : {e(a.taille or '?')} · État : {e(a.etat or '?')}\n\n"
        f"Prix : <b>{a.prix:.2f} €</b> (≈ {affaire.cout_total:.2f} € avec frais et port)\n"
        f"Revente estimée : {affaire.recherche.revente_estimee:.0f} €\n"
        f"Marge estimée : <b>{affaire.marge:.2f} €</b>\n\n"
        "Vérifie l'étiquette et les photos avant d'acheter."
    )


def donnees_alerte(affaire: Affaire) -> dict:
    """Format JSON envoyé à ton application (webhook)."""
    a = affaire.annonce
    return {
        "id": a.id,
        "recherche": affaire.recherche.nom,
        "titre": a.titre,
        "marque": a.marque,
        "taille": a.taille,
        "etat": a.etat,
        "prix": a.prix,
        "cout_total": affaire.cout_total,
        "revente_estimee": affaire.recherche.revente_estimee,
        "marge": affaire.marge,
        "url": a.url,
        "photo": a.photo,
    }


class Telegram:
    def __init__(self, token: str, chat_id: str, timeout: float = 20) -> None:
        self.base = f"https://api.telegram.org/bot{token}"
        self.chat_id = str(chat_id)
        self.timeout = timeout

    def _appel(self, methode: str, **donnees) -> dict:
        rep = requests.post(f"{self.base}/{methode}", json=donnees, timeout=self.timeout)
        rep.raise_for_status()
        return rep.json()

    @staticmethod
    def boutons(affaire: Affaire) -> dict:
        a = affaire.annonce
        return {
            "inline_keyboard": [
                [{"text": "🛒 Ouvrir et acheter sur Vinted", "url": a.url}],
                [
                    {"text": "✅ Je garde", "callback_data": f"garde:{a.id}"},
                    {"text": "❌ Je passe", "callback_data": f"passe:{a.id}"},
                ],
            ]
        }

    def envoyer_affaire(self, affaire: Affaire) -> None:
        texte = texte_alerte(affaire)
        clavier = self.boutons(affaire)
        if affaire.annonce.photo:
            try:
                self._appel(
                    "sendPhoto",
                    chat_id=self.chat_id,
                    photo=affaire.annonce.photo,
                    caption=texte,
                    parse_mode="HTML",
                    reply_markup=clavier,
                )
                return
            except requests.RequestException:
                log.warning("Photo refusée par Telegram, j'envoie le texte seul.")
        self._appel("sendMessage", chat_id=self.chat_id, text=texte, parse_mode="HTML", reply_markup=clavier)

    def envoyer_texte(self, texte: str) -> None:
        self._appel("sendMessage", chat_id=self.chat_id, text=texte)

    def lire_clics(self, decalage: int) -> tuple[list[tuple[int, str]], int]:
        """Récupère les clics sur « Je garde » / « Je passe »."""
        rep = self._appel("getUpdates", offset=decalage, timeout=0, allowed_updates=["callback_query"])
        clics = []
        for maj in rep.get("result", []):
            decalage = max(decalage, maj["update_id"] + 1)
            requete = maj.get("callback_query")
            if not requete:
                continue
            message = requete.get("message") or {}
            # On n'accepte que les clics venant de TON chat.
            if str((message.get("chat") or {}).get("id")) != self.chat_id:
                continue
            choix, _, annonce_id = str(requete.get("data", "")).partition(":")
            if choix in DECISIONS and annonce_id.isdigit():
                clics.append((int(annonce_id), choix))
                self._appel("answerCallbackQuery", callback_query_id=requete["id"], text=DECISIONS[choix])
                # Remplace les deux boutons de décision par le choix fait.
                clavier = message.get("reply_markup", {}).get("inline_keyboard", [])[:1]
                clavier.append([{"text": DECISIONS[choix], "callback_data": "fait:0"}])
                self._appel(
                    "editMessageReplyMarkup",
                    chat_id=self.chat_id,
                    message_id=message.get("message_id"),
                    reply_markup={"inline_keyboard": clavier},
                )
        return clics, decalage


def envoyer_webhook(url: str, affaire: Affaire, timeout: float = 15) -> None:
    requests.post(url, json=donnees_alerte(affaire), timeout=timeout).raise_for_status()
