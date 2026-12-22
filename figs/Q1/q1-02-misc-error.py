"""Q1, Chapter 2, fig:fst-misc-error. The error of Newton's kinetic energy, (gamma - 1)/(beta^2/2) - 1, against v/c on
log axes, with the 1 percent level and four bodies: the Earth in its orbit, the electron of hydrogen (alpha c), the
electrons of a tube at 25 kV, and Bertozzi's electrons of 0.5 MeV.

The program checks the numbers of the alt text and of the text: the 1 percent level is reached at v/c = 0.115, and the
values at the five marks.
"""

import math

from _q1_01 import log_ticks
from _q1_02 import C, MEC2, gamma

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def err(b: float) -> float:
    """(gamma - 1)/(beta^2/2) - 1, with the series 3/4 b^2 + 5/8 b^4 where the subtraction loses digits."""
    if b < 1e-3:
        return 0.75 * b * b + 0.625 * b ** 4
    return (gamma(b) - 1) / (0.5 * b * b) - 1


def beta_of_k(k_mev: float) -> float:
    return math.sqrt(1 - 1 / (1 + k_mev / MEC2) ** 2)


lo, hi = 0.01, 0.5
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if err(mid) < 0.01 else (lo, mid)
B1 = lo
assert f"{B1:.3f}" == "0.115"

MARKS = [("Earth in its orbit", 29780 / C), ("electron of hydrogen", 1 / 137.035999177),
         ("tube, 25 kV", beta_of_k(0.025)), ("Bertozzi, 0.5 MeV", beta_of_k(0.5))]
assert [f"{err(b):.2g}" for _, b in MARKS] == ["7.4e-09", "4e-05", "0.074", "1.6"]

PLACE = {"Earth in its orbit": ((0.08, -0.04), "below right"), "electron of hydrogen": ((0.08, -0.04), "below right"),
         "tube, 25 kV": ((-0.08, 0.0), "left"),
         "Bertozzi, 0.5 MeV": ((-0.06, 0.04), "above left")}

ALT = ("A plot on log axes of the error of one half m v squared, the true kinetic energy over the value of Newton "
       "minus 1, from 10 to the minus 10 to above 1, against v over c from 10 to the minus 4 to 1. The curve is a "
       "straight line of slope 2 at low speed and turns up steeply near v over c equal to 1. A dashed horizontal "
       "line marks 1 percent and meets the curve at v over c equal to 0.115. Four points on the curve: the Earth "
       "in its orbit at 7.4 times 10 to the minus 9, the electron of hydrogen at 4 times 10 to the minus 5, a "
       "tube at 25 kV at 0.074, and Bertozzi's electrons of 0.5 MeV at 1.6.")


@figure("q1-02-misc-error", size=(WIDE, 2.6), alt=ALT)
def misc_error(c):
    g = ph.Frame(c, (-4, 0), (-10, 1), box=(0, 0, 5.0, 2.7))
    c.path([g(-4, -10), g(0, -10) + (0.25, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([g(-4, -10), g(-4, 1) + (0, 0.25)], color="ink", width=style.AXIS, arrow="->")
    log_ticks(c, g, -4, 0, -10, minor=False, labels={0: "1"})
    for k in range(-10, 1, 2):
        c.tick(g(-4, k), (1, 0))
        c.label(g(-4, k), "1" if k == 0 else f"10^{{{k}}}", pos="left", size="footnotesize", gap=2.6, tick=True)
    c.label(g(0, -10) + (0.25, 0), r"v/c", pos="right", gap=3)
    c.label(g(-4, 1) + (0, 0.25), r"K/(\tfrac{1}{2}mv^2) - 1", pos="right", gap=4)
    c.segment(g(-4, -2), g(0, -2), color="muted", width=style.CTRL, dash="dashed")
    c.text(g(-4, -2) + (0.05, 0.05), "1 percent", pos="above right", size="footnotesize", color="muted")
    top = 0.999
    while err(top) > 10:
        top -= 0.0005
    g.curve(lambda u: math.log10(err(10 ** u)), -4, math.log10(top), color="accent", n=400)
    for name, b in MARKS:
        u, v = math.log10(b), math.log10(err(b))
        g.point(u, v, color="ink", r=2.2)
        off, pos = PLACE[name]
        c.text(g(u, v) + off, name, pos=pos, size="footnotesize")
