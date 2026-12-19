from abc import ABC, abstractmethod
import pygame


class Entite(pygame.sprite.Sprite, ABC):
    """Base commune : une image, un rectangle, une mise à jour et un dessin."""

    def __init__(self, image: pygame.Surface, **position) -> None:
        super().__init__()
        self.image: pygame.Surface = image
        self.rect: pygame.Rect = image.get_rect(**position)

    @abstractmethod
    def mettre_a_jour(self, ecran_rect: pygame.Rect) -> None:
        ...

    def dessiner(self, ecran: pygame.Surface) -> None:
        ecran.blit(self.image, self.rect)