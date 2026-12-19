import random

import pygame

from Deplacement import DeplacementRebond
from Ennemis import Ennemi
from Minuteur import Minuteur
from Missile import Missile
from MotifTir import (MotifCercle, MotifEventail, MotifRafale, MotifTir, MotifTriple)
from Ressources import ChargeurImages


class PhaseBoss:
    """État : une phase = un seuil de vie, une cadence et des motifs disponibles."""

    def __init__(self, seuil: float, intervalle_ms: int, motifs: list[MotifTir]) -> None:
        self.seuil = seuil
        self.intervalle_ms = intervalle_ms
        self.motifs = motifs


class Boss(Ennemi):
    IMAGE = "image/boss.png"
    TAILLE = (220, 130)

    def __init__(self, x: int, y: int, vies: int = 30) -> None:
        super().__init__(x - self.TAILLE[0] // 2, y, DeplacementRebond(3),
                         Minuteur(1_400, 1_500), vies)
        triple, eventail = MotifTriple(), MotifEventail()
        rafale, cercle = MotifRafale(), MotifCercle()
        self._phases = [
            PhaseBoss(0.66, 1_400, [triple, eventail]),
            PhaseBoss(0.33, 1_100, [triple, eventail, rafale]),
            PhaseBoss(0.0, 800, [triple, eventail, rafale, cercle]),
        ]
        self._motif_actif: MotifTir | None = None

    def _creer_image(self) -> pygame.Surface:
        image = ChargeurImages.charger(self.IMAGE, self.TAILLE, obligatoire=False)
        if image is not None:
            return image
        image = pygame.Surface(self.TAILLE, pygame.SRCALPHA)
        pygame.draw.rect(image, (150, 40, 200), image.get_rect(), border_radius=20)
        pygame.draw.circle(image, (255, 230, 90), (self.TAILLE[0] // 2, 60), 25)
        return image

    def phase_actuelle(self) -> PhaseBoss:
        ratio = self.sante.ratio()
        for phase in self._phases:
            if ratio > phase.seuil:
                return phase
        return self._phases[-1]

    def tirer(self, maintenant: int, cible: pygame.Rect) -> list[Missile]:
        if self._motif_actif is not None and self._motif_actif.en_cours():
            return self._motif_actif.generer(self.rect, cible, maintenant)
        phase = self.phase_actuelle()
        self.minuteur.intervalle_ms = phase.intervalle_ms
        if not self.minuteur.consommer(maintenant):
            return []
        self._motif_actif = random.choice(phase.motifs)
        return self._motif_actif.generer(self.rect, cible, maintenant)

    def dessiner(self, ecran: pygame.Surface) -> None:
        super().dessiner(ecran)
        largeur = 300
        x = (ecran.get_width() - largeur) // 2
        pygame.draw.rect(ecran, (70, 70, 90), (x, 8, largeur, 14))
        pygame.draw.rect(ecran, (235, 50, 70), (x, 8, int(largeur * self.sante.ratio()), 14))