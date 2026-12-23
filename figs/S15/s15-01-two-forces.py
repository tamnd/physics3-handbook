"""S15, Chapter 1, fig:fan-two-forces (ex:fan-two-forces). (a) A box on a floor seen from above, with two ropes tied
to one hook at its front right corner: the pull F_1 = 50 N along the positive x axis and the pull F_2 = 30 N at
120 degrees from it, drawn from the hook along the ropes, with the 120 degree arc and a small pair of axes.
(b) The same pulls to scale, head to tail: F_1 from a start point, then F_2 from its tip. The components of F_2 are
dashed, first 26.0 N up from the tip of F_1, then 15.0 N back along x, and they end at the tip of F_2. The net force
F_net = 43.6 N runs from the start to the tip of F_2 (TWO_* of _s15_01a.py).
"""

import numpy as np

from _s15_01a import TWO, TWO_C, dashed, unit

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 0.028                      # units of the drawing for each newton

ALT = ("Two panels. (a) A square box seen from above. Two ropes are tied to a hook at its right corner on the top "
       "side. One rope runs straight to the right, and an arrow along it is marked F 1. The other rope runs up and "
       "to the left, and an arrow along it is marked F 2. An arc between the two arrows is marked 120 degrees. A "
       "small pair of axes, x to the right and y up, stands below the box. (b) Arrows drawn head to tail. F 1 "
       "points to the right. From its tip, F 2 points up and to the left. From the same tip, a dashed arrow goes "
       "straight up, marked 26.0 N, and from its top a dashed arrow goes to the left, marked minus 15.0 N, to the "
       "tip of F 2. A third solid arrow, marked F net equals 43.6 N, goes from the start of F 1 to the tip of F 2.")


@figure("s15-01-two-forces", size=(5.2, 2.0), panels=2, ratios=(1.0, 1.15), share=False, alt=ALT)
def two_forces(a, b):
    a.caption = "seen from above"
    b.caption = "head to tail"
    w = 0.9
    a.path([(-w, -w / 2), (0.0, -w / 2), (0.0, w / 2), (-w, w / 2)], color="ink", width=style.VECTOR, closed=True,
           fill="muted!25")
    hook = np.array([0.0, w / 2])
    v1, v2 = K * TWO[0][0] * unit(TWO[0][1]), K * TWO[1][0] * unit(TWO[1][1])
    for v in (v1, v2):
        e = v / np.linalg.norm(v)
        ph.rope(a, [tuple(hook), tuple(hook + v + 0.35 * e)])
    t1 = ph.force(a, hook, v1, kind="tension")
    t2 = ph.force(a, hook, v2, kind="tension")
    a.label(tuple(t1), "F_1", pos="below", gap=4, color="series4")
    a.label(tuple(t2), "F_2", pos="left", gap=5, color="series4")
    a.angle(tuple(hook), tuple(t1), tuple(t2), r"120^\circ", r=14)
    a.point(tuple(hook))
    ph.coord_axes(a, (0.25, -0.5), length=0.35)

    O = np.array([0.0, 0.0])
    T1 = O + v1
    T2 = T1 + v2
    ph.force(b, O, v1, kind="tension")
    ph.force(b, T1, v2, kind="tension")
    up = T1 + (0.0, K * TWO_C[1][1])
    dashed(b, T1, up, color="series4")
    dashed(b, up, T2, color="series4")
    b.path([tuple(O), tuple(T2)], color="ink", width=ph.FORCE, arrow="->")
    b.label(tuple(O + v1 / 2), "F_1", pos="below", gap=4, color="series4")
    b.label(tuple((T1 + T2) / 2), "F_2", pos="below left", gap=3, color="series4")
    b.label(tuple((T1 + up) / 2), r"26.0\,\mathrm{N}", pos="right", gap=4, color="series4")
    b.label(tuple((up + T2) / 2), r"-15.0\,\mathrm{N}", pos="above", gap=4, color="series4")
    b.label(tuple(O + 0.5 * (T2 - O)), r"F_\text{net} = 43.6\,\mathrm{N}", pos="above left", gap=4)
