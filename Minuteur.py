import pygame


class Minuteur:
    def __init__(self, intervalle_ms: int, delai_initial_ms: int = 0) -> None:
        self.intervalle_ms: int = intervalle_ms
        self.prochain: int = pygame.time.get_ticks() + delai_initial_ms

    def consommer(self, maintenant: int) -> bool:
        """Renvoie True et relance le minuteur si le délai est écoulé."""
        if maintenant >= self.prochain:
            self.prochain = maintenant + self.intervalle_ms
            return True
        return False