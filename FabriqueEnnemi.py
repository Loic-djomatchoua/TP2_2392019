import pygame

from Boss import Boss
from Configuration import Configuration
from Ennemis import Alien, Sentinelle


class FabriqueEnnemis:
    PARAMETRES_SENTINELLES = [(120, 200), (160, 300), (100, 400)]  # (écart, vision)

    @staticmethod
    def creer_flotte(ecran_rect: pygame.Rect) -> pygame.sprite.Group:
        flotte = pygame.sprite.Group()
        largeur, hauteur = Alien.TAILLE
        ecart_x, ecart_y = Configuration.ECART_X, Configuration.ECART_Y
        zone_hauteur = ecran_rect.height // 2

        pas_x, pas_y = largeur + ecart_x, hauteur + ecart_y
        colonnes = (ecran_rect.width + ecart_x) // pas_x
        lignes = (zone_hauteur + ecart_y) // pas_y
        marge_x = (ecran_rect.width - (colonnes * largeur + (colonnes - 1) * ecart_x)) // 2
        marge_y = (zone_hauteur - (lignes * hauteur + (lignes - 1) * ecart_y)) // 2

        for ligne in range(lignes):
            for colonne in range(colonnes):
                numero = (ligne * colonnes + colonne) % 8
                flotte.add(Alien(marge_x + colonne * pas_x, marge_y + ligne * pas_y, numero))
        return flotte

    @staticmethod
    def creer_sentinelles(x_depart: int = 100, y: int = 320) -> pygame.sprite.Group:
        groupe = pygame.sprite.Group()
        x = x_depart
        for i, (ecart, vision) in enumerate(FabriqueEnnemis.PARAMETRES_SENTINELLES):
            groupe.add(Sentinelle(x, y, numero=i, vision=vision))
            x += ecart
        return groupe

    @staticmethod
    def creer_boss(ecran_rect: pygame.Rect) -> Boss:
        return Boss(ecran_rect.centerx, 40)