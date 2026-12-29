"""E3, Chapter 13, fig:lim-metal. A metal as a gas of free electrons, eq:lim-free with gamma = 0.01 omega_p.

Against w = omega/omega_p from 0 to 2 (free of _e3_13c):
(a) the index n (solid, the accent) and the extinction index kappa (dashed, ink), both cut at 3 (kappa passes 3
near w = 0.32; with the damping, n grows again as w goes to 0 and passes 3 near w = 0.06). A thin line marks n = 1.
Asserted: below omega_p, n < 0.06 from w = 0.3 to 0.95 while kappa > 0.3; above 1.1, kappa < 0.01 and n climbs to
0.866 at w = 2.
(b) the reflectance at normal incidence, refl of _e3_13. Asserted: R > 0.95 from w = 0.3 to 0.9, R = 0.17 at
w = 1.1 and R = 0.005 at w = 2, as the caption says.
In both panels a tinted band marks visible light, 400 to 700 nm, in sodium, whose lambda_p is 205 nm (lam_p of
_e3_13c, asserted): w = 205/700 to 205/400, that is 0.29 to 0.51.
"""

import numpy as np

from _e3_13 import W, refl
from _e3_13c import free, lam_p
from phb.figlib import FILL, figure, style
from phb.figlib import physics as ph

G = 0.01
WS = np.linspace(0.02, 2.0, 1981)
NS, KS = free(WS, G)
RS = refl(NS, KS)
LP_NA = lam_p(2.65e28)
VIS = (LP_NA / 700, LP_NA / 400)
assert round(LP_NA) == 205 and round(VIS[0], 2) == 0.29 and round(VIS[1], 2) == 0.51


def at(w):
    n, k = free(w, G)
    return float(n), float(k), float(refl(n, k))


_lo = (WS >= 0.3) & (WS <= 0.95)
assert float(NS[_lo].max()) < 0.06 and float(KS[_lo].min()) > 0.3
assert float(RS[(WS >= 0.3) & (WS <= 0.9)].min()) > 0.95
assert float(KS[WS >= 1.1].max()) < 0.01 and round(at(2.0)[0], 3) == 0.866
assert round(at(1.1)[2], 2) == 0.17 and round(at(2.0)[2], 3) == 0.005
assert 0.31 < float(WS[np.argmax(KS < 3)]) < 0.34 and 0.04 < float(WS[np.argmax(NS < 3)]) < 0.08
BOX = (0.0, 0.0, 4.4, 1.3)

ALT = ("Two graphs against the frequency over the plasma frequency, from 0 to 2, for a gas of free electrons. "
       "(a) Below the plasma frequency the index, solid, is almost zero, while the extinction index, dashed, is "
       "large and falls towards the plasma frequency. Above it the extinction index is almost zero and the index "
       "climbs towards 1, reaching 0.87 at twice the plasma frequency. (b) The reflectance at normal incidence is "
       "close to 1 below the plasma frequency, drops steeply just above it, to 0.17 at 1.1 times the plasma "
       "frequency, and is almost zero at twice it. A shaded band from 0.29 to 0.51 marks visible light in sodium.")


def band(c, f, y0, y1):
    c.polygon([f(VIS[0], y0), f(VIS[1], y0), f(VIS[1], y1), f(VIS[0], y1)], color=None, fill="accent!20",
              layer=FILL)


@figure("e3-13-metal", size=(W(0.85), 3.0), panels=2, cols=1, share=False, alt=ALT)
def metal(a, b):
    f = ph.Frame(a, (0, 2), (0, 3), box=BOX)
    band(a, f, 0, 3)
    f.axes(r"\omega/\omega_\mathrm{p}", "", xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 1, 2, 3], grid=False,
           over=(0.15, 0.1))
    a.segment(f(0, 1), f(2, 1), color="muted", width=style.CONSTR)
    keep = KS <= 3
    f.curve((WS[keep], KS[keep]), color="ink", width=style.VECTOR, dash="dashed")
    keep = NS <= 3
    f.curve((WS[keep], NS[keep]), color="accent", width=style.CURVE)
    a.label(f(0.8, 1.4), r"\kappa", pos="center")
    a.label(f(1.6, 0.55), "n", pos="center")
    g = ph.Frame(b, (0, 2), (0, 1), box=BOX)
    band(b, g, 0, 1)
    g.axes(r"\omega/\omega_\mathrm{p}", "", xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 0.5, 1], yticklabels=["0", "", "1"],
           grid=False, over=(0.15, 0.1))
    g.curve((WS, RS), color="accent", width=style.CURVE)
    b.label(g(0.75, 0.8), "R", pos="center")
    b.text(g(VIS[0], 0.25), "Na, visible", pos="right", gap=1)
