"""M1, Chapter 6, fig:coaster-opening. The square of the top speed of 14 large roller coasters against the height of
their first drop, with the line v^2 = 2 g h of a drop without friction.

Data: the Roller Coaster DataBase (refs/rcdb2026.yaml), in _m1_06.COASTERS. The error bars are the rounding of the
stored values (standard uncertainty); they are smaller than the gap to the line, which is the loss to friction and air.
"""

from _m1_06 import COASTERS, G, Frame, coasters

from phb.figlib import FULL, figure, style

DATA = coasters()
RATIO = [v2 / (2 * G * h) for h, _, v2, _ in DATA]
assert 0.88 < min(RATIO) and max(RATIO) < 1.0

ALT = ("A graph of the square of the top speed, from 0 to 2000 square metres per second squared, against the height "
       "of the first drop, from 0 to 100 metres. A straight line through the origin shows v squared equal to 2 g h. "
       "Fourteen points with small error bars lie between 59 and 98 metres, all on or a little below the line.")


@figure("m1-06-opening-coaster-v-vs-h", size=(FULL, 2.7), alt=ALT)
def opening(c):
    f = Frame(c, (0, 105), (0, 2100), (0, 0, 11.0, 5.2))
    f.axes(xlabel=r"h\ (\mathrm{m})", ylabel=r"v^2\ (\mathrm{m^2/s^2})", xticks=[0, 20, 40, 60, 80, 100],
           yticks=[0, 500, 1000, 1500, 2000], ylabelpos="right")
    c.curve([f(0, 0), f(105, 2 * G * 105)], color="accent", width=style.VECTOR)
    c.label(f(101, 2 * G * 101), r"v^2 = 2gh", pos="above left", color="accent")
    for (h, sh, v2, sv2) in DATA:
        f.errbar(h, v2, sx=sh, sy=sv2)
        c.point(f(h, v2), r=1.9)
    for name, _, h, vk, _ in COASTERS:
        if name in ("Fury 325", "Magnum XL-200", "Thunder Dolphin"):
            v2 = (vk / 3.6) ** 2
            c.text(f(h, v2), name, pos="below right", size="scriptsize", gap=4)
