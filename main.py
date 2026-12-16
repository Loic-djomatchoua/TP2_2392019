import pygame

from vaisseau import Vaisseau


def main() -> None:
    pygame.init()
    ecran = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Vaisseau - Nebula Strike")
    horloge = pygame.time.Clock()

    vaisseau = Vaisseau(400, 520)

    en_cours = True
    while en_cours:
        for evenement in pygame.event.get():
            if evenement.type == pygame.QUIT:
                en_cours = False

        vaisseau.deplacer(pygame.key.get_pressed(), ecran.get_rect())

        ecran.fill((6, 8, 20))
        vaisseau.dessiner(ecran)
        pygame.display.flip()
        horloge.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()