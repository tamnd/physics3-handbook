"""E3, Chapter 12, fig:grt-overlap. The wavelength that reaches each direction, 600 lines/mm, light square on.

d = 10^6/600 nm = 1666.7 nm (D600 of _e3_12). Each order m = 1, 2, 3 is the line lambda = d sin(theta)/m, for theta
from 0 to 90 degrees (horizontal axis, ticks every 15 degrees) and lambda from 200 to 1000 nm (vertical axis), cut at
1000 nm; the lines in the accent, each labelled with its m. The shaded band, a light grey from 400 to 700 nm across
the plot, is the light a phone camera records. A detector at the fixed angle theta = asin(800/d) = 28.69 degrees
(the dashed vertical line) receives 800 nm in the first order, 400 nm in the second and 266.7 nm, rounded 267 nm,
in the third (asserted), each marked by a dot and its wavelength; the label 400 nm stands to the left of its dot,
a little above the lower edge of the band, between the orders 1 and 2.
"""

import math

import numpy as np

from _e3_12 import D600, W
from phb.figlib import FILL, figure, style
from phb.figlib import physics as ph

TH = math.degrees(math.asin(800.0 / D600))
LAMS = [D600 * math.sin(math.radians(TH)) / m for m in (1, 2, 3)]
assert round(TH, 2) == 28.69 and round(800.0 / D600, 2) == 0.48
assert [round(v) for v in LAMS] == [800, 400, 267]
BOX = (0.0, 0.0, 3.6, 2.0)
YR = (200.0, 1000.0)

ALT = ("A graph of the wavelength, from 200 to 1000 nanometres, against the angle from the normal, from 0 to 90 "
       "degrees, for a grating of 600 lines per millimetre. Three rising lines, one for each order: the first order "
       "reaches 1000 nanometres at 37 degrees, the second rises half as fast and the third a third as fast. A grey "
       "band from 400 to 700 nanometres marks what a phone camera records. A dashed vertical line at 28.7 degrees "
       "crosses the three lines at 800, 400 and 267 nanometres.")


@figure("e3-12-overlap", size=(W(0.9), 2.45), alt=ALT)
def overlap(c):
    f = ph.Frame(c, (0.0, 90.0), YR, box=BOX)
    c.polygon([f(0, 400), f(90, 400), f(90, 700), f(0, 700)], fill="light", color=None, layer=FILL)
    f.axes(r"\theta", r"\lambda", r"^\circ", "nm", xticks=range(0, 91, 15), yticks=range(200, 1001, 200),
           grid=False, over=(0.15, 0.12))
    c.text(f(76, 630), "phone camera", pos="center")
    for m in (1, 2, 3):
        ts = np.linspace(0.0, 90.0, 901)
        ls = D600 * np.sin(np.radians(ts)) / m
        keep = (ls <= YR[1]) & (ls >= YR[0])
        f.curve((ts[keep], ls[keep]), color="accent", width=style.CURVE)
        if m == 1:
            c.label(f(36.9, 1000), "m = 1", pos="right", gap=4)
        else:
            c.label(f(90, ls[-1]), rf"m = {m}", pos="right", gap=4)
    c.segment(f(TH, YR[0]), f(TH, YR[1]), color="ink", width=style.CTRL, dash="dashed")
    # 400 nm sits to the left of its dot, inside the band between the orders 1 and 2, clear of the order 3
    for lam, at, pos in zip(LAMS, (0, 35, 0), ("left", "left", "below right")):
        f.point(TH, lam)
        c.label(f(TH, lam + at), rf"{round(lam)}\ \mathrm{{nm}}", pos=pos, gap=3)
