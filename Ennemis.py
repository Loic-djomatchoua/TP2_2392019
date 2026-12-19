import math
from abc import ABC

import pygame

from Configuration import Configuration
from Deplacement import Deplacement, DeplacementRebond, DeplacementStatique
from Entite import Entite
from Minuteur import Minuteur
from Missile import FabriqueMissiles, Missile
from Ressources import ChargeurImages
from Sante import Sante


class Ennemi(Entite, ABC):
    IMAGE: str = ""
    TAILLE: tuple[int, int] = (60, 45)
    POINTS: int = Configuration.POINTS_PAR_ENNEMI

    def __init__(self, x: int, y: int, deplacement: Deplacement,
                 minuteur: Minuteur, points_de_vie: int = 1) -> None:
        super().__init__(self._creer_image(), topleft=(x, y))
        self.deplacement = deplacement
        self.minuteur = minuteur
        self.sante = Sante(points_de_vie)

    def _creer_image(self) -> pygame.Surface:
        return ChargeurImages.charger(self.IMAGE, self.TAILLE)

    def mettre_a_jour(self, ecran_rect: pygame.Rect) -> None:
        self.deplacement.deplacer(self, ecran_rect)

    def _cible_visible(self, cible: pygame.Rect) -> bool:
        return True  # point d'extension

    def peut_tirer(self, maintenant: int, cible: pygame.Rect) -> bool:
        return self._cible_visible(cible) and self.minuteur.consommer(maintenant)

    def tirer(self, maintenant: int, cible: pygame.Rect) -> list[Missile]:
        """Méthode patron : la condition varie, la création du missile est commune."""
        if self.peut_tirer(maintenant, cible):
            return [FabriqueMissiles.missile_ennemi(self.rect.centerx, self.rect.bottom)]
        return []

    def subir_degat(self, degats: int = 1) -> None:
        self.sante.subir_degat(degats)

    def est_mort(self) -> bool:
        return self.sante.est_morte()


class Alien(Ennemi):
    IMAGE = "image/alien1.png"
    TAILLE = (60, 45)

    def __init__(self, x: int, y: int, numero: int = 0, intervalle_ms: int = 80_000) -> None:
        super().__init__(x, y, DeplacementStatique(),
                         Minuteur(intervalle_ms, numero * Configuration.DELAI_TIR_MS))


class Sentinelle(Ennemi):
    IMAGE = "image/alien2.png"
    TAILLE = (60, 45)

    def __init__(self, x: int, y: int, numero: int = 0,
                 intervalle_ms: int = 5_000, vision: int = 250) -> None:
        super().__init__(x, y, DeplacementRebond(3),
                         Minuteur(intervalle_ms, numero * Configuration.DELAI_TIR_MS))
        self.vision: int = vision

    def voit(self, cible: pygame.Rect) -> bool:
        dx = cible.centerx - self.rect.centerx
        dy = cible.centery - self.rect.centery
        return math.hypot(dx, dy) <= self.vision

    def _cible_visible(self, cible: pygame.Rect) -> bool:
        return self.voit(cible)