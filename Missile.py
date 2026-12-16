import pygame
from vaisseau import Vaisseau


class Missile(Vaisseau):
    def __init__(self, x: int, y: int) -> None:
        super().__init__(x, y)
        self.vitesse: int = 10

        self.image = pygame.Surface((10, 10), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (255, 220, 70), (5, 5), 5)
        self.rect = self.image.get_rect(center=(x, y))


    def update(self) -> None:
      self.rect.y -= self.vitesse  # le missile monte
      if self.rect.bottom < 0:  # sorti de l'écran : on le supprime
        self.kill()

