"""Q1, Chapter 5, fig:xry-moseley-ladder. Moseley's K lines of calcium to zinc, data/Q1/moseley1914, redrawn as the
strips of his photographs: in each strip a thick line at the wavelength of alpha and a thin line at beta. The beta
line of manganese is left out, because the printed value cannot be right. Scandium, 21, was not measured."""

import sys

sys.path.insert(0, "figs/Q1")

from _q1_05 import rows, xaxis  # noqa: E402

from phb.figlib import FULL, figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("Ten horizontal strips, one above the other, labelled from top to bottom Ca 20, Ti 22, V 23, Cr 24, Mn 25, "
       "Fe 26, Co 27, Ni 28, Cu 29 and Zn 30, with a horizontal axis below them, the wavelength from 120 to 350 "
       "picometres. Each strip has a thick dark line labelled alpha and, to its left, a thinner line labelled beta; "
       "the strip of Mn has only the alpha line. From Ca at the top to Zn at the bottom the two lines move to the "
       "left, by smaller steps at the bottom. Between Ca and Ti a gap is left, labelled Sc 21 not measured.")

STRIPS = [(r["symbol"], int(r["N"]), float(r["alpha_1e-8cm"]) * 100,
           None if r["symbol"] == "Mn" or not r["beta_1e-8cm"] else float(r["beta_1e-8cm"]) * 100)
          for r in rows("moseley1914", "k-series") if 20 <= int(r["N"]) <= 30]
assert [s for s, *_ in STRIPS] == ["Ca", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn"]
STEP, HS = 0.3, 0.11      # the step between strips and the half height of a strip


@figure("q1-05-moseley-ladder", size=(FULL, 3.2), alt=ALT)
def moseley_ladder(c):
    top = 11.5 * STEP
    g = ph.Frame(c, (120, 350), (0, top), box=(0, 0, 7.0, top))
    for el, z, a, b in STRIPS:
        y = (31 - z) * STEP
        c.region([g(120, y - HS), g(350, y - HS), g(350, y + HS), g(120, y + HS)], color="ink", k=0.85)
        c.segment(g(a, y - HS), g(a, y + HS), color="ink", width=2.2)
        if b is not None:
            c.segment(g(b, y - HS), g(b, y + HS), color="ink", width=0.8)
        c.text(g(120, y), f"{el} {z}", pos="left", gap=5)
        if el == "Ca":
            c.label(g(a, y + HS), r"\alpha", pos="above", gap=1.5)
            c.label(g(b, y + HS), r"\beta", pos="above", gap=1.5)
    c.text(g(235, 10 * STEP), "Sc 21 not measured", pos="center")
    xaxis(c, g, range(120, 351, 20), r"\lambda", "pm")
