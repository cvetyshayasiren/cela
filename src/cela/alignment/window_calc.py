"""Window size and offset dataclasses."""


from dataclasses import dataclass


@dataclass(frozen=True)
class Size:
    """Size of a window."""

    width: int
    height: int


@dataclass(frozen=True)
class Offset:
    """Offset of a window."""

    x: int
    y: int
