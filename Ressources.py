import os
import pygame

DOSSIER = os.path.dirname(os.path.abspath(__file__))


class ChargeurImages:
    """Poids-mouche : chaque image n'est chargée et redimensionnée qu'une fois."""
    _cache: dict[tuple[str, tuple[int, int]], pygame.Surface] = {}

    @classmethod
    def charger(cls, chemin_relatif: str, taille: tuple[int, int],
                obligatoire: bool = True) -> pygame.Surface | None:
        cle = (chemin_relatif, taille)
        if cle in cls._cache:
            return cls._cache[cle]
        chemin = os.path.join(DOSSIER, chemin_relatif)
        if not os.path.exists(chemin):
            if obligatoire:
                raise FileNotFoundError(f"Image introuvable : {chemin}")
            return None
        image = pygame.image.load(chemin).convert_alpha()
        cls._cache[cle] = pygame.transform.scale(image, taille)
        return cls._cache[cle]