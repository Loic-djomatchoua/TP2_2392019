import pygame

from alien import Alien
from Missile import Missile
from MissileEnnemi import MissileEnnemi
from Sentinelle import Sentinelle
from vaisseau import Vaisseau
from Score import Score



def main() -> None:
    pygame.init()
    ecran = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Vaisseau - Nebula Strike")
    horloge = pygame.time.Clock()

    vaisseau = Vaisseau(400, 520)
    missiles = pygame.sprite.Group()
    missiles_ennemis = pygame.sprite.Group()

    score = Score()

    aliens = pygame.sprite.Group()
    for i in range(8):
        aliens.add(Alien(60 + i * 85, 40, numero=i))

    sentinelles = pygame.sprite.Group()
    x = 100
    for i, (ecart, vision) in enumerate([(120, 200), (160, 300), (100, 400)]):
        sentinelles.add(Sentinelle(x, 110, numero=i, vision=vision))
        x += ecart

    en_cours = True
    while en_cours:
        for evenement in pygame.event.get():
            if evenement.type == pygame.QUIT:
                en_cours = False
            elif evenement.type == pygame.KEYDOWN and evenement.key == pygame.K_RETURN:
                missiles.add(Missile(vaisseau.rect.centerx, vaisseau.rect.top))

        ecran_rect = ecran.get_rect()
        vaisseau.deplacer(pygame.key.get_pressed(), ecran_rect)
        missiles.update()
        aliens.update(ecran_rect)
        sentinelles.update(ecran_rect)

        # Tirs ennemis
        maintenant = pygame.time.get_ticks()
        for alien in aliens:
            if alien.peut_tirer(maintenant):
                missiles_ennemis.add(MissileEnnemi(alien.rect.centerx, alien.rect.bottom))
        for s in sentinelles:
            if s.peut_tirer(maintenant, vaisseau.rect):
                missiles_ennemis.add(MissileEnnemi(s.rect.centerx, s.rect.bottom))
        missiles_ennemis.update(ecran_rect)

        # Vos missiles détruisent les ennemis (missile et ennemi supprimés)
        aliens_touches = pygame.sprite.groupcollide(missiles, aliens, True, True)
        for alien_tue in aliens_touches.values():
            score.alien_tue(len(alien_tue))

        # Un missile ennemi ou un ennemi touche le vaisseau : fin de partie
        if (pygame.sprite.spritecollide(vaisseau, missiles_ennemis, True)
                or pygame.sprite.spritecollide(vaisseau, aliens, False)
                or pygame.sprite.spritecollide(vaisseau, sentinelles, False)):
            en_cours = False

        # Victoire : plus aucun ennemi
        if not aliens and not sentinelles:
            en_cours = False

        ecran.fill((6, 8, 20))
        vaisseau.dessiner(ecran)
        missiles.draw(ecran)
        missiles_ennemis.draw(ecran)
        aliens.draw(ecran)
        sentinelles.draw(ecran)
        score.dessiner(ecran)
        pygame.display.flip()
        horloge.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()