import pygame

from Evenements import Evenements
from Sante import Sante


class Score:
    def __init__(self, evenements: Evenements, x: int = 10, y: int = 10) -> None:
        self.valeur: int = 0
        self._evenements = evenements
        self._police = pygame.font.SysFont("consolas", 24)
        self._position = (x, y)

    def ajouter(self, points: int) -> None:
        self.valeur += points
        self._evenements.publier("score_modifie", valeur=self.valeur)

    def sur_ennemi_tue(self, ennemi) -> None:
        self.ajouter(ennemi.POINTS)

    def dessiner(self, ecran: pygame.Surface) -> None:
        texte = self._police.render(f"Score : {self.valeur}", True, (255, 255, 255))
        ecran.blit(texte, self._position)


class BarreVie:
    def __init__(self, x: int = 10, y: int = 40, taille: int = 28, espace: int = 6) -> None:
        self.x, self.y, self.taille, self.espace = x, y, taille, espace

    def _dessiner_coeur(self, ecran: pygame.Surface, x: int, y: int, plein: bool) -> None:
        r = self.taille // 4
        couleur = (235, 50, 70) if plein else (70, 70, 90)
        pygame.draw.circle(ecran, couleur, (x + r, y + r), r)
        pygame.draw.circle(ecran, couleur, (x + 3 * r, y + r), r)
        pygame.draw.polygon(ecran, couleur, [(x, y + r + r // 3),
                                             (x + 4 * r, y + r + r // 3),
                                             (x + 2 * r, y + 4 * r)])

    def dessiner(self, ecran: pygame.Surface, sante: Sante) -> None:
        for i in range(sante.maximum):
            x = self.x + i * (self.taille + self.espace)
            self._dessiner_coeur(ecran, x, self.y, plein=i < sante.actuelle)