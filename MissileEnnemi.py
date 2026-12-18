import pygame

from Missile import Missile


class MissileEnnemi(Missile):
    def __init__(self, x: int, y: int) -> None:
        super().__init__(x, y)
        self.vitesse = 6
        self.image = pygame.Surface((10, 10), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (235, 70, 70), (5, 5), 5)
        self.rect = self.image.get_rect(center=(x, y))

    def update(self, ecran_rect: pygame.Rect) -> None:
        self.rect.y += self.vitesse
        if self.rect.top > ecran_rect.bottom:
            self.kill()