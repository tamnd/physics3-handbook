"""M3, Chapter 1, fig:cns-two-ways. The bead on the hoop, two ways. (a) Newton's laws: the weight mg, the push F_N
of the wire along the radius, and the two parts of the acceleration, R theta'' along the wire and R theta'^2 toward
the centre (dashed, in ink). (b) One coordinate: the angle theta on the circle, and no force of the wire. The forces
keep the colours of M1 (ph.FORCES), so the figure draws nothing in the accent."""

import math

import numpy as np

import _m3_01 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TH = math.radians(60)

ALT = ("(a) A hoop with a bead on its lower right part. Arrows on the bead: the weight m g down, the push F N of "
       "the wire toward the centre, and two dashed arrows for the acceleration, R theta double dot along the "
       "wire and R theta dot squared toward the centre. (b) The same hoop and bead with only the angle theta from "
       "the lowest point and a curved arrow along the wire. No force is drawn.")


@figure("m3-01-two-ways", size=(0.9 * FULL, 2.4), panels=2, alt=ALT)
def two_ways(a, b):
    for cv in (a, b):
        cv.view(-1.4, 1.75, -1.6, 1.25)
        cv.circle((0, 0), 1.0, color="ink", width=style.CURVE)
        cv.point((0, 0), r=1.4)
    p = k.on_hoop(TH)
    n = -p                                              # toward the centre (unit)
    t = np.array([math.cos(TH), math.sin(TH)])          # along the wire, theta growing
    ph.force(a, p, (0, -0.65), "mg", pos="right", kind="weight")
    ph.force(a, p, 0.5 * n, r"F_\mathrm{N}", pos="above left", kind="normal")
    a.arrow(p, p + 0.5 * t, color="ink", width=style.VECTOR, dash="dashed", label=r"R\ddot\theta", pos="right")
    a.arrow(p - 0.08 * t, p - 0.08 * t + 0.35 * n, color="ink", width=style.VECTOR, dash="dashed")
    a.label(p - 0.08 * t + 0.35 * n, r"R\dot\theta^2", pos="below left", gap=2)
    k.bead(a, p)
    a.caption = "Newton's laws"
    b.segment((0, 0), (0, -1.0), color="muted", width=style.CTRL, dash="dashed")
    b.segment((0, 0), p, color="muted", width=style.CTRL)
    b.angle((0, 0), (0, -1), p, r"\theta", r=18)
    arc = [k.on_hoop(s, 1.18) for s in np.linspace(TH - 0.3, TH + 0.3, 30)]
    b.path(arc, color="ink", width=style.VECTOR, arrow="->")
    b.label(arc[-1], r"\theta", pos="right", gap=2)
    k.bead(b, p)
    b.caption = "one coordinate"
