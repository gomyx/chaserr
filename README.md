# chaserr

Clock page CLK2612270330A, published 2026-12-27 03:30 UTC.

Two quiet overs can turn a stroll into a scramble faster than the crowd notices.

This folder holds `chaserr`, a short script for the run rate still required in a limited overs chase, with no packages to install.

## As a module

The function behind `chaserr` can be called directly:

```python
>>> from chaserr import calc
>>> calc(220.0, 90.0, 60.0)
13.0
```

## The whole file

`chaserr.py` is short enough to show here:

```python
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
```
## Behaviour

Range checking is left to you: `chaserr` trusts the numbers it gets. It will print usage if the count is off, and Python raises an error for input that is not numeric or divides by zero.

## Notes

Target means the runs needed to win, and balls are counted rather than overs to dodge the odd decimal notation.

## Examples

Each cell of the last column was computed by `chaserr`, holding balls_left at 60.

| target | scored | chaserr says |
|---|---|---|
| 150 | 20 | 13.0 runs per over needed |
| 150 | 60 | 9.0 runs per over needed |
| 150 | 90 | 6.0 runs per over needed |
| 150 | 120 | 3.0 runs per over needed |
| 150 | 145 | 0.5 runs per over needed |
| 180 | 20 | 16.0 runs per over needed |
| 180 | 60 | 12.0 runs per over needed |
| 180 | 90 | 9.0 runs per over needed |
| 180 | 120 | 6.0 runs per over needed |
| 180 | 145 | 3.5 runs per over needed |
| 220 | 20 | 20.0 runs per over needed |
| 220 | 60 | 16.0 runs per over needed |
| 220 | 90 | 13.0 runs per over needed |
| 220 | 120 | 10.0 runs per over needed |
| 220 | 145 | 7.5 runs per over needed |
| 280 | 20 | 26.0 runs per over needed |
| 280 | 60 | 22.0 runs per over needed |
| 280 | 90 | 19.0 runs per over needed |
| 280 | 120 | 16.0 runs per over needed |
| 280 | 145 | 13.5 runs per over needed |
| 340 | 20 | 32.0 runs per over needed |
| 340 | 60 | 28.0 runs per over needed |
| 340 | 90 | 25.0 runs per over needed |
| 340 | 120 | 22.0 runs per over needed |
| 340 | 145 | 19.5 runs per over needed |

## Quick start

A first go with `chaserr`:

```sh
python3 chaserr.py 220 90 60
```

What `chaserr` writes back:

```
13.0 runs per over needed
```

`chaserr` expects target, scored, balls_left and nothing more.

## Terminal session

Calls to `chaserr` with the replies underneath each.

```console
$ python3 chaserr.py 150 20 60
13.0 runs per over needed
$ python3 chaserr.py 150 60 60
9.0 runs per over needed
$ python3 chaserr.py 150 90 60
6.0 runs per over needed
$ python3 chaserr.py 150 120 60
3.0 runs per over needed
$ python3 chaserr.py 150 145 60
0.5 runs per over needed
$ python3 chaserr.py 180 20 60
16.0 runs per over needed
$ python3 chaserr.py 180 60 60
12.0 runs per over needed
$ python3 chaserr.py 180 90 60
9.0 runs per over needed
$ python3 chaserr.py 180 120 60
6.0 runs per over needed
$ python3 chaserr.py 180 145 60
3.5 runs per over needed
$ python3 chaserr.py 220 20 60
20.0 runs per over needed
$ python3 chaserr.py 220 60 60
16.0 runs per over needed
$ python3 chaserr.py 220 90 60
13.0 runs per over needed
$ python3 chaserr.py 220 120 60
10.0 runs per over needed
$ python3 chaserr.py 220 145 60
7.5 runs per over needed
$ python3 chaserr.py 280 20 60
26.0 runs per over needed
$ python3 chaserr.py 280 60 60
22.0 runs per over needed
$ python3 chaserr.py 280 90 60
19.0 runs per over needed
$ python3 chaserr.py 280 120 60
16.0 runs per over needed
$ python3 chaserr.py 280 145 60
13.5 runs per over needed
$ python3 chaserr.py 340 20 60
32.0 runs per over needed
$ python3 chaserr.py 340 60 60
28.0 runs per over needed
$ python3 chaserr.py 340 90 60
25.0 runs per over needed
$ python3 chaserr.py 340 120 60
22.0 runs per over needed
$ python3 chaserr.py 340 145 60
19.5 runs per over needed
```

