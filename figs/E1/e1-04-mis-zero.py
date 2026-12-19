"""E1, Chapter 4, fig:pot-mis-zero. Zero potential does not mean zero field, and zero field does not mean zero
potential.

Two point charges a distance d apart on the x axis, at x = -d/2 and x = +d/2, with the origin midway. Units: d = 1,
V in kq/d and E_x in kq/d^2. (a) A dipole, +q and -q: V = 1/|x + 1/2| - 1/|x - 1/2| is 0 at the middle, where
E_x = 8. (b) Two equal charges +q: V = 1/|x + 1/2| + 1/|x - 1/2| is 4 at the middle, where E_x = 0. The curves are
drawn between the charges and cut where they leave the range of the plot.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

YR = 16.0


def v(x, s):
    return 1 / abs(x + 0.5) + s / abs(x - 0.5)


def ex(x, s):
    return np.sign(x + 0.5) / (x + 0.5) ** 2 + s * np.sign(x - 0.5) / (x - 0.5) ** 2


assert v(0, -1) == 0 and ex(0, -1) == 8 and v(0, 1) == 4 and ex(0, 1) == 0

ALT = ("Two graphs along the line through two point charges, between the charges. In the first, a positive and a "
       "negative charge: the potential falls from high positive values near the positive charge through zero at the "
       "middle to large negative values, while the field stays positive and is 8 units at the middle, where the "
       "potential is zero. In the second, two equal positive charges: the potential is a U shape with its lowest "
       "value, 4 units, at the middle, while the field falls through zero at the middle.")


def panel(c, s, cap):
    g = ph.Frame(c, (-0.6, 0.6), (-YR, YR), box=(0, 0, 2.6, 2.3))
    g.axes("x", "", "d", "", xticks=[-0.5, -0.25, 0, 0.25, 0.5], yticks=[-16, -8, 0, 8, 16], xat=-YR,
           xticklabels=["-0.5", "", "0", "", "0.5"])
    c.path([g(-0.6, 0), g(0.6, 0)], color="muted", width=style.CONSTR)
    xs = np.linspace(-0.47, 0.47, 400)
    for fn, col, dash in ((v, "accent", "solid"), (ex, "ink", "dashed")):
        ys = np.array([fn(x, s) for x in xs])
        keep = np.abs(ys) <= YR
        g.curve((xs[keep], ys[keep]), color=col, dash=dash)
    ph.charge(c, g(-0.5, 0), 1.0, r=0.12)
    ph.charge(c, g(0.5, 0), float(s), r=0.12)
    g.point(0, v(0, s), color="accent")
    g.point(0, ex(0, s), color="ink")
    c.label(g(0, v(0, s)), rf"V = {v(0, s):g}", pos="above right" if s < 0 else "above", color="accent",
            size="footnotesize", halo=True)
    c.label(g(0, ex(0, s)), rf"E_x = {ex(0, s):g}", pos="below" if s < 0 else "below left",
            size="footnotesize", halo=True)
    c.caption = cap


@figure("e1-04-mis-zero", size=(FULL, 2.7), panels=2, share=False, alt=ALT)
def mis_zero(a, b):
    panel(a, -1, r"$+q$ and $-q$: $V = 0$, $E \ne 0$")
    panel(b, 1, r"$+q$ and $+q$: $E = 0$, $V \ne 0$")
