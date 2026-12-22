"""F1, Chapter 3, fig:dim-unit-chain. The chain of ex:dim-70-mph: 70 mile/h times (1609.344 m)/(1 mile) times
(1 h)/(3600 s) is 31.29 m/s. Each fraction equals 1. The units that appear above and below the line, the mile and the
hour, are struck through in the accent.
"""

from phb.figlib import FULL, figure

from _f1_03 import MPH

V = 70 * MPH
assert abs(V - 31.29) < 0.005

ALT = ("A row of fractions joined by times signs. First 70 mile over h, then 1609.344 m over 1 mile, then 1 h over "
       "3600 s, then an equals sign and 31.29 m over s. The word mile in the first fraction and in the second, and "
       "the h in the first fraction and in the third, are struck through with lines in the accent. Under the second "
       "and the third fraction the words equals 1 are written.")

UP, DN = 0.17, -0.17


def frac(c, x, top, bottom, w):
    """A fraction centred at x with the line w wide; top and bottom are lists of (text, is_math, struck)."""
    c.path([(x - w / 2, 0), (x + w / 2, 0)], color="ink", width=0.6)
    for y, parts in ((UP, top), (DN, bottom)):
        n = sum(len(t) for t, _, _ in parts) + len(parts) - 1
        cw = 0.075                                   # the width of a character at 9 pt, in inches
        xx = x - n * cw / 2
        for t, ismath, struck in parts:
            wt = len(t) * cw
            if ismath:
                c.label((xx + wt / 2, y), t, pos="center", gap=0)
            else:
                c.text((xx + wt / 2, y), t, pos="center", gap=0)
            if struck:
                c.path([(xx - 0.02, y - 0.07), (xx + wt + 0.02, y + 0.07)], color="accent", width=0.9)
            xx += wt + cw


@figure("f1-03-unit-chain", size=(FULL, 1.0), alt=ALT)
def unit_chain(c):
    frac(c, 0.35, [("70", True, False), ("mile", False, True)], [("h", False, True)], 0.7)
    c.label((0.88, 0), r"\times", pos="center", gap=0)
    frac(c, 1.75, [("1609.344", True, False), ("m", False, False)], [("1", True, False), ("mile", False, True)], 1.4)
    c.label((2.62, 0), r"\times", pos="center", gap=0)
    frac(c, 3.2, [("1", True, False), ("h", False, True)], [("3600", True, False), ("s", False, False)], 0.8)
    c.label((3.82, 0), "=", pos="center", gap=0)
    frac(c, 4.55, [("31.29", True, False), ("m", False, False)], [("s", False, False)], 0.95)
    for x in (1.75, 3.2):
        c.text((x, -0.32), "= 1", pos="below", gap=1, color="mutedtext")
