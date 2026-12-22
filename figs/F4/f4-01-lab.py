"""F4, Chapter 1, fig:anf-lab. The sheet of lab:anf-graphite-potential and its simulated readings.

(a) The sheet from above, in cm: the shaded circle of radius 5.5 cm, the foil disc of radius a = 0.50 cm at the
centre (+) and the foil ring from b = 5.0 cm to 6.0 cm (-), and the twenty dots of step 3 at r = 1.0, 1.5, 2.0, 3.0
and 4.0 cm on the rays to the right, up, to the left and down. (b) The simulated readings READ of the table of the
lab (computed from the model stated there, not a measurement) against ln(r/1 cm) (dots), the least-squares line
(accent; A = 5.652(33) V, B = -3.114(37) V, scatter 0.082 V, asserted with ph.linear_fit, unweighted) and the line
through V_a = 7.84 V at ln 0.5 and V_b = 0.62 V at ln 5 (dashed; slope -3.1356 V, asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

RS = [1.0, 1.5, 2.0, 3.0, 4.0]
READ = [[5.74, 5.77, 5.62, 5.49], [4.48, 4.32, 4.27, 4.41], [3.62, 3.57, 3.42, 3.48], [2.28, 2.19, 2.16, 2.22],
        [1.39, 1.38, 1.28, 1.31]]
VA, VB, RA, RB = 7.84, 0.62, 0.50, 5.0
XS = [math.log(r) for r in RS for _ in range(4)]
YS = [v for row in READ for v in row]
FIT = ph.linear_fit(XS, YS)
SLOPE = -(VA - VB) / math.log(RB / RA)
assert round(FIT.intercept, 3) == 5.652 and round(FIT.slope, 3) == -3.114
assert round(FIT.intercept_err, 3) == 0.033 and round(FIT.slope_err, 3) == 0.037
assert round(math.sqrt(FIT.chi2 / FIT.dof), 3) == 0.082 and round(SLOPE, 4) == -3.1356
assert round(FIT(math.log(RA)), 3) == 7.811 and round(FIT(math.log(RB)), 3) == 0.640


def line_ab(x):
    return VA + SLOPE * (x - math.log(RA))


ALT = ("(a) A grey shaded circle seen from above, with a small foil disc marked plus at its centre and a foil ring "
       "marked minus round its edge. Twenty small dots lie on four rays from the centre, to the right, up, to the "
       "left and down, five on each ray between the disc and the ring. (b) A graph of the readings in volts against "
       "the logarithm of the radius: twenty dots in five columns fall from about 5.7 V to about 1.3 V along a "
       "straight coloured line; a dashed line through the two electrode readings almost covers it.")


def ring(r0, r1, n=145):
    t = np.linspace(0, 2 * math.pi, n)
    outer = np.stack([r1 * np.cos(t), r1 * np.sin(t)], 1)
    inner = np.stack([r0 * np.cos(t[::-1]), r0 * np.sin(t[::-1])], 1)
    return np.concatenate([outer, inner])


@figure("f4-01-lab", size=(FULL, 2.3), panels=2, ratios=(0.42, 0.58), share=False, alt=ALT)
def lab(a, b):
    a.view(-6.6, 6.6, -6.6, 6.6)
    t = np.linspace(0, 2 * math.pi, 181)
    a.region(np.stack([5.5 * np.cos(t), 5.5 * np.sin(t)], 1), color="muted", k=0.55)
    a.region(ring(RB, 6.0), color="white", k=0.0, edge=None)
    for r in (RB, 6.0):
        a.circle((0.0, 0.0), r, color="ink", width=style.VECTOR)
    a.region(np.stack([RA * np.cos(t), RA * np.sin(t)], 1), color="white", k=0.0, edge="ink")
    for r in RS:
        for k in range(4):
            a.point((r * math.cos(k * math.pi / 2), r * math.sin(k * math.pi / 2)), r=1.4)
    a.label((0.45, 0.45), "+", pos="above right")
    a.label((4.4, 4.4), "-", pos="above right")
    a.caption = "the sheet"

    f = ph.Frame(b, (-0.8, 1.8), (0, 8.5), box=(0, 0, 2.6, 1.8))
    f.axes("\\ln(r/1\\,\\mathrm{cm})", "V", "", "V", xticks=[-0.5, 0, 0.5, 1, 1.5], yticks=[0, 2, 4, 6, 8],
           grid=False)
    f.curve(FIT, math.log(RA), math.log(RB), color="accent")
    f.curve(line_ab, math.log(RA), math.log(RB), color="ink", dash="dashed", width=style.VECTOR)
    for x, y in zip(XS, YS):
        f.point(x, y, r=1.4)
    b.caption = "the readings"
