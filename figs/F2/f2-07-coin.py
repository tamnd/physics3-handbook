"""F2, Chapter 7, fig:cov-coin. The density of one coin, rho = 4 m / (pi D^2 H), in ex:cov-coin (_f2_07).

(a) The coin as a short cylinder seen a little from above, with its mass m written on its face, its diameter D and its
thickness H marked by dimension lines; one caliper reads both lengths, which the label says. (b) The four terms of
u_r^2(rho) in percent squared as horizontal bars: m 0.010, D 0.013, H 0.373 and the cross term of D and H 0.129. The
asserts check the numbers of the caption.
"""

import math

import numpy as np

from _f2_07 import TERMS_C, UR_RHO, UR_RHO_IND

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ROWS = ((r"m", TERMS_C["m"]), ("D", TERMS_C["D"]), ("H", TERMS_C["H"]), (r"D,\,H", TERMS_C["DH"]))
VALS = [f"{1e4 * v:.3f}" for _, v in ROWS]
assert VALS == ["0.010", "0.013", "0.373", "0.129"]
assert (f"{100 * UR_RHO_IND:.3f}", f"{100 * UR_RHO:.3f}") == ("0.629", "0.724")

ALT = ("Two panels. (a) A short cylinder, a coin seen a little from above, with m written on its top face. A dimension "
       "line above the coin, as wide as its face, is labelled D, and a dimension line beside its edge is labelled H. Below, the words "
       "one caliper for D and H. (b) Four horizontal bars of the terms of u_r squared of rho, in percent squared, "
       "on an axis from 0 to 0.4: m, 0.010; D, 0.013; H, 0.373; and, shaded differently, the cross term D, H, "
       "0.129.")


def coin(c):
    r, e, h = 1.2, 0.35, 0.3                     # radius, half-height of the ellipse of the face, thickness
    t = np.linspace(0, 2 * math.pi, 145)
    top = np.stack([r * np.cos(t), h + e * np.sin(t)], axis=1)
    lo = np.linspace(math.pi, 2 * math.pi, 73)
    side = np.concatenate([np.stack([r * np.cos(lo), e * np.sin(lo)], axis=1),
                           np.stack([r * np.cos(lo[::-1]), h + e * np.sin(lo[::-1])], axis=1)])
    c.polygon(side, color="ink", width=style.VECTOR, fill="muted")
    c.polygon(top, color="ink", width=style.VECTOR, fill="light")
    c.label((0, h + 0.12), "m", pos="center", gap=0)
    ph.dimension(c, (-r, h + e), (r, h + e), "D", offset=0.35, color="accent")
    ph.dimension(c, (r, 0), (r, h), "H", offset=-0.35, color="accent")
    c.label((0, -e - 0.2), r"\text{one caliper for } D \text{ and } H", pos="below", gap=0, color="accent")


def terms(c):
    xmax = 0.4
    f = ph.Frame(c, (0, xmax), (0, 4.2), box=(0, 0, 2.2, 2.0))
    f.axes(r"u_\mathrm{r}^2", "", r"\%^2", "", xticks=(0, 0.1, 0.2, 0.3, 0.4), yticks=[],
           grid=False, over=(0.1, 0.0))
    for i, ((lab, v), txt) in enumerate(zip(ROWS, VALS, strict=True)):
        y = 3.6 - i
        cov = i == 3
        col = "accent" if cov else "muted"
        x = 1e4 * v
        f_pts = [f(0, y - 0.3), f(x, y - 0.3), f(x, y + 0.3), f(0, y + 0.3)]
        c.polygon(f_pts, color=col, width=style.CTRL, fill=col if cov else "light")
        c.label(f(0, y), lab, pos="left", gap=4)
        c.label(f(x, y), txt, pos="right", gap=3, size="footnotesize")


@figure("f2-07-coin", size=(FULL, 2.4), panels=2, share=False, ratios=(1, 1.35), alt=ALT)
def coin_density(a, b):
    coin(a)
    terms(b)
