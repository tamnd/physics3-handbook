"""F4, Chapter 13, fig:var-chain. The chain of ex:var-chain to scale, with a parabola of the same length.

A chain 2.0 m long between nails 1.5 m apart at the same height, drawn in metres. The catenary
z = a cosh(x/a) - a cosh(0.75/a) with a = 0.555 m (from sinh u = 4u/3, u = 1.3512) sags 0.589 m and leaves the
nails at 61.0 degrees below the level. The parabola z = k x^2 - k 0.75^2 with k = 1.066 per metre, of the same
length 2.0 m, sags 0.600 m (dashed). The two differ by at most 1.6 cm, at 0.57 m from the middle.
"""

import math

import numpy as np
from _f4_13 import A_CHAIN, K_CHAIN

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

S = 0.75
SAG = A_CHAIN * (math.cosh(S / A_CHAIN) - 1)
SAG_P = K_CHAIN * S * S
assert round(A_CHAIN, 3) == 0.555 and round(SAG, 3) == 0.589 and round(SAG_P, 3) == 0.600
assert round(math.degrees(math.atan(math.sinh(S / A_CHAIN))), 1) == 61.0
xs = np.linspace(-S, S, 400)
ZC = A_CHAIN * (np.cosh(xs / A_CHAIN) - math.cosh(S / A_CHAIN))
ZP = K_CHAIN * (xs * xs - S * S)
assert float(np.max(np.abs(ZC - ZP))) < 0.017
assert abs(float(np.sum(np.hypot(np.diff(xs), np.diff(ZC)))) - 2.0) < 1e-4

ALT = ("Two nails 1.5 metres apart at the same height, and a chain 2.0 metres long hanging between them in a deep "
       "U, the catenary, which sags 0.589 metres below the nails. A dashed parabola of the same length lies almost "
       "on top of it and sags 0.600 metres, a centimetre more.")


@figure("f4-13-chain", size=(WIDE, 2.3), alt=ALT)
def chain(c):
    c.path(np.stack([xs, ZP], axis=1), color="ink", width=style.VECTOR, dash="dashed")
    c.path(np.stack([xs, ZC], axis=1), color="accent", width=style.CURVE)
    c.path([(-S, 0), (S, 0)], color="muted", width=style.CONSTR, dash="dashed")
    for x in (-S, S):
        c.point((x, 0), r=2.8)
    ph.dimension(c, (-S, 0), (S, 0), "1.5\\,\\mathrm{m}", offset=0.2)
    ph.dimension(c, (0, 0), (0, -SAG), f"{SAG:.3f}\\,\\mathrm{{m}}", offset=0.0)
