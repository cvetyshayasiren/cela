"""Dataclass with all the program settings."""

from dataclasses import dataclass


@dataclass
class Config:
    """Dataclass with all the program settings."""

    # game window settings
    GAME_WIDTH: int = 120  # width of the game window
    GAME_HEIGHT: int = 30  # height of the game window

    # command line settings
    TERMINAL_WIDTH: int = 95  # approximate width of the terminal
    TERMINAL_HEIGHT: int = 40  # approximate height of the terminal
    RIGHT_PART_WIDTH: int = 33  # width of the right part with commands

    # settings for displaying the automaton
    DELAY_BETWEEN_ITERATIONS: float = 0.2  # delay between iterations
    DELAY_IN_PAUSED_MODE: float = 0.1  # delay if the game is paused

    # settings for the initial random arrangement
    RANDOM_ALIVE_FRACTION: float = 0.15  # fraction of living cells

    # settings for the "stuck" mode
    PERIOD: int = 15  # period of cell repetition
    STUCK_BEHAVIOUR: str = "pause"  # pause/continue/stop

    # other settings
    SEED: int | None = None  # seed for random generation
    DELIMITER: str = ", "  # delimiter for rule sets
    RESET_COLOR: str = "\033[0m"  # resets all colors
    DEBUG: bool = False  # debug mode

    # tips and rules
    RULE_SETS: dict[str, list[list[int]]] = {
        "gol": [[3], [2, 3]],  # game of life
        "gof": [[2], [2]],  # seeds
        "rr": [[1], [2]],  # replication rule
        "rra": [[1, 2], [1, 2]],  # replication rule for one axis
        "rrs": [[1, 2], [1, 2]],  # replication rule for one axis (symmetry)
    }
    RULE_SETS_NAMES: dict[str, str] = {
        "gol": "Game of Life",
        "gof": "Seeds",
        "rr": "Replication",
        "rra": "Replication (axis)",
        "rrs": "Replication (symmetry)",
    }
    KEY_TIPS: dict[str, str] = {
        "p": "pause/unpause",
        "q": "quit",
        "c": "change color",
        "s": "surprise",
        "r": "randomise rule",
        "i": "invert cells",
        "m": "multiply cells",
    }
