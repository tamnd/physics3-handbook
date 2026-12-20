"""M2, Chapter 10, fig:dsp-chain-velocities. The chain of beads, omega = 2 sqrt(kappa/m) |sin(k a/2)|.
(a) omega against k from -pi/a to pi/a, with the straight line omega = a sqrt(kappa/m) |k| of long waves (dotted).
(b) v_p = omega/k and v_g = d omega/dk in units of the long-wave speed a sqrt(kappa/m), for 0 < k <= pi/a:
v_p/(a sqrt(kappa/m)) = sin(k a/2)/(k a/2) falls to 2/pi = 0.637, v_g/(a sqrt(kappa/m)) = cos(k a/2) falls to 0."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PI = math.pi
assert f"{2 / PI:.3f}" == "0.637"

ALT = ("Left: the angular frequency of the chain of beads against the wave number, from minus pi over a to pi over "
       "a. The curve is an arch of a sine, the same on both sides, and it follows two dotted straight lines near k "
       "equal to zero. Right: the phase velocity and the group velocity against the wave number, as fractions of "
       "the speed of long waves. Both start at 1. The phase velocity falls to 0.64 at pi over a; the group velocity "
       "falls to zero there.")


@figure("m2-10-chain-velocities", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def chain_velocities(a, b):
    f = ph.Frame(a, (-PI, PI), (0, 2.5), box=(0, 0, 5.2, 3.4))
    f.axes("k", "\\omega", xticks=[-PI, 0, PI], xticklabels=["-\\pi/a", "0", "\\pi/a"], yticks=[2],
           yticklabels=["2\\sqrt{\\kappa/m}"], grid=False, yat=0, over=0.3)
    f.curve(lambda k: 2 * abs(math.sin(k / 2)), -PI, PI, color="accent")
    f.curve(lambda k: abs(k), -2.3, 2.3, color="ink", width=style.CTRL, dash="dotted")
    a.path([f(-PI, 2), f(PI, 2)], color="mutedtext", width=style.CONSTR, dash="dotted")
    a.label(f(2.3, 2.3), "\\omega = a\\sqrt{\\kappa/m}\\,|k|", pos="above", gap=2)
    a.caption = "the dispersion relation"
    g = ph.Frame(b, (0, PI), (0, 1.2), box=(0, 0, 5.2, 3.4))
    g.axes("k", "v/(a\\sqrt{\\kappa/m})", xticks=[0, PI / 2, PI], xticklabels=["0", "\\pi/(2a)", "\\pi/a"],
           yticks=[0, 0.5, 1], grid=True, over=0.3)
    g.curve(lambda k: math.sin(k / 2) / (k / 2) if k > 1e-9 else 1.0, 0, PI, color="accent")
    g.curve(lambda k: math.cos(k / 2), 0, PI, color="ink", width=style.VECTOR, dash="dashed")
    b.label(g(2.0, math.sin(1.0)), "v_\\mathrm{p}", pos="above right", color="accent", gap=2)
    b.label(g(2.0, math.cos(1.0)), "v_\\mathrm{g}", pos="below left", color="ink", gap=3)
    g.point(PI, 0, color="ink")
    g.point(PI, 2 / PI, color="accent")
    b.caption = "phase and group velocity"
