"""Stuck behaviour."""


class StuckBehaviour:
    """Class for stuck behaviour."""

    def __init__(self) -> None:
        """Initialize the stuck behaviour."""
        self.last_cells = []
        self.last_cells_set = set()
        self.counter = 0
        self.period = 15

    def set_period(self, period: int) -> None:
        """Set the period."""
        self.period = period

    def reset(self) -> None:
        """Reset the stuck behaviour."""
        self.last_cells = []
        self.last_cells_set = set()
        self.counter = 0

    def update(self, cells: list[list[bool]]) -> None:
        """Update the stuck behaviour."""
        key = self._get_key(cells)
        if key in self.last_cells_set:
            self.counter += 1
        else:
            self.counter = 0
            self.last_cells.append(key)
            self.last_cells_set.add(key)

            if len(self.last_cells) > self.period:
                self.last_cells_set.remove(self.last_cells.pop(0))

    def _get_key(self, cells: list[list[bool]]) -> tuple[int, ...]:
        """Get the key."""
        return tuple(tuple(row) for row in cells)
