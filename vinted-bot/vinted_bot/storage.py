"""Mémoire du bot : annonces déjà vues et décisions prises."""

from __future__ import annotations

import sqlite3
from datetime import datetime, timezone


class Memoire:
    def __init__(self, chemin: str) -> None:
        self.db = sqlite3.connect(chemin)
        self.db.executescript(
            """
            CREATE TABLE IF NOT EXISTS vues (
                id INTEGER PRIMARY KEY,
                vue_le TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS decisions (
                id INTEGER PRIMARY KEY,
                titre TEXT,
                prix REAL,
                marge REAL,
                url TEXT,
                decision TEXT,
                le TEXT
            );
            CREATE TABLE IF NOT EXISTS etat (
                cle TEXT PRIMARY KEY,
                valeur TEXT
            );
            """
        )
        self.db.commit()

    @staticmethod
    def _maintenant() -> str:
        return datetime.now(timezone.utc).isoformat(timespec="seconds")

    def deja_vue(self, annonce_id: int) -> bool:
        return self.db.execute("SELECT 1 FROM vues WHERE id = ?", (annonce_id,)).fetchone() is not None

    def marquer_vue(self, annonce_id: int) -> None:
        self.db.execute("INSERT OR IGNORE INTO vues (id, vue_le) VALUES (?, ?)", (annonce_id, self._maintenant()))
        self.db.commit()

    def enregistrer_affaire(self, annonce_id: int, titre: str, prix: float, marge: float, url: str) -> None:
        self.db.execute(
            "INSERT OR IGNORE INTO decisions (id, titre, prix, marge, url, decision, le) VALUES (?, ?, ?, ?, ?, 'en attente', ?)",
            (annonce_id, titre, prix, marge, url, self._maintenant()),
        )
        self.db.commit()

    def decider(self, annonce_id: int, decision: str) -> None:
        self.db.execute(
            "UPDATE decisions SET decision = ?, le = ? WHERE id = ?",
            (decision, self._maintenant(), annonce_id),
        )
        self.db.commit()

    def lire(self, cle: str, defaut: str = "") -> str:
        ligne = self.db.execute("SELECT valeur FROM etat WHERE cle = ?", (cle,)).fetchone()
        return ligne[0] if ligne else defaut

    def ecrire(self, cle: str, valeur: str) -> None:
        self.db.execute("INSERT OR REPLACE INTO etat (cle, valeur) VALUES (?, ?)", (cle, valeur))
        self.db.commit()
