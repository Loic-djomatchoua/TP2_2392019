from collections import defaultdict
from typing import Callable


class Evenements:
    """Observateur : les objets s'abonnent à des événements nommés."""

    def __init__(self) -> None:
        self._abonnes: dict[str, list[Callable]] = defaultdict(list)

    def abonner(self, nom: str, rappel: Callable) -> None:
        self._abonnes[nom].append(rappel)

    def publier(self, nom: str, **donnees) -> None:
        for rappel in list(self._abonnes[nom]):
            rappel(**donnees)