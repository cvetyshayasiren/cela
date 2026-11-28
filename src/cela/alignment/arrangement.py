"""Arrangement and window generation."""

from cela.alignment.window_calc import Size, Offset


class Arrangment:
    """Arrangement and window generation."""

    @staticmethod
    def arrangement(
        width: int,
        height: int,
        fraction: float,
        size: Size,
        offset: Offset,
    ) -> tuple[list[str], int, int]:
        """Arrangement generation."""
        if fraction is None:
            fraction = 0
        if fraction > 1:
            fraction = 1
        if fraction < 0:
            fraction = 0

        if offset is None:
            offset = Offset(0, 0)

        if width is None:
            width = size.width
        if height is None:
            height = size.height

        width = min(width, size.width)
        height = min(height, size.height)

        x = (size.width - width) // 2 + offset.x
        y = (size.height - height) // 2 + offset.y

        if x < 0:
            x = 0
        if y < 0:
            y = 0

        if x + width > size.width:
            width = size.width - x
        if y + height > size.height:
            height = size.height - y

        arrangement = [" " * size.width for _ in range(size.height)]

        for i in range(y, y + height):
            for j in range(x, x + width):
                if i == y or i == y + height - 1 or j == x or j == x + width - 1:
                    arrangement[i] = arrangement[i][:j] + "*" + arrangement[i][j + 1 :]

        return arrangement, x, y
