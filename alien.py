import os
import pygame

DOSSIER = os.path.dirname(os.path.abspath(__file__))
DELAI_MS = 10_000

class Alien(pygame.sprite.Sprite):
    def __init__(self, x: int, y: int, numero: int = 0, intervalle_ms: int = 80_000) -> None:
        super().__init__()
        self.vitesse: int = 2
        self.direction: int = 1  # 1 = vers la droite (par défaut), -1 = vers la gauche
        self.intervalle_ms : int = intervalle_ms
        self.prochain_tir : int = pygame.time.get_ticks()  + numero * DELAI_MS

        chemin = os.path.join(DOSSIER, "./image/alien1.png")
        if not os.path.exists(chemin):
            raise FileNotFoundError(
                f"Image introuvable : {chemin}\nFichiers présents : {os.listdir(DOSSIER)}"
            )
        self.image: pygame.Surface = pygame.image.load(chemin).convert_alpha()
        self.rect: pygame.Rect = self.image.get_rect(topleft=(x, y))

    def update(self, ecran_rect: pygame.Rect | None = None) -> None:
        self.rect.x += self.vitesse * self.direction
        # Option : faire rebondir l'alien sur les bords
        if ecran_rect is not None:
            if self.rect.right >= ecran_rect.right:
                self.rect.right = ecran_rect.right
                self.direction = -1
            elif self.rect.left <= ecran_rect.left:
                self.rect.left = ecran_rect.left
                self.direction = 1

    def dessiner(self, ecran: pygame.Surface) -> None:
        ecran.blit(self.image, self.rect)

    def peut_tirer(self, maintenant: int) -> bool:
        if maintenant >= self.prochain_tir:
            self.prochain_tir = maintenant + self.intervalle_ms
            return True
        return False