import pygame


class BarreVie:
    def __init__(self, x: int = 10, y: int = 40, taille: int = 28, espace: int = 6) -> None:
        self.x = x
        self.y = y
        self.taille = taille
        self.espace = espace

    def _dessiner_coeur(self, ecran: pygame.Surface, x: int, y: int, plein: bool) -> None:
        r = self.taille // 4
        couleur = (235, 50, 70) if plein else (70, 70, 90)
        pygame.draw.circle(ecran, couleur, (x + r, y + r), r)
        pygame.draw.circle(ecran, couleur, (x + 3 * r, y + r), r)
        pygame.draw.polygon(ecran, couleur, [
            (x, y + r + r // 3),
            (x + 4 * r, y + r + r // 3),
            (x + 2 * r, y + 4 * r),
        ])

    def dessiner(self, ecran: pygame.Surface, vies: int, vies_max: int) -> None:
        for i in range(vies_max):
            x = self.x + i * (self.taille + self.espace)
            self._dessiner_coeur(ecran, x, self.y, plein=i < vies)