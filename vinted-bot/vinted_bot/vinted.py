"""Lecture des annonces Vinted.

Vinted n'a pas d'API publique officielle : ce module lit la même liste
d'annonces que le site, lentement et sans jamais rien acheter. Vinted peut
changer son site à tout moment ; si les annonces n'arrivent plus, c'est ici
qu'il faudra adapter le code.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass

import requests

log = logging.getLogger(__name__)

BASE_URL = "https://www.vinted.fr"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; vinted-bot-perso/1.0)",
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "fr-FR,fr;q=0.9",
}


@dataclass
class Annonce:
    id: int
    titre: str
    prix: float
    prix_total: float | None
    marque: str
    taille: str
    etat: str
    url: str
    photo: str


def _montant(valeur) -> float | None:
    """Les prix arrivent soit en nombre/texte, soit en {"amount": "12.0"}."""
    if valeur is None:
        return None
    if isinstance(valeur, dict):
        valeur = valeur.get("amount")
    try:
        return float(str(valeur).replace(",", "."))
    except (TypeError, ValueError):
        return None


def lire_annonce(item: dict) -> Annonce | None:
    prix = _montant(item.get("price"))
    if prix is None or "id" not in item:
        return None
    photo = (item.get("photo") or {}).get("url", "") if isinstance(item.get("photo"), dict) else ""
    url = item.get("url") or f"{BASE_URL}/items/{item['id']}"
    return Annonce(
        id=int(item["id"]),
        titre=str(item.get("title", "")),
        prix=prix,
        prix_total=_montant(item.get("total_item_price")),
        marque=str(item.get("brand_title", "")),
        taille=str(item.get("size_title", "")),
        etat=str(item.get("status", "")),
        url=url,
        photo=photo,
    )


class ClientVinted:
    def __init__(self, timeout: float = 20) -> None:
        self.session = requests.Session()
        self.session.headers.update(HEADERS)
        self.timeout = timeout
        self._pret = False

    def _ouvrir_session(self) -> None:
        # La page d'accueil donne les cookies dont la liste d'annonces a besoin.
        self.session.cookies.clear()
        self.session.get(BASE_URL, timeout=self.timeout)
        self._pret = True

    def chercher(self, mots_cles: str, prix_max: float, par_page: int = 48) -> list[Annonce]:
        if not self._pret:
            self._ouvrir_session()
        params = {
            "search_text": mots_cles,
            "order": "newest_first",
            "price_to": prix_max,
            "currency": "EUR",
            "per_page": par_page,
            "page": 1,
        }
        url = f"{BASE_URL}/api/v2/catalog/items"
        rep = self.session.get(url, params=params, timeout=self.timeout)
        if rep.status_code in (401, 403):
            log.info("Session expirée, je la renouvelle.")
            self._ouvrir_session()
            rep = self.session.get(url, params=params, timeout=self.timeout)
        rep.raise_for_status()
        annonces = []
        for item in rep.json().get("items", []):
            annonce = lire_annonce(item)
            if annonce:
                annonces.append(annonce)
        return annonces
