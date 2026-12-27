#!/usr/bin/env python3
"""chaserr: run rate still required in a limited overs chase."""
import sys


def calc(target, scored, balls_left):
    """chaserr takes target, scored, balls_left."""
    return round((target-scored)*6/balls_left, 2)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: chaserr.py target scored balls_left")
    chaserr_in = [float(x) for x in sys.argv[1:]]
    print(calc(*chaserr_in), "runs per over needed")
