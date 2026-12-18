import pygame

from alien import Alien
from Missile import Missile
from MissileEnnemi import MissileEnnemi
from Sentinelle import Sentinelle
from vaisseau import Vaisseau
from Score import Score
from BarreVie import BarreVie
from Boss import Boss



def main() -> None:
    pygame.init()
    ecran = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Vaisseau - Nebula Strike")
    horloge = pygame.time.Clock()

    vaisseau = Vaisseau(400, 520)
    missiles = pygame.sprite.Group()
    missiles_ennemis = pygame.sprite.Group()

    barre_vie = BarreVie()
    score = Score()

    boss = None
    SEUIL_BOSS = 60
    ECART_X = 15  # espace horizontal entre deux aliens (px)
    ECART_Y = 12  # espace vertical entre deux lignes (px)

    def creer_flotte(ecran_rect: pygame.Rect) -> pygame.sprite.Group:
        flotte = pygame.sprite.Group()
        largeur, hauteur = Alien.TAILLE
        zone_hauteur = ecran_rect.height // 2  # moitié supérieure

        pas_x = largeur + ECART_X
        pas_y = hauteur + ECART_Y

        colonnes = (ecran_rect.width + ECART_X) // pas_x
        lignes = (zone_hauteur + ECART_Y) // pas_y

        # Centrage de la grille dans la moitié haute de l'écran
        largeur_grille = colonnes * largeur + (colonnes - 1) * ECART_X
        hauteur_grille = lignes * hauteur + (lignes - 1) * ECART_Y
        marge_x = (ecran_rect.width - largeur_grille) // 2
        marge_y = (zone_hauteur - hauteur_grille) // 2

        for ligne in range(lignes):
            for colonne in range(colonnes):
                numero = (ligne * colonnes + colonne) % 8
                flotte.add(Alien(marge_x + colonne * pas_x,
                                 marge_y + ligne * pas_y,
                                 numero=numero))
        return flotte



    aliens = creer_flotte(ecran.get_rect())
    sentinelles = pygame.sprite.Group()
    x = 100
    for i, (ecart, vision) in enumerate([(120, 200), (160, 300), (100, 400)]):
        sentinelles.add(Sentinelle(x, 320, numero=i, vision=vision))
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

        # Apparition du boss
        if boss is None and score.valeur >= SEUIL_BOSS:
            aliens.empty()
            sentinelles.empty()
            missiles_ennemis.empty()
            boss = Boss(ecran_rect.centerx, 40)

        if boss is not None:
            boss.update(ecran_rect)
            missiles_ennemis.add(boss.tirer(maintenant, vaisseau.rect))
            for _ in pygame.sprite.spritecollide(boss, missiles, True):
                boss.subir_degat()
            if boss.rect.colliderect(vaisseau.rect):
                vaisseau.vies = 0
            if boss.est_mort():
                en_cours = False  # victoire

        # Vos missiles détruisent les ennemis (missile et ennemi supprimés)
        aliens_touches = pygame.sprite.groupcollide(missiles, aliens, True, True)
        for alien_tue in aliens_touches.values():
            score.alien_tue(len(alien_tue))

        sentinelles_touchees = pygame.sprite.groupcollide(missiles, sentinelles, True, True)
        for tuee in sentinelles_touchees.values():
            score.alien_tue(len(tuee))


        # Un missile ennemi ou un ennemi touche le vaisseau : fin de partie
        for _ in pygame.sprite.spritecollide(vaisseau, missiles_ennemis, True):
            vaisseau.subir_degat()

        # Le contact direct avec un ennemi reste fatal
        if (pygame.sprite.spritecollide(vaisseau, aliens, False)
                or pygame.sprite.spritecollide(vaisseau, sentinelles, False)):
            vaisseau.vies = 0

        if vaisseau.est_mort():
            en_cours = False


        ecran.fill((6, 8, 20))
        vaisseau.dessiner(ecran)
        missiles.draw(ecran)
        missiles_ennemis.draw(ecran)
        aliens.draw(ecran)
        sentinelles.draw(ecran)
        score.dessiner(ecran)
        barre_vie.dessiner(ecran, vaisseau.vies, vaisseau.vies_max)
        if boss is not None:
            boss.dessiner(ecran)
        pygame.display.flip()
        horloge.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()