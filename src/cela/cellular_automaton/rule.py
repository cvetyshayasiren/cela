"""Rule class."""

from cela.config import Config


class Rule:
    """Class for the rule."""

    def __init__(self, born: list[int], survive: list[int]) -> None:
        """Initialize the rule."""
        self.born = born
        self.survive = survive

    def get_neighbours(self, x: int, y: int) -> int:
        """Get the number of neighbours."""
        count = 0
        for i in range(-1, 2):
            for j in range(-1, 2):
                if i == 0 and j == 0:
                    continue
                if self.cells[y + i][x + j]:
                    count += 1
        return count

    def apply_rule(self, cells: list[list[bool]]) -> list[list[bool]]:
        """Apply the rule."""
        new_cells = [[False for _ in range(len(cells[0]))] for _ in range(len(cells))]
        for i in range(len(cells)):
            for j in range(len(cells[0])):
                neighbours = self.get_neighbours(j, i)
                if cells[i][j]:
                    if neighbours in self.survive:
                        new_cells[i][j] = True
                else:
                    if neighbours in self.born:
                        new_cells[i][j] = True
        return new_cells
