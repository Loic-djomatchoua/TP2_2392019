from abc import ABC, abstractmethod
import pygame


class Deplacement(ABC):
    @abstractmethod
    def deplacer(self, entite, ecran_rect: pygame.Rect) -> None:
        ...


class DeplacementStatique(Deplacement):
    def deplacer(self, entite, ecran_rect: pygame.Rect) -> None:
        pass


class DeplacementRebond(Deplacement):
    def __init__(self, vitesse: int) -> None:
        self.vitesse: int = vitesse
        self.direction: int = 1  # 1 = vers la droite

    def deplacer(self, entite, ecran_rect: pygame.Rect) -> None:
        entite.rect.x += self.vitesse * self.direction
        if entite.rect.right >= ecran_rect.right:
            entite.rect.right = ecran_rect.right
            self.direction = -1
        elif entite.rect.left <= ecran_rect.left:
            entite.rect.left = ecran_rect.left
            self.direction = 1