from Evenements import Evenements


def test_abonne_recoit_les_donnees():
    evenements = Evenements()
    recus = []
    evenements.abonner("score", lambda valeur: recus.append(valeur))
    evenements.publier("score", valeur=12)
    assert recus == [12]


def test_plusieurs_abonnes():
    evenements = Evenements()
    appels = []
    evenements.abonner("x", lambda: appels.append("a"))
    evenements.abonner("x", lambda: appels.append("b"))
    evenements.publier("x")
    assert appels == ["a", "b"]


def test_publier_sans_abonne_ne_plante_pas():
    Evenements().publier("inconnu", valeur=1)