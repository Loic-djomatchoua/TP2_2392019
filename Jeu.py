import pygame

from Boss import Boss
from Configuration import Configuration
from Evenements import Evenements
from FabriqueEnnemi import FabriqueEnnemis
from Interface import BarreVie, Score
from vaisseau import Vaisseau


class Jeu:
    def __init__(self) -> None:
        pygame.init()
        self.ecran = pygame.display.set_mode((Configuration.LARGEUR, Configuration.HAUTEUR))
        pygame.display.set_caption("Vaisseau - Nebula Strike")
        self.horloge = pygame.time.Clock()
        self.ecran_rect = self.ecran.get_rect()

        self.evenements = Evenements()
        self.score = Score(self.evenements)
        self.barre_vie = BarreVie()
        self.vaisseau = Vaisseau(400, 520)

        self.missiles_joueur = pygame.sprite.Group()
        self.missiles_ennemis = pygame.sprite.Group()
        self.aliens = FabriqueEnnemis.creer_flotte(self.ecran_rect)
        self.sentinelles = FabriqueEnnemis.creer_sentinelles()
        self.boss: Boss | None = None
        self.en_cours = True

        self.evenements.abonner("ennemi_tue", self.score.sur_ennemi_tue)
        self.evenements.abonner("score_modifie", self._verifier_apparition_boss)

    def executer(self) -> None:
        while self.en_cours:
            self._gerer_evenements()
            self._mettre_a_jour()
            self._gerer_collisions()
            self._dessiner()
            self.horloge.tick(Configuration.FPS)
        pygame.quit()

    def _ennemis(self) -> list:
        ennemis = [*self.aliens, *self.sentinelles]
        if self.boss is not None:
            ennemis.append(self.boss)
        return ennemis

    def _gerer_evenements(self) -> None:
        for evenement in pygame.event.get():
            if evenement.type == pygame.QUIT:
                self.en_cours = False
            elif evenement.type == pygame.KEYDOWN and evenement.key == pygame.K_RETURN:
                self.missiles_joueur.add(self.vaisseau.tirer())

    def _mettre_a_jour(self) -> None:
        maintenant = pygame.time.get_ticks()
        self.vaisseau.mettre_a_jour(self.ecran_rect)
        for ennemi in self._ennemis():
            ennemi.mettre_a_jour(self.ecran_rect)
            self.missiles_ennemis.add(ennemi.tirer(maintenant, self.vaisseau.rect))
        for missile in [*self.missiles_joueur, *self.missiles_ennemis]:
            missile.mettre_a_jour(self.ecran_rect)

    def _gerer_collisions(self) -> None:
        self._missiles_contre_ennemis()
        self._ennemis_contre_vaisseau()
        if self.vaisseau.est_mort():
            self.en_cours = False

    def _missiles_contre_ennemis(self) -> None:
        for groupe in (self.aliens, self.sentinelles):
            touches = pygame.sprite.groupcollide(self.missiles_joueur, groupe, True, True)
            tues = {ennemi for liste in touches.values() for ennemi in liste}
            for ennemi in tues:
                self.evenements.publier("ennemi_tue", ennemi=ennemi)
        if self.boss is not None:
            for _ in pygame.sprite.spritecollide(self.boss, self.missiles_joueur, True):
                self.boss.subir_degat()
            if self.boss.est_mort():
                self.en_cours = False  # victoire

    def _ennemis_contre_vaisseau(self) -> None:
        for _ in pygame.sprite.spritecollide(self.vaisseau, self.missiles_ennemis, True):
            self.vaisseau.subir_degat()
        if any(e.rect.colliderect(self.vaisseau.rect) for e in self._ennemis()):
            self.vaisseau.sante.tuer()

    def _verifier_apparition_boss(self, valeur: int) -> None:
        if self.boss is None and valeur >= Configuration.SEUIL_BOSS:
            self.aliens.empty()
            self.sentinelles.empty()
            self.missiles_ennemis.empty()
            self.boss = FabriqueEnnemis.creer_boss(self.ecran_rect)

    def _dessiner(self) -> None:
        self.ecran.fill(Configuration.COULEUR_FOND)
        self.vaisseau.dessiner(self.ecran)
        for groupe in (self.missiles_joueur, self.missiles_ennemis, self.aliens, self.sentinelles):
            for entite in groupe:
                entite.dessiner(self.ecran)
        if self.boss is not None:
            self.boss.dessiner(self.ecran)
        self.score.dessiner(self.ecran)
        self.barre_vie.dessiner(self.ecran, self.vaisseau.sante)
        pygame.display.flip()