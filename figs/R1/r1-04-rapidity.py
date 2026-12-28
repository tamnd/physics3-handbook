"""R1, Chapter 4, fig:lrt-rapidity and the moving figure lrt-rapidity. Rapidity and speed (eq:lrt-rapidity).

(a) The rapidity phi = artanh(beta) against beta, with the line phi = beta dashed and the line beta = 1 dashed. Dots
at beta = 0.5, 0.9 and 0.99, where phi = 0.549, 1.472 and 2.647.
(b) The speed after N boosts of 0.5c each, tanh(N phi_1) with phi_1 = 0.5493, for N = 0 to 6, against the Galilean
sum 0.5 N (dashed, drawn up to N = 4). The rapidities add (eq:lrt-rapidity-sum); the speed after three boosts is
0.929 (ex:lrt-three-boosts).
"""

import math

from _r1_04b import PHI_HALF, rapidity

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DOTS = (0.5, 0.9, 0.99)
NS = list(range(7))
SPEEDS = [math.tanh(n * PHI_HALF) for n in NS]
assert [f"{rapidity(b):.3f}" for b in DOTS] == ["0.549", "1.472", "2.647"]
assert f"{SPEEDS[2]:.3f}" == "0.800" and f"{SPEEDS[3]:.3f}" == "0.929" and SPEEDS[6] < 1

ALT = ("Two graphs side by side. The first shows the rapidity phi against the speed beta from 0 to 1. Near 0 the "
       "curve follows the dashed line phi equal to beta; then it bends up and grows without limit toward a dashed "
       "vertical line at beta equal to 1. Dots mark phi 0.549 at beta 0.5, 1.472 at 0.9 and 2.647 at 0.99. The "
       "second graph shows the speed after N boosts of 0.5 c each, for N from 0 to 6. The dots rise to 0.5, 0.8, "
       "0.929 and on, closer and closer to the dashed line of the speed of light, which they never reach. The "
       "Galilean sum, a dashed straight line, reaches c after two boosts and 2 c after four.")


@figure("r1-04-rapidity", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def rapidity_fig(a, b):
    f = ph.Frame(a, (0, 1), (0, 3), box=(0, 0, 2.2, 1.8))
    f.axes(r"\beta", r"\phi", xticks=[0, 0.25, 0.5, 0.75, 1.0], yticks=[0, 1, 2, 3])
    a.path([f(1.0, 0.0), f(1.0, 3.0)], color="muted", width=style.CONSTR, dash="dashed")
    a.path([f(0.0, 0.0), f(1.0, 1.0)], color="muted", width=style.CONSTR, dash="dashed")
    f.curve(rapidity, 0, 0.9951, color="accent", n=300)
    for beta in DOTS:
        f.point(beta, rapidity(beta), color="accent", r=2.2)
        side = "above left" if beta < 0.6 else "left"
        a.label(f(beta, rapidity(beta)), f"{rapidity(beta):.3f}", pos=side, gap=4)
    a.label(f(0.85, 0.85), r"\phi = \beta", pos="below right", color="muted", gap=2)
    a.caption = "rapidity and speed"
    g = ph.Frame(b, (0, 6.4), (0, 2), box=(0, 0, 2.2, 1.8))
    g.axes(r"N", r"\beta", xticks=list(NS), yticks=[0, 0.5, 1.0, 1.5, 2.0])
    b.path([g(0, 1), g(6.4, 1)], color="muted", width=style.CONSTR, dash="dashed")
    g.curve(lambda n: 0.5 * n, 0, 4, color="ink", width=style.CURVE, dash="dashed")
    g.curve(lambda n: math.tanh(n * PHI_HALF), 0, 6.2, color="accent", width=style.CONSTR, n=200)
    for n, s in zip(NS, SPEEDS):
        g.point(n, s, color="accent", r=2.2)
    b.label(g(2, SPEEDS[2]), "0.8", pos="below right", gap=3)
    b.label(g(3, SPEEDS[3]), "0.929", pos="below right", gap=3)
    b.text(g(3, 1.5), "Galilean", pos="left", gap=6)
    b.caption = "boosts of $0.5c$ in a row"
