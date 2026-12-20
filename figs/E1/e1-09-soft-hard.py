"""E1, Chapter 9, fig:mmt-soft-hard. Model loops of mu_0 M against H for a soft and a hard material; they are models,
not measurements. Each branch is mu_0 M = J_s tanh((H +- H_c)/w). The hard material is a model of NdFeB: J_s = 1.3 T
and H_c = 1e6 A/m [coey2010], with w = H_c/8, a square loop. The soft material is a model of soft iron: J_s = 1.6 T and
H_c = 100 A/m, with w = H_c/2. The ratio of the coercivities is 1e4 (assert). (a) Both loops for H from -2e6 to
2e6 A/m. (b) The soft loop for H from -2000 to 2000 A/m, a range a thousand times smaller (assert)."""

import numpy as np
from _e1_03 import Frame

from phb.figlib import FULL, figure, style

HARD = dict(js=1.3, hc=1.0e6, w=1.0e6 / 8)
SOFT = dict(js=1.6, hc=100.0, w=100.0 / 2)
RA, RB = 2.0e6, 2.0e3
assert HARD["hc"] / SOFT["hc"] == 1.0e4
assert RA / RB == 1.0e3


def branch(h, m, s):
    return m["js"] * np.tanh((h + s * m["hc"]) / m["w"])


ALT = ("(a) Two loops of mu 0 M against H, with H from minus 2 to plus 2 million amperes per metre. The hard loop "
       "is almost a rectangle that crosses the H axis at plus and minus one million. The soft loop looks like a "
       "vertical step at H = 0. (b) The soft loop on its own, with H from minus 2000 to plus 2000 amperes per metre: a "
       "narrow loop that crosses the H axis at plus and minus 100.")


def loop(f, m, hr, scale, color, width=style.CURVE):
    h = np.linspace(-hr, hr, 801)
    for s in (1, -1):
        f.curve(h / scale, branch(h, m, s), color=color, width=width)


@figure("e1-09-soft-hard", size=(FULL, 2.4), panels=2, alt=ALT)
def soft_hard(a, b):
    f = Frame(a, (-2, 2), (-2, 2), (0, 0, 2.6, 1.7))
    f.axes(r"H\ (10^{6}\,\mathrm{A/m})", r"\mu_0 M\ (\mathrm{T})", xticks=(-2, -1, 0, 1, 2),
           yticks=(-2, -1, 0, 1, 2), nd=0, xaxis_at=0)
    loop(f, HARD, RA, 1e6, "accent")
    loop(f, SOFT, RA, 1e6, "ink", width=style.CTRL)
    a.text(f(-1.0, 1.55), "hard", pos="above", color="accent")
    a.text(f(1.0, 1.62), "soft", pos="above")
    a.caption = "both loops"

    g = Frame(b, (-2, 2), (-2, 2), (0, 0, 2.6, 1.7))
    g.axes(r"H\ (10^{3}\,\mathrm{A/m})", r"\mu_0 M\ (\mathrm{T})", xticks=(-2, -1, 0, 1, 2),
           yticks=(-2, -1, 0, 1, 2), nd=0, xaxis_at=0)
    loop(g, SOFT, RB, 1e3, "ink", width=style.CURVE)
    b.text(g(1.0, 1.62), "soft", pos="above")
    b.caption = "the soft loop, stretched"
