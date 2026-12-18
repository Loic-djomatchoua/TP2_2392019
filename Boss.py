import os
import pygame
import math
import random
from MissileEnnemi import MissileDirige

DOSSIER = os.path.dirname(os.path.abspath(__file__))


class Boss(pygame.sprite.Sprite):
    IMAGE = "image/boss.png"   # facultatif : un rectangle est dessiné si l'image n'existe pas
    TAILLE = (220, 130)

    def __init__(self, x: int, y: int, vies: int = 30) -> None:
        super().__init__()
        self.vitesse: int = 3
        self.direction: int = 1
        self.vies_max: int = vies
        self.vies: int = vies
        self.prochain_tir: int = pygame.time.get_ticks() + 1_500
        self.rafale_restante: int = 0
        self.prochain_coup_rafale: int = 0

        chemin = os.path.join(DOSSIER, self.IMAGE)
        if os.path.exists(chemin):
            image = pygame.image.load(chemin).convert_alpha()
            self.image = pygame.transform.scale(image, self.TAILLE)
        else:
            self.image = pygame.Surface(self.TAILLE, pygame.SRCALPHA)
            pygame.draw.rect(self.image, (150, 40, 200), self.image.get_rect(), border_radius=20)
            pygame.draw.circle(self.image, (255, 230, 90), (self.TAILLE[0] // 2, 60), 25)
        self.rect: pygame.Rect = self.image.get_rect(midtop=(x, y))

    def update(self, ecran_rect: pygame.Rect) -> None:
        self.rect.x += self.vitesse * self.direction
        if self.rect.right >= ecran_rect.right:
            self.rect.right = ecran_rect.right
            self.direction = -1
        elif self.rect.left <= ecran_rect.left:
            self.rect.left = ecran_rect.left
            self.direction = 1

    def phase(self) -> int:
        ratio = self.vies / self.vies_max
        return 1 if ratio > 0.66 else 2 if ratio > 0.33 else 3

    def _missile(self, x: int, y: int, angle_deg: float, vitesse: float) -> MissileDirige:
        # 90° = vers le bas, 0° = vers la droite, 180° = vers la gauche
        a = math.radians(angle_deg)
        return MissileDirige(x, y, math.cos(a) * vitesse, math.sin(a) * vitesse)

    def _vers(self, cible: pygame.Rect, vitesse: float) -> MissileDirige:
        x, y = self.rect.midbottom
        angle = math.degrees(math.atan2(cible.centery - y, cible.centerx - x))
        return self._missile(x, y, angle, vitesse)

    def tirer(self, maintenant: int, cible: pygame.Rect) -> list[MissileDirige]:
        # Rafale en cours : un tir visé toutes les 120 ms
        if self.rafale_restante > 0:
            if maintenant < self.prochain_coup_rafale:
                return []
            self.rafale_restante -= 1
            self.prochain_coup_rafale = maintenant + 120
            return [self._vers(cible, 8)]

        if maintenant < self.prochain_tir:
            return []

        phase = self.phase()
        motifs = ["triple", "eventail"]
        if phase >= 2:
            motifs.append("rafale")
        if phase >= 3:
            motifs.append("cercle")
        motif = random.choice(motifs)

        self.prochain_tir = maintenant + {1: 1_400, 2: 1_100, 3: 800}[phase]
        x, y = self.rect.midbottom
        tirs: list[MissileDirige] = []

        if motif == "triple":
            for dx in (-70, 0, 70):
                tirs.append(self._missile(self.rect.centerx + dx, y, 90, 6))
        elif motif == "eventail":
            for angle in range(50, 131, 20):  # 5 missiles de 50° à 130°
                tirs.append(self._missile(x, y, angle, 6))
        elif motif == "rafale":
            self.rafale_restante = 5
            self.prochain_coup_rafale = maintenant
        elif motif == "cercle":
            for angle in range(0, 360, 30):  # 12 missiles autour du boss
                tirs.append(self._missile(self.rect.centerx, self.rect.centery, angle, 5))
        return tirs

    def subir_degat(self, degats: int = 1) -> None:
        self.vies = max(0, self.vies - degats)

    def est_mort(self) -> bool:
        return self.vies <= 0



    def dessiner(self, ecran: pygame.Surface) -> None:
        ecran.blit(self.image, self.rect)
        # Barre de vie du boss, en haut de l'écran
        largeur = 300
        x = (ecran.get_width() - largeur) // 2
        pygame.draw.rect(ecran, (70, 70, 90), (x, 8, largeur, 14))
        rempli = int(largeur * self.vies / self.vies_max)
        pygame.draw.rect(ecran, (235, 50, 70), (x, 8, rempli, 14))