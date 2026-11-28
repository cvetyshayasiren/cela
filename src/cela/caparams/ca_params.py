"""Automaton parameters."""

from cela.randomisation.random_seed import RandomSeed
from cela.render.colors import ColorManager


class Caparams:
    """Class with the parameters of the automaton."""

    def __init__(self, rule: list[list[int]]) -> None:
        """Initialize the parameters."""
        self.rule = rule

        self.height: int = 0
        self.width: int = 0

        self.figure = Figure()

        self.delay = Config.DELAY_BETWEEN_ITERATIONS
        self.pause = Pause()
        self.stuck_behaviour = StuckBehaviour()

        self.color_manager = ColorManager()

    def set_rule(self, rule: list[list[int]]) -> None:
        """Set the rule."""
        self.rule = rule

    def set_random_rule(self) -> None:
        """Set a random rule."""
        self.rule = random_rule()

    def set_size(self, height: int, width: int) -> None:
        """Set the size."""
        self.height = height
        self.width = width

    def invert_cells(self) -> None:
        """Invert the cells."""
        self.figure.invert_cells()

    def multiply_cells(self) -> None:
        """Multiply the cells."""
        self.figure.multiply_cells()
