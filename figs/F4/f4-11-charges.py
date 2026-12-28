"""F4, Chapter 11, fig:grn-charges. The potential of a charged rod as a sum of point charges.

A rod 10 cm long with 1.0 nC spread evenly, P 5 cm from its middle. k = 8.988e9 N m^2/C^2. (a) The rod cut into five
pieces of 0.2 nC at x = -4, -2, 0, 2, 4 cm, with thin lines from each to P. (b) The potential along the line through
P parallel to the rod, from -15 cm to 15 cm: the integral k lambda [asinh((x + 5)/5) - asinh((x - 5)/5)] (accent),
158.4 V at P, and the five pieces at every 2.5 cm (dots), 158.9 V at P; ten pieces give 158.5 V, the error a
quarter as large (asserted).
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

KC, Q, ROD, H = 8.988e9, 1.0e-9, 0.10, 0.05
XS = np.linspace(-0.15, 0.15, 301)


def rod(x):
    lam = Q / ROD
    return KC * lam * (np.arcsinh((x + ROD / 2) / H) - np.arcsinh((x - ROD / 2) / H))


def pieces(x, n):
    xs = (np.arange(n) + 0.5) * ROD / n - ROD / 2
    x = np.asarray(x, float).reshape(-1, 1)
    v = (KC * Q / n / np.hypot(x - xs[None, :], H)).sum(axis=1)
    return v if v.size > 1 else float(v[0])


assert round(float(rod(0.0)), 1) == 158.4 and round(pieces(0.0, 5), 1) == 158.9
assert round(pieces(0.0, 10), 1) == 158.5
assert abs((pieces(0.0, 10) - float(rod(0.0))) / (pieces(0.0, 5) - float(rod(0.0))) - 0.25) < 0.01

ALT = ("(a) A rod 10 centimetres long drawn as five charges of 0.2 nanocoulomb in a row, and a point P 5 centimetres "
       "above the middle, with a thin line from each charge to P. (b) The potential along a line through P parallel "
       "to the rod: a highlighted hump, highest at 158 volts above the middle of the rod, and dots for the five "
       "point charges, which sit on the hump.")


@figure("f4-11-charges", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def charges(a, b):
    p = np.array([0.0, 5.0])
    a.path([(-5, 0), (5, 0)], color="muted", width=style.CONSTR)
    for i in range(5):
        x = -4 + 2 * i
        a.path([(x, 0), p], color="muted", width=style.CONSTR)
        ph.charge(a, (x, 0), 1, r=0.45)
    a.point(p, "P", pos="above", color="ink", r=2.0)
    a.label((4, 0), "0.2\\,\\mathrm{nC}", pos="below", size="small", gap=10)
    ph.dimension(a, (-5, -2.0), (5, -2.0), "10\\,\\mathrm{cm}")
    ph.dimension(a, (6.2, 0), (6.2, 5), "5\\,\\mathrm{cm}")
    a.caption = "five pieces"

    f = ph.Frame(b, (-15, 15), (0, 180), box=(0, 0, 2.4, 1.6))
    f.axes("x", "\\phi", "cm", "V", xticks=[-10, 0, 10], yticks=[0, 50, 100, 150], grid=False, yat=-15)
    f.curve((100 * XS, rod(XS)), color="accent")
    xd = np.arange(-15, 15.01, 2.5)
    for x, v in zip(xd, pieces(xd / 100, 5)):
        f.point(x, float(v), color="ink", r=1.6)
    b.label(f(0, float(rod(0.0))), "158.4\\,\\mathrm{V}", pos="above", size="small", gap=5)
    b.caption = "the potential along the line"
