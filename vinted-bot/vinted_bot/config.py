"""Lecture des réglages (config.yaml) et des secrets (.env)."""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

import yaml


@dataclass
class Recherche:
    nom: str
    mots_cles: str
    marque: str
    prix_max: float
    revente_estimee: float
    marge_min: float
    prix_suspect_sous: float = 0.0
    etats: list[str] | None = None


@dataclass
class Config:
    recherches: list[Recherche]
    intervalle_secondes: int = 300
    pause_entre_recherches: float = 8
    frais_port_estimes: float = 4.0
    etats_acceptes: list[str] = field(default_factory=list)
    mots_interdits: list[str] = field(default_factory=list)
    base_de_donnees: str = "vinted_bot.db"
    ignorer_vendeurs_pro: bool = True
    telegram_token: str = ""
    telegram_chat_id: str = ""
    webhook_url: str = ""


def charger_env(chemin: Path) -> None:
    """Charge un fichier .env simple (CLE=valeur) sans écraser l'environnement."""
    if not chemin.exists():
        return
    for ligne in chemin.read_text(encoding="utf-8").splitlines():
        ligne = ligne.strip()
        if not ligne or ligne.startswith("#") or "=" not in ligne:
            continue
        cle, valeur = ligne.split("=", 1)
        os.environ.setdefault(cle.strip(), valeur.strip())


def charger_config(chemin: Path) -> Config:
    data = yaml.safe_load(chemin.read_text(encoding="utf-8")) or {}
    general = data.get("general", {}) or {}
    recherches = [Recherche(**r) for r in data.get("recherches", []) or []]
    if not recherches:
        raise ValueError("config.yaml ne contient aucune recherche.")
    if int(general.get("intervalle_secondes", 300)) < 180:
        raise ValueError("intervalle_secondes doit être d'au moins 180 secondes.")
    return Config(
        recherches=recherches,
        intervalle_secondes=int(general.get("intervalle_secondes", 300)),
        pause_entre_recherches=float(general.get("pause_entre_recherches", 8)),
        frais_port_estimes=float(general.get("frais_port_estimes", 4.0)),
        etats_acceptes=list(general.get("etats_acceptes", [])),
        mots_interdits=[m.lower() for m in general.get("mots_interdits", [])],
        base_de_donnees=str(general.get("base_de_donnees", "vinted_bot.db")),
        ignorer_vendeurs_pro=bool(general.get("ignorer_vendeurs_pro", True)),
        telegram_token=os.environ.get("TELEGRAM_BOT_TOKEN", ""),
        telegram_chat_id=os.environ.get("TELEGRAM_CHAT_ID", ""),
        webhook_url=os.environ.get("WEBHOOK_URL", ""),
    )
