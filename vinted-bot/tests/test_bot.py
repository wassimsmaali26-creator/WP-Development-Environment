from pathlib import Path

from vinted_bot.config import Config, Recherche, charger_config
from vinted_bot.notify import Telegram, donnees_alerte, texte_alerte
from vinted_bot.scoring import cout_achat, evaluer, raison_de_rejet
from vinted_bot.storage import Memoire
from vinted_bot.vinted import lire_annonce

RACINE = Path(__file__).resolve().parent.parent


def config_test() -> Config:
    return Config(
        recherches=[],
        frais_port_estimes=4.0,
        etats_acceptes=["Neuf avec étiquette", "Très bon état"],
        mots_interdits=["replica", "taché"],
    )


CARHARTT = Recherche(
    nom="Carhartt", mots_cles="carhartt", marque="Carhartt",
    prix_max=20, revente_estimee=40, marge_min=12, prix_suspect_sous=5,
)


def item(**autres):
    base = {
        "id": 123,
        "title": "Veste Carhartt Detroit",
        "price": {"amount": "15.0", "currency_code": "EUR"},
        "total_item_price": {"amount": "16.45", "currency_code": "EUR"},
        "brand_title": "Carhartt",
        "size_title": "M",
        "status": "Très bon état",
        "url": "https://www.vinted.fr/items/123",
        "photo": {"url": "https://exemple/photo.jpg"},
    }
    base.update(autres)
    return lire_annonce(base)


def test_lecture_prix_formats():
    assert item().prix == 15.0
    assert item(price="12,5").prix == 12.5
    assert lire_annonce({"title": "sans id", "price": "3"}) is None


def test_cout_utilise_prix_total_vinted():
    assert cout_achat(item(), 4.0) == 20.45
    sans_total = item(total_item_price=None)
    assert cout_achat(sans_total, 4.0) == round(15 * 1.05 + 0.70 + 4.0, 2)


def test_bonne_affaire_retenue():
    affaire = evaluer(item(), CARHARTT, config_test())
    assert affaire is not None
    assert affaire.marge == round(40 - 20.45, 2)


def test_rejets():
    cfg = config_test()
    assert "marque" in raison_de_rejet(item(brand_title="Zara"), CARHARTT, cfg)
    assert "état" in raison_de_rejet(item(status="Satisfaisant"), CARHARTT, cfg)
    assert "interdit" in raison_de_rejet(item(title="Carhartt replica"), CARHARTT, cfg)
    assert "taché" in raison_de_rejet(item(title="Veste Carhartt TACHÉ"), CARHARTT, cfg)
    assert raison_de_rejet(item(price="25", total_item_price=None), CARHARTT, cfg) == "trop cher"
    assert "contrefaçon" in raison_de_rejet(item(price="3", total_item_price=None), CARHARTT, cfg)
    exigeant = Recherche(**{**CARHARTT.__dict__, "marge_min": 20})
    # 19 € + frais + port ≈ 24,65 € → marge ≈ 15,35 €, sous les 20 € demandés.
    assert "marge" in raison_de_rejet(item(price="19", total_item_price=None), exigeant, cfg)


def test_alerte_et_boutons():
    affaire = evaluer(item(title="Veste <Carhartt>"), CARHARTT, config_test())
    assert "&lt;Carhartt&gt;" in texte_alerte(affaire)
    clavier = Telegram.boutons(affaire)["inline_keyboard"]
    assert clavier[0][0]["url"] == "https://www.vinted.fr/items/123"
    assert clavier[1][0]["callback_data"] == "garde:123"
    assert donnees_alerte(affaire)["marge"] == affaire.marge


def test_memoire(tmp_path):
    m = Memoire(str(tmp_path / "t.db"))
    assert not m.deja_vue(1)
    m.marquer_vue(1)
    assert m.deja_vue(1)
    m.enregistrer_affaire(1, "Veste", 15, 19.5, "u")
    m.decider(1, "garde")
    assert m.db.execute("SELECT decision FROM decisions WHERE id=1").fetchone()[0] == "garde"
    m.ecrire("telegram_offset", "42")
    assert m.lire("telegram_offset") == "42"


def test_config_exemple_valide():
    cfg = charger_config(RACINE / "config.example.yaml")
    assert len(cfg.recherches) >= 9
    for r in cfg.recherches:
        assert r.revente_estimee > r.prix_max


def test_mot_entier_seulement():
    cfg = Config(recherches=[], etats_acceptes=[], mots_interdits=["trou", "tache"])
    assert raison_de_rejet(item(title="Veste Carhartt capuche détachable"), CARHARTT, cfg) is None
    assert raison_de_rejet(item(title="Carhartt + trousse offerte"), CARHARTT, cfg) is None
    assert "trou" in raison_de_rejet(item(title="Carhartt petit trou manche"), CARHARTT, cfg)


PAGE = (
    "<html><script>self.__next_f.push([1,"
    + __import__("json").dumps(
        'xx"items":{"items":[{"id":42,"productItem":{"id":42,"title":"Veste Carhartt Detroit",'
        '"url":"/items/42-veste","price":{"amount":"15.00","currencyCode":"EUR"},'
        '"totalItemPrice":{"amount":"16.45","currencyCode":"EUR"},'
        '"user":{"isBusiness":false},"photos":[{"url":"https://img/42.webp"}],'
        '"itemBox":{"firstLine":"Carhartt","secondLine":"L · Très bon état",'
        '"accessibilityLabel":"Veste Carhartt Detroit, marque: Carhartt, état: Très bon état, taille: L, 15.00 €"}}}]},"suite":1'
    )
    + "])</script></html>"
)


def test_lecture_page_catalogue_actuelle():
    from vinted_bot.vinted import extraire_items

    items = extraire_items(PAGE)
    a = lire_annonce(items[0])
    assert (a.id, a.prix, a.prix_total) == (42, 15.0, 16.45)
    assert (a.marque, a.taille, a.etat) == ("Carhartt", "L", "Très bon état")
    assert a.url == "https://www.vinted.fr/items/42-veste"
    assert a.photo == "https://img/42.webp" and a.vendeur_pro is False
    assert evaluer(a, CARHARTT, config_test()) is not None


def test_page_sans_annonces():
    import pytest
    from vinted_bot.vinted import SiteChange, extraire_items

    with pytest.raises(SiteChange):
        extraire_items("<html>rien</html>")


def test_vendeur_pro_ignore():
    cfg = config_test()
    pro = item()
    pro.vendeur_pro = True
    assert raison_de_rejet(pro, CARHARTT, cfg) == "vendeur professionnel"


def test_premier_tour_n_envoie_rien_puis_seulement_les_nouvelles(tmp_path):
    from vinted_bot.main import un_tour

    class FauxClient:
        def __init__(self):
            self.lots = [[item(id=1)], [item(id=1), item(id=2)]]

        def chercher(self, mots_cles, prix_max):
            return self.lots.pop(0)

    class FauxTelegram:
        def __init__(self):
            self.envoyees = []

        def envoyer_affaire(self, affaire):
            self.envoyees.append(affaire.annonce.id)

        def lire_clics(self, decalage):
            return [], decalage

    cfg = config_test()
    cfg.recherches = [CARHARTT]
    memoire = Memoire(str(tmp_path / "t.db"))
    client, tg = FauxClient(), FauxTelegram()
    assert un_tour(cfg, client, memoire, tg, essai=False) == 0
    assert un_tour(cfg, client, memoire, tg, essai=False) == 1
    assert tg.envoyees == [2]
