"""A1, Chapter 5, fig:spc-orders. The visible spectrum, 400 to 700 nm, in the orders m = 0 to 3 of a grating of 600
lines per millimetre, against the angle theta from the normal, from d sin(theta) = m lambda (eq:spc-grating), to
scale. Order 0 is a white bar at 0; the dashed marks are H-alpha (656.279 nm in air, kramida2026) in the first and
the second order. The shaded band is where the second and the third orders overlap.

The program checks the angles of the caption.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _a1_05 as s

D = 1e6 / 600                               # nm, the spacing of 600 lines per millimetre
HA = 656.279                                # nm, H-alpha in air


def theta(m: int, nm: float) -> float:
    """The angle of the order m of the wavelength nm, in degrees (90 where the order does not exist)."""
    return math.degrees(math.asin(min(1.0, m * nm / D)))


assert (round(theta(1, 400), 1), round(theta(1, 700), 1)) == (13.9, 24.8)
assert (round(theta(2, 400), 1), round(theta(2, 700), 1)) == (28.7, 57.1)
assert round(theta(3, 400), 1) == 46.1 and round(D / 3) == 556
assert (round(theta(1, HA), 1), round(theta(2, HA), 1)) == (23.2, 52.0)

ROWS = {0: 3.75, 1: 2.75, 2: 1.75, 3: 0.75}  # the middle height of the strip of each order
HW = 0.3                                    # half the height of a strip
XR, YR = (0.0, 90.0), (0.0, 4.3)

ALT = ("Four horizontal strips, one under the other, for the orders 0 to 3 of a grating of 600 lines per millimetre, "
       "against the angle from the normal from 0 to 90 degrees. Order 0 is a short white bar at 0 degrees. Order 1 is "
       "a narrow rainbow from violet at 13.9 degrees to red at 24.8 degrees. Order 2 is wider, from 28.7 to 57.1 "
       "degrees. Order 3 starts in the violet at 46.1 degrees and reaches only green, 556 nanometres, at 90 degrees. "
       "A shaded band marks where orders 2 and 3 overlap. Dashed marks show H-alpha at 23.2 and 52.0 degrees.")


def strip(c, f, m: int):
    """The visible spectrum in the order m, drawn in thin slices of 0.5 nm."""
    y = ROWS[m]
    hi = min(700.0, D / m)
    nm = 400.0
    while nm < hi:
        b = min(nm + 0.5, hi)
        e = theta(m, min(b + 0.3, hi))      # a slight overlap of the slices hides the seams
        c.polygon([f(theta(m, nm), y - HW), f(e, y - HW), f(e, y + HW), f(theta(m, nm), y + HW)],
                  fill=s.spectrum_colour(0.5 * (nm + b)), color=None)
        nm = b
    c.polygon([f(theta(m, 400), y - HW), f(theta(m, hi), y - HW), f(theta(m, hi), y + HW),
               f(theta(m, 400), y + HW)], color="ink", width=style.CONSTR)


@figure("a1-05-orders", size=(FULL, 2.3), aspect="auto", alt=ALT)
def orders(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 9.0, 2.6))
    c.polygon([f(theta(3, 400), 0.25), f(theta(2, 700), 0.25), f(theta(2, 700), 2.25), f(theta(3, 400), 2.25)],
              fill="ink!8", color=None)
    c.text(f(theta(2, 700), 1.25), "overlap", pos="right", gap=3, size="footnotesize", color="muted")
    y0 = ROWS[0]
    c.polygon([f(0, y0 - HW), f(0.9, y0 - HW), f(0.9, y0 + HW), f(0, y0 + HW)], fill="white", color="ink",
              width=style.CONSTR)
    c.text(f(1.6, y0), "white", pos="right", gap=2, size="footnotesize")
    for m in (1, 2, 3):
        strip(c, f, m)
    for m in ROWS:
        c.label(f(0, ROWS[m]), rf"m = {m}", pos="left", gap=6, size="footnotesize")
    for m in (1, 2):
        x = theta(m, HA)
        y = ROWS[m]
        c.path([f(x, y - HW - 0.15), f(x, y + HW + 0.15)], color="ink", width=style.CTRL, dash="dashed")
        c.label(f(x, y + HW + 0.15), r"\mathrm{H}\alpha", pos="above", gap=1, size="footnotesize")
    c.label(f(90, ROWS[3]), r"556\ \mathrm{nm}", pos="right", gap=3, size="footnotesize")
    c.path([f(0, 0), f(90, 0)], color="ink", width=style.AXIS)
    for t in range(0, 91, 10):
        c.tick(f(t, 0), (0, 1))
        c.label(f(t, 0), rf"{t}^\circ", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(f(90, 0), r"\theta", pos="right", gap=4)
