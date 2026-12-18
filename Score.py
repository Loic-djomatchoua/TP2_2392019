import pygame

class Score:
    POINTS_ALIEN: int = 4

    def __init__(self, x: int = 10, y: int = 10) -> None:
        self.valeur: int = 0
        self.police: pygame.font.Font = pygame.font.SysFont("consolas", 24)
        self.position: tuple[int, int] = (x, y)

    def ajouter(self, points: int) -> None:
        self.valeur += points

    def alien_tue(self, nombre: int = 1) -> None:
        self.ajouter(self.POINTS_ALIEN * nombre)

    def dessiner(self, ecran: pygame.Surface) -> None:
        texte = self.police.render(f"Score : {self.valeur}", True, (255, 255, 255))
        ecran.blit(texte, self.position)