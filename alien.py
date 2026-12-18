import os
import pygame

DOSSIER = os.path.dirname(os.path.abspath(__file__))
DELAI_MS = 10_000


class Alien(pygame.sprite.Sprite):
    IMAGE = "image/alien1.png"
    TAILLE = (60, 45)  # taille d'affichage, pour que la grille soit régulière

    def __init__(self, x: int, y: int, numero: int = 0, intervalle_ms: int = 80_000) -> None:
        super().__init__()
        self.vitesse: int = 0
        self.direction: int = 1
        self.intervalle_ms: int = intervalle_ms
        self.prochain_tir: int = pygame.time.get_ticks() + numero * DELAI_MS

        chemin = os.path.join(DOSSIER, self.IMAGE)
        if not os.path.exists(chemin):
            raise FileNotFoundError(
                f"Image introuvable : {chemin}\nFichiers présents : {os.listdir(DOSSIER)}"
            )
        image = pygame.image.load(chemin).convert_alpha()
        self.image: pygame.Surface = pygame.transform.scale(image, self.TAILLE)
        self.rect: pygame.Rect = self.image.get_rect(topleft=(x, y))

    def update(self, ecran_rect: pygame.Rect | None = None) -> None:
        pass  # les aliens sont statiques

    def dessiner(self, ecran: pygame.Surface) -> None:
        ecran.blit(self.image, self.rect)

    def peut_tirer(self, maintenant: int) -> bool:
        if maintenant >= self.prochain_tir:
            self.prochain_tir = maintenant + self.intervalle_ms
            return True
        return False