class Sante:
    def __init__(self, maximum: int) -> None:
        self.maximum: int = maximum
        self.actuelle: int = maximum

    def subir_degat(self, degats: int = 1) -> None:
        self.actuelle = max(0, self.actuelle - degats)

    def tuer(self) -> None:
        self.actuelle = 0

    def est_morte(self) -> bool:
        return self.actuelle <= 0

    def ratio(self) -> float:
        return self.actuelle / self.maximum