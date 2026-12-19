import math
from abc import ABC, abstractmethod

import pygame

from Missile import FabriqueMissiles, Missile


class MotifTir(ABC):
    def en_cours(self) -> bool:
        return False

    @abstractmethod
    def generer(self, boss_rect: pygame.Rect, cible: pygame.Rect, maintenant: int) -> list[Missile]:
        ...


class MotifTriple(MotifTir):
    def generer(self, boss_rect, cible, maintenant):
        return [FabriqueMissiles.missile_angle(boss_rect.centerx + dx, boss_rect.bottom, 90, 6)
                for dx in (-70, 0, 70)]


class MotifEventail(MotifTir):
    def generer(self, boss_rect, cible, maintenant):
        x, y = boss_rect.midbottom
        return [FabriqueMissiles.missile_angle(x, y, angle, 6) for angle in range(50, 131, 20)]


class MotifCercle(MotifTir):
    def generer(self, boss_rect, cible, maintenant):
        x, y = boss_rect.center
        return [FabriqueMissiles.missile_angle(x, y, angle, 5) for angle in range(0, 360, 30)]


class MotifRafale(MotifTir):
    """Série de tirs visés, un toutes les `pause_ms` millisecondes."""

    def __init__(self, nombre: int = 5, pause_ms: int = 120) -> None:
        self.nombre = nombre
        self.pause_ms = pause_ms
        self._restants = 0
        self._prochain = 0

    def en_cours(self) -> bool:
        return self._restants > 0

    def generer(self, boss_rect, cible, maintenant):
        if not self.en_cours():
            self._restants = self.nombre
            self._prochain = maintenant
        if maintenant < self._prochain:
            return []
        self._restants -= 1
        self._prochain = maintenant + self.pause_ms
        x, y = boss_rect.midbottom
        angle = math.degrees(math.atan2(cible.centery - y, cible.centerx - x))
        return [FabriqueMissiles.missile_angle(x, y, angle, 8)]