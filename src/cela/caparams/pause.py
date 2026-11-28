"""Pause management."""

from cela.config import Config


class Pause:
    """Class for pause management."""

    def __init__(self) -> None:
        """Initialize the pause."""
        self.is_paused = False
        self.delay = Config.DELAY_BETWEEN_ITERATIONS

    def switch(self) -> None:
        """Switch the pause."""
        self.is_paused = not self.is_paused

    def set_delay(self, delay: float) -> None:
        """Set the delay."""
        self.delay = delay
