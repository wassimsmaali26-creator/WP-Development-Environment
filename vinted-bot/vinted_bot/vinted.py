"""Lecture des annonces Vinted.

Vinted n'a pas d'API publique officielle. Depuis fin 2026, les annonces d'une
recherche sont intégrées dans la page du catalogue elle-même (données Next.js).
Ce module lit cette page, lentement et sans jamais rien acheter. Vinted peut
changer son site à tout moment : si les annonces n'arrivent plus, c'est ici
qu'il faudra adapter le code (voir `extraire_items`).
"""

from __future__ import annotations

import json
import logging
import re
from dataclasses import dataclass

import requests

log = logging.getLogger(__name__)

BASE_URL = "https://www.vinted.fr"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; vinted-bot-perso/1.0)",
    "Accept": "text/html,application/xhtml+xml,application/json;q=0.9,*/*;q=0.8",
    "Accept-Language": "fr-FR,fr;q=0.9",
}

_MORCEAUX = re.compile(r'self\.__next_f\.push\(\[1,("(?:[^"\\]|\\.)*")\]\)')
_CLE_ITEMS = '"items":{"items":['
_LABEL = re.compile(r"marque: (?P<marque>[^,]*), état: (?P<etat>[^,]*)(?:, taille: (?P<taille>[^,]*))?")


class SiteChange(RuntimeError):
    """La page Vinted ne contient plus les annonces là où le bot les cherche."""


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
    vendeur_pro: bool = False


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


def _url_complete(url: str, annonce_id: int) -> str:
    if not url:
        return f"{BASE_URL}/items/{annonce_id}"
    return url if url.startswith("http") else BASE_URL + url


def lire_annonce(item: dict) -> Annonce | None:
    """Lit une annonce, au format actuel (productItem) ou à l'ancien format de l'API."""
    produit = item.get("productItem", item)
    prix = _montant(produit.get("price"))
    if prix is None or "id" not in produit:
        return None
    annonce_id = int(produit["id"])

    if "itemBox" in produit:  # format actuel de la page catalogue
        boite = produit.get("itemBox") or {}
        marque = str(boite.get("firstLine") or "")
        morceaux = [m.strip() for m in str(boite.get("secondLine") or "").split("·")]
        etat = morceaux[-1] if morceaux else ""
        taille = morceaux[0] if len(morceaux) > 1 else ""
        label = _LABEL.search(str(boite.get("accessibilityLabel") or ""))
        if label:
            marque = label["marque"].strip() or marque
            etat = label["etat"].strip() or etat
            taille = (label["taille"] or taille).strip()
        photos = produit.get("photos") or []
        photo = photos[0].get("url", "") if photos else str(produit.get("thumbnailUrl") or "")
        return Annonce(
            id=annonce_id,
            titre=str(produit.get("title", "")),
            prix=prix,
            prix_total=_montant(produit.get("totalItemPrice")),
            marque=marque,
            taille=taille,
            etat=etat,
            url=_url_complete(str(produit.get("url") or ""), annonce_id),
            photo=photo,
            vendeur_pro=bool((produit.get("user") or {}).get("isBusiness")),
        )

    photo = produit.get("photo")  # ancien format de l'API
    return Annonce(
        id=annonce_id,
        titre=str(produit.get("title", "")),
        prix=prix,
        prix_total=_montant(produit.get("total_item_price")),
        marque=str(produit.get("brand_title", "")),
        taille=str(produit.get("size_title", "")),
        etat=str(produit.get("status", "")),
        url=_url_complete(str(produit.get("url") or ""), annonce_id),
        photo=photo.get("url", "") if isinstance(photo, dict) else "",
    )


def extraire_items(page_html: str) -> list[dict]:
    """Retrouve la liste des annonces dans le HTML de la page catalogue."""
    flux = "".join(json.loads(m) for m in _MORCEAUX.findall(page_html))
    debut = flux.find(_CLE_ITEMS)
    if debut < 0:
        raise SiteChange("Liste d'annonces introuvable dans la page Vinted.")
    items, _ = json.JSONDecoder().raw_decode(flux, debut + len(_CLE_ITEMS) - 1)
    return items


class ClientVinted:
    def __init__(self, timeout: float = 20) -> None:
        self.session = requests.Session()
        self.session.headers.update(HEADERS)
        self.timeout = timeout

    def chercher(self, mots_cles: str, prix_max: float) -> list[Annonce]:
        params = {
            "search_text": mots_cles,
            "order": "newest_first",
            "price_to": prix_max,
            "currency": "EUR",
        }
        rep = self.session.get(f"{BASE_URL}/catalog", params=params, timeout=self.timeout)
        rep.raise_for_status()
        annonces = []
        for item in extraire_items(rep.text):
            annonce = lire_annonce(item)
            if annonce:
                annonces.append(annonce)
        return annonces
