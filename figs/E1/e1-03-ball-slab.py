"""E1, Chapter 3, fig:gau-ball-slab. Two more fields from Gauss's law. (a) A ball of radius R and charge Q with a
density that grows in proportion to the distance from the centre, rho = rho_0 r/R: the charge inside radius r is
Q (r/R)^4, so E = kQr^2/R^4 inside and kQ/r^2 outside (the enclosed charge is checked by a numerical integral,
assert); the uniform ball is drawn dashed for comparison. (b) A slab of thickness d with uniform density rho: a
pillbox centred on the middle plane gives E = rho z/eps0 inside and rho d/(2 eps0) outside, pointing away from the
slab, in units of rho d/(2 eps0)."""

import numpy as np
from _e1_03 import Frame

from phb.figlib import FULL, figure, style


def qin(x, n=4000):
    """The charge inside radius x (in units of R) for rho = r, divided by the total, from a sum over thin shells."""
    s = (np.arange(n) + 0.5) / n
    w = s**3 / n  # rho 4 pi r^2 dr with rho = r, up to a constant
    return w[s < x].sum() / w.sum()


assert all(abs(qin(x) - x**4) < 1e-3 for x in (0.3, 0.6, 0.9))
XS = np.linspace(0, 3, 400)
RHO_R = np.where(XS < 1, XS**2, 1 / np.maximum(XS, 1e-9) ** 2)
UNI = np.where(XS < 1, XS, 1 / np.maximum(XS, 1e-9) ** 2)
ZS = np.linspace(-1.5, 1.5, 301)
SLAB = np.clip(2 * ZS, -1, 1)

ALT = ("(a) A graph of the field against r over R for a ball whose charge density grows with the distance from the "
       "centre: the field grows as r squared inside, more slowly than the straight line of a uniform ball near the "
       "centre, and both meet the same one over r squared curve outside. (b) A graph of the field of a thick slab "
       "against the height over the thickness: it grows in a straight line across the slab from minus one to one "
       "and is constant outside, pointing away from the slab on both sides.")


@figure("e1-03-ball-slab", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def ballslab(a, b):
    f = Frame(a, (0, 3), (0, 1.15), (0, 0, 3.0, 2.3))
    f.axes(r"r/R", r"E/(kQ/R^2)", xticks=(0, 1, 2, 3), yticks=(0, 0.5, 1))
    f.curve(XS, UNI, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(XS, RHO_R, color="accent")
    a.label(f(0.62, 0.62**2), r"\rho \propto r", pos="below right", color="accent", halo=True)
    a.text(f(0.86, 0.92), "uniform", pos="left", color="ink")   # left of the dashed line
    a.caption = r"a ball with $\rho \propto r$"

    g = Frame(b, (-1.5, 1.5), (-1.2, 1.2), (0, 0, 3.0, 2.3))
    g.axes(r"z/d", r"E_z/(\rho d/2\varepsilon_0)", xticks=(-1, -0.5, 0.5, 1), yticks=(-1, 0, 1),
           xaxis_at=0)
    b.path([g(-0.5, -1.2), g(0.5, -1.2), g(0.5, 1.2), g(-0.5, 1.2)], color=None, closed=True,
           fill="accent!12", layer=0)
    g.curve(ZS, SLAB, color="accent")
    b.text(g(0, -1.2), "slab", pos="below", color="mutedtext")
    b.caption = "a thick slab"
