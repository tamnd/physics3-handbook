"""Shared numbers and tools of E4, Chapter 3: fields in matter (the figures of the opening, sections 1 and 2, and the
exercises on the bar and the cable).

EPS0                 the constant of constants.yaml (CODATA 2022).
plus(c, p, s)        a plus sign drawn as two strokes of half length s at p (units of the canvas), in the accent: a
                     charge mark that can be smaller than a label of 9 pt.
minus(c, p, s)       a minus sign drawn as one stroke of half length s at p, in ink.
dipole(c, p, l, s)   a small dipole along +x centred at p, of length l: a grey stroke with a minus at its left end and
                     a plus at its right end, the signs of half length s.
"""

from phb.figlib import style

EPS0 = 8.8541878188e-12


def plus(c, p, s, color="accent", width=style.VECTOR):
    x, y = p
    c.segment((x - s, y), (x + s, y), color=color, width=width)
    c.segment((x, y - s), (x, y + s), color=color, width=width)


def minus(c, p, s, color="ink", width=style.VECTOR):
    x, y = p
    c.segment((x - s, y), (x + s, y), color=color, width=width)


def dipole(c, p, l, s, width=style.CTRL):
    x, y = p
    c.segment((x - l / 2, y), (x + l / 2, y), color="muted", width=width)
    minus(c, (x - l / 2, y), s)
    plus(c, (x + l / 2, y), s)
