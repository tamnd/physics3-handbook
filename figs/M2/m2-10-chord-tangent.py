"""M2, Chapter 10, fig:dsp-chord-tangent. The dispersion relation of the chain of beads, omega = 2 sqrt(kappa/m)
sin(k a/2) for 0 <= k <= pi/a, in units where a = 1 and sqrt(kappa/m) = 1. At k_0 a = 2.0 the chord from the
origin has the slope omega/k = v_p = 0.841 and the tangent has the slope d omega/dk = v_g = cos(1) = 0.540."""

import math

from phb.figlib import FULL, HALF, figure, style
from phb.figlib import physics as ph

K0 = 2.0
W0 = 2 * math.sin(K0 / 2)
VP, VG = W0 / K0, math.cos(K0 / 2)
assert f"{VP:.3f}" == "0.841" and f"{VG:.3f}" == "0.540"

ALT = ("A graph of the angular frequency omega against the wave number k for the chain of beads. The curve rises "
       "from the origin, bends over and is flat at k equal to pi over a. At one point on the curve, a straight chord "
       "from the origin has the slope of the phase velocity, and the tangent line has the smaller slope of the "
       "group velocity.")


@figure("m2-10-chord-tangent", size=(0.62 * FULL, 2.4), alt=ALT)
def chord_tangent(c):
    f = ph.Frame(c, (0, math.pi), (0, 2.45), box=(0, 0, 5.4, 3.6))
    f.axes("k", "\\omega", xticks=[K0, math.pi], xticklabels=["k_0", "\\pi/a"], yticks=[2],
           yticklabels=["2\\sqrt{\\kappa/m}"], grid=False, over=0.3)
    f.curve(lambda k: 2 * math.sin(k / 2), 0, math.pi, color="accent")
    c.path([f(0, 0), f(K0, W0)], color="ink", width=style.VECTOR)
    t0 = W0 - VG * K0
    c.path([f(0.35, t0 + VG * 0.35), f(math.pi, t0 + VG * math.pi)], color="ink", width=style.VECTOR,
           dash="dashed")
    c.path([f(K0, 0), f(K0, W0)], color="mutedtext", width=style.CONSTR, dash="dotted")
    c.path([f(0, 2), f(math.pi, 2)], color="mutedtext", width=style.CONSTR, dash="dotted")
    f.point(K0, W0, color="ink")
    c.label(f(1.0, W0 / 2), "\\text{chord: slope } v_\\mathrm{p}", pos="below right", gap=3)
    c.label(f(0.04, 1.58), "\\text{tangent: slope } v_\\mathrm{g}", pos="right", gap=2)
