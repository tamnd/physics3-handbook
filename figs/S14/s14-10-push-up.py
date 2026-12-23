"""S14, Chapter 10, fig:frc-push-up (sec:frc-on-a-slope). A crate of 30 kg is pushed up a ramp 2.6 m long and
1.0 m high at a steady speed, mu_k = 0.40 (CR_* of _s14_10a.py, made up). (a) A hand pushes the crate up the ramp
along its surface. (b) The four forces on the crate from a dot, to one scale: the weight 294.3 N, the normal force
of the ramp 271.7 N, the kinetic friction of the ramp 108.7 N down the slope, and the push of the hand 221.9 N up
the slope. (c) The forces along the slope laid flat, up the slope to the right: the push, and under it the part of
the weight along the slope (113.2 N) and the friction head to tail, as long as the push together.
"""

import numpy as np

from _s14_10a import CR_FG, CR_FK, CR_H, CR_L, CR_PAR, CR_PERP, CR_PUSH, hand_along, ramp

from phb.figlib import figure
from phb.figlib import physics as ph

S = 0.42                      # (a): units of the drawing for each metre of the ramp
K = 0.0016                    # (b) and (c): units of the drawing for each newton

ALT = ("Three panels. (a) A hand pushes a crate up a ramp that rises to the right, along the surface of the ramp. "
       "(b) A dot with four arrows: the weight straight down; the normal force of the ramp, at right angles to the "
       "ramp; the push of the hand up the slope; and the friction of the ramp down the slope, shorter than the "
       "push. (c) The forces along the slope on one line, up the slope to the right. The push points to the "
       "right. Below it, F parallel and F f k point to the left, head to tail, and together they are as long as "
       "the push.")


@figure("s14-10-push-up", size=(5.3, 1.9), panels=3, ratios=(1.25, 0.9, 1.0), alt=ALT)
def push_up(a, b, c):
    a.caption = "the crate on the ramp"
    s = ramp(a, -0.55, S * CR_L, S * CR_H, ground=(0.15, 0.15))
    bx = ph.block_on(a, s, 0.55 * S * CR_L, w=0.24, h=0.2)
    hand_along(a, bx.side("left") + 0.06 * s.n - 0.005 * s.u, s, size=0.3)

    b.caption = "the forces on the crate"
    p = np.array([0.0, 0.0])
    u, n = s.u, s.n
    tw = ph.force(b, p, (0.0, -K * CR_FG), kind="weight")
    tn = ph.force(b, p, K * CR_PERP * n, kind="normal")
    tp = ph.force(b, p, K * CR_PUSH * u, kind="push")
    tf = ph.force(b, p, -K * CR_FK * u, kind="friction")
    b.point(tuple(p), r=1.8)
    b.label(tuple(tw), "F_g", pos="right", gap=3, color="series1")
    b.label(tuple(tn), "F_N", pos="above", gap=2, color="series3")
    b.label(tuple(tp), "F", pos="right", gap=3)
    b.label(tuple(tf), "F_{f,k}", pos="left", gap=3, color="series2")

    c.caption = "along the slope"
    y0, y1 = 0.25, 0.0
    c.arrow((0.0, y0), (K * CR_PUSH, y0), color="ink", width=ph.FORCE)
    c.label((K * CR_PUSH / 2, y0), "F", pos="above", gap=3)
    x1 = K * CR_PUSH
    x2 = x1 - K * CR_PAR
    c.arrow((x1, y1), (x2, y1), color="series1", width=ph.FORCE)
    c.arrow((x2, y1 - 0.06), (x2 - K * CR_FK, y1 - 0.06), color="series2", width=ph.FORCE)
    c.label(((x1 + x2) / 2, y1), r"F_\parallel", pos="above", gap=3, color="series1")
    c.label(((x2 + x2 - K * CR_FK) / 2, y1 - 0.06), r"F_{f,k}", pos="below", gap=3, color="series2")
    c.helper((0.0, y0), (0.0, y1 - 0.06))
    c.helper((x1, y0), (x1, y1))
    c.text((x1 / 2, y0 + 0.2), "up the slope", pos="center", color="muted")
