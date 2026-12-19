import math
import pygame

from Entite import Entite


class Missile(Entite):
    def __init__(self, x: float, y: float, vitesse: pygame.Vector2,
                 couleur: tuple[int, int, int]) -> None:
        image = pygame.Surface((10, 10), pygame.SRCALPHA)
        pygame.draw.circle(image, couleur, (5, 5), 5)
        super().__init__(image, center=(x, y))
        self.position = pygame.Vector2(x, y)
        self.vitesse = pygame.Vector2(vitesse)

    def mettre_a_jour(self, ecran_rect: pygame.Rect) -> None:
        self.position += self.vitesse
        self.rect.center = (round(self.position.x), round(self.position.y))
        if not ecran_rect.inflate(40, 40).colliderect(self.rect):
            self.kill()


class FabriqueMissiles:
    COULEUR_JOUEUR = (255, 220, 70)
    COULEUR_ENNEMI = (235, 50, 70)

    @staticmethod
    def missile_joueur(x: int, y: int) -> Missile:
        return Missile(x, y, pygame.Vector2(0, -10), FabriqueMissiles.COULEUR_JOUEUR)

    @staticmethod
    def missile_ennemi(x: int, y: int) -> Missile:
        return Missile(x, y, pygame.Vector2(0, 6), FabriqueMissiles.COULEUR_ENNEMI)

    @staticmethod
    def missile_angle(x: int, y: int, angle_deg: float, vitesse: float) -> Missile:
        """90° = vers le bas, 0° = vers la droite, 180° = vers la gauche."""
        a = math.radians(angle_deg)
        vecteur = pygame.Vector2(math.cos(a) * vitesse, math.sin(a) * vitesse)
        return Missile(x, y, vecteur, FabriqueMissiles.COULEUR_ENNEMI)