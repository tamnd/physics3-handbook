"""F4, Chapter 4, fig:dlt-dipole. The dipole as the derivative of a delta.

(a) Pairs q [delta_eps(x - d/2) - delta_eps(x + d/2)] with the fixed moment p = qd = 1, Gaussian pulses of the width
eps = 0.05, for d = 0.4, 0.2 and 0.1 (series1 to series3, with SERIES_DASH), and -p delta_eps' (ink), whose peak is
exp(-1/2)/(eps^2 sqrt(2 pi)) = 96.8 at x = eps (asserted). (b) The energy of a pair in the potential V0 sin(x/a),
U = 2 q V0 sin(d/(2a)), as a fraction of the point-dipole value p V0/a: sin(u/2)/(u/2) with u = d/a from 0 to 2
(series1), the dashed line 1, and the pair of ex:dlt-dipole at u = 0.2, where it is 0.998334 (asserted). In the
moving figure the slider sets d.
"""

import math

import numpy as np
from _f4_04 import pulse

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

EPS = 0.05
DS = (0.4, 0.2, 0.1)
X = np.linspace(-0.5, 0.5, 2001)
PAIRS = [(pulse(X - d / 2, EPS) - pulse(X + d / 2, EPS)) / d for d in DS]
LIMIT = X / EPS ** 2 * pulse(X, EPS)
PEAK = math.exp(-0.5) / (EPS ** 2 * math.sqrt(2 * math.pi))
assert round(PEAK, 1) == 96.8 and abs(float(LIMIT.max()) - PEAK) < 0.05
U = np.linspace(1e-6, 2.0, 801)
FRAC = np.sin(U / 2) / (U / 2)
assert round(math.sin(0.1) / 0.1, 6) == 0.998334

ALT = ("(a) Pairs of narrow spikes, one up at plus half the spacing and one down at minus half, for three spacings "
       "from 0.4 to 0.1. As the spacing shrinks the spikes move together and grow from 20 to 71, closing on the "
       "solid curve, a spike down just left of zero and a spike up just right of it, with peaks near 97. (b) A curve "
       "that starts at 1 when the spacing is zero and falls slowly to 0.84 at a spacing of twice a; a dot sits on it "
       "at 0.2, almost on the dashed line at 1.")


@figure("f4-04-dipole", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def dipole(a, b):
    f = ph.Frame(a, (-0.5, 0.5), (-110, 110), box=(0, 0, 2.3, 1.6))
    f.axes("x", "\\rho", xticks=[-0.4, -0.2, 0, 0.2, 0.4], xticklabels=["-0.4", "", "0", "", "0.4"],
           yticks=[-100, -50, 0, 50, 100], grid=False, xat=-110)
    a.path([f(-0.5, 0.0), f(0.5, 0.0)], color="muted", width=style.GRID)
    for i, r in enumerate(PAIRS):
        f.curve((X, r), color=f"series{i + 1}", width=style.VECTOR, dash=style.SERIES_DASH[i])
    f.curve((X, LIMIT), color="ink", width=style.CURVE)
    a.label(f(0.1, 96.8), "-p\\,\\delta_\\varepsilon'", pos="right", size="small")
    a.caption = "pairs with $p = qd = 1$"

    g = ph.Frame(b, (0, 2), (0.8, 1.02), box=(0, 0, 2.3, 1.6))
    g.axes("d/a", "U a/(p V_0)", xticks=[0, 0.5, 1, 1.5, 2], xticklabels=["0", "", "1", "", "2"],
           yticks=[0.8, 0.85, 0.9, 0.95, 1.0], yticklabels=["0.8", "", "0.9", "", "1"], grid=False, xat=0.8)
    b.path([g(0, 1.0), g(2, 1.0)], color="ink", width=style.CTRL, dash="dashed")
    g.curve((U, FRAC), color="series1", width=style.CURVE, dash=style.SERIES_DASH[0])
    g.point(0.2, math.sin(0.1) / 0.1, r=1.8, hollow=False, color="series1")
    b.caption = "the energy of the pair"
