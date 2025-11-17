from random import shuffle

class SzePuzzleLogic:
    """Egyszerű logikai réteg: kezeli a csempék indexeit és shuffle-t ad."""

    def __init__(self):
        self.tiles = []

    def set_tiles(self, indices):
        """Beállítja a csempék eredeti indexeit (pl. [0,1,2,...])"""
        self.tiles = list(indices)

    def shuffle(self):
        """Visszaad egy véletlen sorrendet (a tiles elemeinek permutációját)."""
        arr = self.tiles.copy()
        shuffle(arr)
        return arr
