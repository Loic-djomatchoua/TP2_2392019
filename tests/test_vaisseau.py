from collections import defaultdict
from vaisseau import Vaisseau
import pygame

ECRAN = pygame.Rect(0, 0, 800, 600)


def touches(*actives: int) -> defaultdict:
    etat = defaultdict(bool)
    for touche in actives:
        etat[touche] = True
    return etat

def test_vaisseau_demarre_avec_quatre_vies():
    vaisseau = Vaisseau(400, 520)
    assert vaisseau.sante.actuelle == 4
    assert not vaisseau.est_mort()


def test_vaisseau_meurt_apres_quatre_degats():
    vaisseau = Vaisseau(400, 520)
    for _ in range(3):
        vaisseau.subir_degat()
    assert not vaisseau.est_mort()
    vaisseau.subir_degat()
    assert vaisseau.est_mort()

def test_deplacement_vers_la_gauche():
    vaisseau = Vaisseau(400, 520)
    x = vaisseau.rect.x
    vaisseau.deplacer(touches(pygame.K_LEFT), ECRAN)
    assert vaisseau.rect.x == x - Vaisseau.VITESSE