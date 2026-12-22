"""S14, Chapter 10, fig:frc-slide-down (sec:frc-on-a-slope). A parcel of 4.0 kg slides down a chute 2.5 m long and
1.5 m high, mu_k = 0.30 (PAR_* of _s14_10a.py, made up). (a) The parcel on the chute with its three forces from the
body, to one scale: the weight 39.24 N, the normal force of the chute 31.39 N, and the kinetic friction of the chute
9.42 N, up the slope; short lines behind the parcel show that it slides. (b) The forces along the slope laid flat,
down the slope to the right, to a larger scale: the part of the weight along the slope (23.54 N) and the friction
(9.42 N) head to tail, and the net force (14.13 N) under them.
"""

import numpy as np

from _s14_10a import PAR_DOWN, PAR_FG, PAR_FK, PAR_FN, PAR_H, PAR_L, ramp, slope_forces

from phb.figlib import figure, style
from phb.figlib import physics as ph

S = 0.56                      # (a): units of the drawing for each metre of the chute
K = 0.008                     # (a): units of the drawing for each newton
K2 = 0.04                     # (b)

ALT = ("Two panels. (a) A parcel slides down a chute that rises to the right; short lines behind its upper end "
       "show the sliding. Three arrows start on the parcel: the weight, straight down from its middle; the normal "
       "force of the chute, at right angles to the chute; and a short friction of the chute, along the chute and "
       "up the slope. (b) The forces along the slope on one line, down the slope to the right. An arrow to the "
       "right, F parallel, and from its tip a shorter arrow back to the left, F f k. Below them a black arrow to "
       "the right from the same start to the end of F f k, the net force.")


@figure("s14-10-slide-down", size=(5.3, 2.0), panels=2, ratios=(1.15, 1.0), alt=ALT)
def slide_down(a, b):
    a.caption = "the parcel on the chute"
    s = ramp(a, -0.5, S * PAR_L, S * PAR_H, ground=(0.15, 0.2))
    bx = ph.block_on(a, s, 0.42 * S * PAR_L, w=0.2, h=0.14)
    for y in (0.0, 0.3 * bx.h):                # the trail behind the upper end, clear of the friction
        q = bx.at(bx.w / 2 + 0.03, y)
        a.path([tuple(q), tuple(q + 0.12 * bx.u)], color="muted", width=style.CTRL)
    tw, tn, tf = slope_forces(a, bx, s, K, PAR_FG, PAR_FN, PAR_FK, gap=0.012)
    a.text(tuple(bx.center + (0.0, -0.6 * K * PAR_FG)), "weight", pos="right", gap=3, color="series1")
    a.text(tuple(tn), "normal force of the chute", pos="left", gap=3, color="series3")
    a.text(tuple(tf), "friction of the chute", pos="below right", gap=3, color="series2")

    b.caption = "along the slope"
    y0, y1 = 0.3, 0.0
    p0 = np.array([0.0, y0])
    p1 = p0 + (K2 * PAR_DOWN, 0.0)
    p2 = p1 - (K2 * PAR_FK, 0.0)
    b.arrow(tuple(p0), tuple(p1), color="series1", width=ph.FORCE)
    b.arrow(tuple(p1 + (0.0, -0.06)), tuple(p2 + (0.0, -0.06)), color="series2", width=ph.FORCE)
    b.label(tuple((p0 + p1) / 2), r"F_\parallel", pos="above", gap=3, color="series1")
    b.label(tuple(p1 + (0.0, -0.06)), r"F_{f,k}", pos="right", gap=3, color="series2")
    q0, q1 = np.array([0.0, y1]), np.array([p2[0], y1])
    b.arrow(tuple(q0), tuple(q1), color="ink", width=ph.FORCE)
    b.label(tuple((q0 + q1) / 2), r"F_\text{net}", pos="below", gap=3)
    for x in (0.0, p2[0]):
        b.helper((x, y1), (x, y0 - 0.06))
    b.text((K2 * PAR_DOWN / 2, y0 + 0.16), "down the slope", pos="center", color="muted")
