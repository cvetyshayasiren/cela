"""Figure class."""

from cela.alignment.window_calc import Size
from cela.config import Config
from cela.cellular_automaton.rule import Rule

from cela.randomisation.random_seed import RandomSeed

import numpy as np


class Figure:
    """Class for the figure."""

    def __init__(self) -> None:
        """Initialize the figure."""
        self.cells = np.zeros((Config.GAME_HEIGHT, Config.GAME_WIDTH), dtype=bool)
        self.symbols = ["#"]

    def randomise(self, fraction: float | None = None) -> None:
        """Randomise the figure."""
        if fraction is None:
            fraction = Config.RANDOM_ALIVE_FRACTION

        self.cells = np.random.rand(Config.GAME_HEIGHT, Config.GAME_WIDTH) < fraction

    def change_symbols(self, symbols: list[str]) -> None:
        """Change the symbols."""
        self.symbols = symbols

    def invert_cells(self) -> None:
        """Invert the cells."""
        self.cells = np.invert(self.cells)

    def multiply_cells(self) -> None:
        """Multiply the cells."""
        self.cells = np.repeat(np.repeat(self.cells, 2, axis=0), 2, axis=1)
