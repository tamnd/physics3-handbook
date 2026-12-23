"""A1, Chapter 8, fig:hrd-barycentre. Sirius A and Sirius B on their orbits around their centre of mass, on the sky with
north up and east to the left. The relative orbit is that of fig:hrd-sirius-orbit (Bond et al. 2017, table 4). The
centre of mass divides the line from A to B in the ratio m_B : m_A (eq:hrd-orbit-ratio): A sits at -SHARE_B times the
relative offset and B at (1 - SHARE_B) times it, with SHARE_B = 2.4761 / 7.4957 = 0.3303, the share of Sirius B in the
total mass (ex:hrd-sirius-mass). The thin lines join the places of the two stars at five dates.
"""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_08 as t

O = t.SIRIUS_ORBIT
Q = t.SHARE_B
assert 0.329 < Q < 0.332
assert abs(Q * O["a"] - t.SIRIUS_A_ORBIT) < 1e-9

XR, YR = (8.5, -4.0), (-3.5, 5.5)
BOX = (0.0, 0.0, 3.5, 2.52)
DATES = [(O["t0"], "1994", "right"), (2000.0, "2000", "below"), (2006.0, "2006", "below left"),
         (2012.0, "2012", "above left"), (2019.6, "2019", "above")]

ALT = ("Two ellipses on the sky with north up and east to the left, a small one and a larger one, with a cross at "
       "their common focus, the centre of mass. Sirius A moves on the small ellipse, Sirius B on the larger one, "
       "about twice the size, on the far side of the cross. Five thin lines, for 1994, 2000, 2006, 2012 and 2019, each "
       "join a dot of Sirius A to a dot of Sirius B and pass through the cross; the dot of Sirius A is always nearer "
       "the cross.")


def place(year: float, k: float) -> tuple[float, float]:
    """(east, north) of a star at `year`: k = -Q for Sirius A, 1 - Q for Sirius B."""
    n, e = t.sirius_b(year)
    return k * e, k * n


@figure("a1-08-barycentre", size=(4.25, 3.1), aspect="auto", alt=ALT)
def barycentre(c):
    f = ph.Frame(c, XR, YR, box=BOX)
    years = np.linspace(O["t0"], O["t0"] + O["p"], 401)
    for k, col in ((-Q, "series2"), (1 - Q, "series1")):
        c.path([f(*place(y, k)) for y in years], color=col, width=style.CURVE, closed=True)
    for year, lab, pos in DATES:
        a, b = f(*place(year, -Q)), f(*place(year, 1 - Q))
        c.path([a, b], color="muted", width=style.CONSTR)
        c.point(a, color="series2", r=2.4)
        c.point(b, color="series1", r=1.7)
        c.text(b, lab, pos=pos, gap=3, size="footnotesize", halo=True)
    o = f(0, 0)
    c.path([o + (-0.07, -0.07), o + (0.07, 0.07)], color="ink", width=style.VECTOR)
    c.path([o + (-0.07, 0.07), o + (0.07, -0.07)], color="ink", width=style.VECTOR)
    west = min(years, key=lambda y: place(y, -Q)[0])
    c.text(f(*place(west, -Q)), "Sirius A", pos="right", gap=4, size="footnotesize", color="series2",
           halo=True)
    c.text(f(*place(2030.0, 1 - Q)), "Sirius B", pos="below", gap=4, size="footnotesize", color="series1",
           halo=True)
    p = f(-3.0, 4.6)
    c.arrow(p, p + (0, 0.45), color="ink", width=style.CTRL)
    c.arrow(p, p + (-0.45, 0), color="ink", width=style.CTRL)
    c.text(p + (0, 0.45), "N", pos="above", gap=1, size="footnotesize")
    c.text(p + (-0.45, 0), "E", pos="left", gap=1, size="footnotesize")
