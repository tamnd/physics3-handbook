"""E4, Chapter 3, fig:fim-rise. Oil between two vertical plates, with no voltage and at 1 kV.

A sketch, not to scale. The plates are 2 mm apart (0.8 in the drawing). With no voltage the oil between them stands
0.25 above the level outside, with a meniscus that climbs the plates (surface tension; in a real gap of 2 mm the rise
is about 4 mm). At 1 kV it rises by a further h, drawn 0.4 high; the real h is 0.245 mm, far less than the capillary
rise, so the drawing makes it larger than it is (the caption and the ALT say so). The field E (ink arrows, from the
plate at + to the plate at -) has the same length above and below the surface of the oil, since E = V/d in both.
Asserted, from ex:fim-rise: E = 5.0e5 V/m, a pressure of 2.21 Pa, h = 0.245 mm, and 8.8 mm at 3 MV/m.
"""

import numpy as np

from _e4_03b import EPS0, MATTER
from phb.figlib import FULL, figure, physics as ph, style

# ex:fim-rise
D, VOLT, EPS, RHO, G = 2.0e-3, 1.0e3, 3.0, 920.0, 9.81
E = VOLT / D
PRESSURE = 0.5 * EPS0 * (EPS - 1) * E ** 2
HEIGHT = PRESSURE / (RHO * G)
assert abs(E - 5.0e5) < 1 and abs(PRESSURE - 2.21) < 0.005 and abs(HEIGHT - 0.245e-3) < 0.5e-6
assert abs(36 * HEIGHT - 8.8e-3) < 0.05e-3

XI, XO = 0.40, 0.47              # inner and outer faces of the plates
PB, PTOP = -0.75, 1.35           # bottom and top of the plates
DW, DB, DT = 1.45, -1.0, 0.35    # the dish: half-width, bottom, rim
CAP, RISE = 0.25, 0.40           # capillary rise, and the further rise h as drawn


def meniscus(top, n=41):
    """The surface between the plates: lowest at the middle, climbing 0.08 up each plate."""
    xs = np.linspace(-XI, XI, n)
    return np.stack([xs, top + 0.08 * (xs / XI) ** 6], axis=1)


ALT = ("Two panels, each a dish of oil, shaded grey, with two vertical plates dipping into it side by side, close "
       "together. (a) With no voltage, the oil between the plates stands a little above the level outside, with a "
       "curved surface that climbs the plates. The gap between the plates is marked 2 mm. (b) The plates are joined "
       "to a 1 kV battery, the left plate plus. The oil between them stands higher by a further h, marked between a "
       "dashed line at the old level and the new surface; h is drawn far larger than it is. Horizontal arrows E of "
       "equal length cross the gap from the left plate to the right one, two above the surface of the oil and two "
       "below it, where the oil is marked P.")


def setup(c, top):
    c.view(-1.6, 1.6, -1.15, 1.95)
    outside = [(-DW, 0.0), (-XO, 0.0), (-XO, PB), (XO, PB), (XO, 0.0), (DW, 0.0), (DW, DB), (-DW, DB)]
    c.polygon(outside, fill=MATTER, color=None, layer=1)
    m = meniscus(top)
    col = np.vstack([[(-XI, 0.0)], m, [(XI, 0.0)]])
    c.polygon(col, fill=MATTER, color=None, layer=1)
    c.polygon([(-XI, 0.0), (XI, 0.0), (XI, DB), (-XI, DB)], fill=MATTER, color=None, layer=1)
    c.path(m, color="ink", width=style.CTRL)
    c.segment((-DW, 0.0), (-XO, 0.0), color="ink", width=style.CTRL)
    c.segment((XO, 0.0), (DW, 0.0), color="ink", width=style.CTRL)
    c.path([(-DW, DT), (-DW, DB), (DW, DB), (DW, DT)], color="ink", width=style.CURVE)
    for s in (-1, 1):
        c.polygon([(s * XI, PB), (s * XO, PB), (s * XO, PTOP), (s * XI, PTOP)], fill="white", color="ink",
                  width=style.VECTOR)


@figure("e4-03-rise", size=(FULL, 2.2), panels=2, alt=ALT)
def rise(a, b):
    # (a) no voltage
    setup(a, CAP)
    ph.dimension(a, (-XO, PTOP), (XO, PTOP), "2\\ \\mathrm{mm}", offset=0.42)
    a.caption = "no voltage"

    # (b) at 1 kV
    top = CAP + RISE
    setup(b, top)
    b.path([(-XO, PTOP), (-XO, 1.7), (-0.12, 1.7)], color="ink", width=style.VECTOR)
    b.path([(XO, PTOP), (XO, 1.7), (0.12, 1.7)], color="ink", width=style.VECTOR)
    ph.battery(b, (0.12, 1.7), (-0.12, 1.7), "1\\ \\mathrm{kV}", size=0.1, plate=0.13, side=-1)
    b.segment((-XI, CAP), (0.95, CAP), color="muted", width=style.CONSTR, dash="dashed")
    b.segment((XO, top), (0.95, top), color="muted", width=style.CONSTR, dash="dashed")
    b.arrow((0.85, CAP), (0.85, top), color="muted", width=style.CONSTR, both=True)
    b.label((0.85, CAP + RISE / 2), "h", pos="right", gap=2)
    for y in (1.15, 0.9, top - 0.22, -0.25):
        b.arrow((-XI + 0.05, y), (XI - 0.05, y), color="ink", width=style.VECTOR)
    b.label((0.0, 1.15), "\\mathbf{E}", pos="above", gap=1.5)
    b.label((0.0, -0.25), "\\mathbf{E}", pos="above", gap=1.5, halo=True)
    b.label((0.0, -0.55), "\\mathbf{P}", pos="center", halo=True)
    b.caption = "at $1\\ \\mathrm{kV}$"
