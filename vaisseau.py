import pygame

from Entite import Entite
from Missile import FabriqueMissiles, Missile
from Sante import Sante


class Vaisseau(Entite):
    VITESSE = 5
    VIES = 4

    def __init__(self, x: int, y: int) -> None:
        super().__init__(self._creer_image(), center=(x, y))
        self.sante = Sante(self.VIES)

    @staticmethod
    def _creer_image() -> pygame.Surface:
        image = pygame.Surface((44, 48), pygame.SRCALPHA)
        pygame.draw.polygon(image, (70, 150, 255),
                            [(22, 0), (44, 41), (29, 35), (22, 48), (15, 35), (0, 41)])
        pygame.draw.circle(image, (200, 255, 255), (22, 20), 5)
        pygame.draw.rect(image, (235, 70, 70), (4, 29, 4, 10))
        pygame.draw.rect(image, (235, 70, 70), (36, 29, 4, 10))
        return image

    def deplacer(self, touches, ecran_rect: pygame.Rect) -> None:
        if touches[pygame.K_LEFT]:
            self.rect.x -= self.VITESSE
        if touches[pygame.K_RIGHT]:
            self.rect.x += self.VITESSE
        if touches[pygame.K_UP]:
            self.rect.y -= self.VITESSE
        if touches[pygame.K_DOWN]:
            self.rect.y += self.VITESSE
        self.rect.clamp_ip(ecran_rect)

    def mettre_a_jour(self, ecran_rect: pygame.Rect) -> None:
        self.deplacer(pygame.key.get_pressed(), ecran_rect)

    def tirer(self) -> Missile:
        return FabriqueMissiles.missile_joueur(self.rect.centerx, self.rect.top)

    def subir_degat(self) -> None:
        self.sante.subir_degat()

    def est_mort(self) -> bool:
        return self.sante.est_morte()