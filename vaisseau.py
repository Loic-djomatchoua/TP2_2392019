import pygame


class Vaisseau(pygame.sprite.Sprite):
    def __init__(self, x: int, y: int) -> None:
        super().__init__()
        self.vitesse: int = 5
        self.vies_max:int = 4
        self.vies: int = self.vies_max

        self.image: pygame.Surface = pygame.Surface((44, 48), pygame.SRCALPHA)

        pygame.draw.polygon(self.image, (70, 150, 255),
                            [(22, 0), (44, 41), (29, 35), (22, 48), (15, 35), (0, 41)])
        pygame.draw.circle(self.image, (200, 255, 255), (22, 20), 5)    # cockpit
        pygame.draw.rect(self.image, (235, 70, 70), (4, 29, 4, 10))     # canon gauche
        pygame.draw.rect(self.image, (235, 70, 70), (36, 29, 4, 10))    # canon droit

        self.rect: pygame.Rect = self.image.get_rect(center=(x, y))

    def deplacer(self, touches, ecran_rect: pygame.Rect) -> None:
        if touches[pygame.K_LEFT]:
            self.rect.x -= self.vitesse
        if touches[pygame.K_RIGHT]:
            self.rect.x += self.vitesse
        if touches[pygame.K_UP]:
            self.rect.y -= self.vitesse
        if touches[pygame.K_DOWN]:
            self.rect.y += self.vitesse


        self.rect.clamp_ip(ecran_rect)

    def dessiner(self, ecran: pygame.Surface) -> None:
        ecran.blit(self.image, self.rect)

    def subir_degat(self) -> None:
        self.vies = max(0, self.vies - 1)

    def est_mort(self) -> bool:
        return self.vies <= 0