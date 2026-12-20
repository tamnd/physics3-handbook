"""M2, Chapter 10, fig:dsp-water-tanh. The depth factor tanh(k h) of the water relation against k h, with its two
limits: tanh(k h) = k h for shallow water and tanh(k h) = 1 for deep water. At k h = 0.3, tanh(k h)/(k h) = 0.971; at
k h = pi (the depth is half a wavelength), tanh(k h) = 0.996."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert f"{math.tanh(0.3) / 0.3:.3f}" == "0.971" and f"{math.tanh(math.pi):.3f}" == "0.996"

ALT = ("The factor tanh of k h against k h from 0 to 4. Near the origin the curve lies on the straight line through "
       "the origin with slope 1: that is shallow water. It then bends over and comes close to the flat line at 1: "
       "that is deep water. At k h equal to pi, where the depth is half a wavelength, the factor is already 0.996.")


@figure("m2-10-water-tanh", size=(FULL, 2.3), alt=ALT, aspect="auto")
def tanhfig(c):
    f = ph.Frame(c, (0, 4.2), (0, 1.25), box=(0, 0, 8.0, 3.2))
    f.axes("k h", "", xticks=(0, 1, 2, math.pi, 4), xticklabels=("0", "1", "2", "\\pi", "4"),
           yticks=(0, 0.5, 1.0), over=0.3)
    f.curve(lambda x: x, 0, 1.25, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(lambda x: 1.0, 0.6, 4.2, color="ink", width=style.VECTOR, dash="dotted")
    f.curve(math.tanh, 0, 4.2)
    c.label(f(1.08, 1.08), "k h", pos="left", gap=4)
    c.label(f(4.2, math.tanh(4.2)), "\\tanh(k h)", pos="below left", color="accent", gap=5)
    c.label(f(0.35, 0.18), "\\text{shallow}", pos="right", gap=6)
    c.label(f(2.0, 1.0), "\\text{deep}", pos="above", gap=3)
    f.point(math.pi, math.tanh(math.pi), color="accent")
    c.path([f(math.pi, 0), f(math.pi, math.tanh(math.pi))], color="mutedtext", width=style.CONSTR, dash="dotted")
    c.label(f(math.pi, math.tanh(math.pi)), "h = \\lambda/2", pos="below right", gap=4)
