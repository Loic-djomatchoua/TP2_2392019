



import math
import pygame

from alien import Alien

class Sentinelle(Alien):
    IMAGE = "alien2.png"

    def __init__(self, x: int, y: int, numero = 0, intervalle_ms:int = 5_000, vision: int = 250 ) -> None:
        super().__init__(x, y , numero, intervalle_ms)
        self.vitesse = 3
        self.vision = vision

    def voit (self, cible: pygame.Rect) -> None:
        dx = cible.centerx - self.rect.centerx
        dy = cible.centery -self.rect.centery
        return math.hypot(dx, dy) <= self.vision

    def peut_tirer (self, maintenant : int , cible: pygame.Rect | None = None) -> bool:
        if cible is not None and not self.voit(cible):
            return False
        return super().peut_tirer(maintenant)