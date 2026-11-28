"""CLI for launching cellular automaton."""

import argparse
import curses

import numpy as np

from cela.parsing.arg_parser import arg_parser, args_to_params
from cela.player.player import Player
from cela.render.colors import ColorManager
from cela.randomisation.random_seed import RandomSeed


def main() -> None:
    """Entry point of the cellular automaton."""
    args = arg_parser.parse_args()
    params = args_to_params(args)

    RandomSeed.set_seed(params.seed)

    ColorManager().init_colors()

    curses.wrapper(Player(params).play)
