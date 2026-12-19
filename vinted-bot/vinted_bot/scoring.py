"""Décide si une annonce est une bonne affaire."""

from __future__ import annotations

import re
from dataclasses import dataclass

from .config import Config, Recherche
from .vinted import Annonce

# Frais Vinted payés par l'acheteur : environ 5 % + 0,70 € (grille de 2025).
FRAIS_POURCENT = 0.05
FRAIS_FIXES = 0.70


@dataclass
class Affaire:
    annonce: Annonce
    recherche: Recherche
    cout_total: float
    marge: float


def cout_achat(annonce: Annonce, frais_port: float) -> float:
    """Ce que tu paies vraiment : prix + frais Vinted + port."""
    if annonce.prix_total is not None and annonce.prix_total >= annonce.prix:
        base = annonce.prix_total
    else:
        base = annonce.prix * (1 + FRAIS_POURCENT) + FRAIS_FIXES
    return round(base + frais_port, 2)


def raison_de_rejet(annonce: Annonce, recherche: Recherche, config: Config) -> str | None:
    """Renvoie pourquoi l'annonce est rejetée, ou None si elle est retenue."""
    if config.ignorer_vendeurs_pro and annonce.vendeur_pro:
        return "vendeur professionnel"
    if recherche.marque.lower() not in annonce.marque.lower():
        return f"marque différente ({annonce.marque or 'aucune'})"
    etats = recherche.etats or config.etats_acceptes
    if etats and annonce.etat not in etats:
        return f"état « {annonce.etat} » non accepté"
    titre = annonce.titre.lower()
    for mot in config.mots_interdits:
        # Mot entier seulement : « trou » ne doit pas rejeter « trousse ».
        if re.search(rf"(?<!\w){re.escape(mot)}(?!\w)", titre):
            return f"mot interdit « {mot} »"
    if annonce.prix > recherche.prix_max:
        return "trop cher"
    if annonce.prix < recherche.prix_suspect_sous:
        return "prix trop bas, risque de contrefaçon"
    marge = recherche.revente_estimee - cout_achat(annonce, config.frais_port_estimes)
    if marge < recherche.marge_min:
        return f"marge trop faible ({marge:.2f} €)"
    return None


def evaluer(annonce: Annonce, recherche: Recherche, config: Config) -> Affaire | None:
    if raison_de_rejet(annonce, recherche, config):
        return None
    cout = cout_achat(annonce, config.frais_port_estimes)
    return Affaire(annonce, recherche, cout, round(recherche.revente_estimee - cout, 2))
