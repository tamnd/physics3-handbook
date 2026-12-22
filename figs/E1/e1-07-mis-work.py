"""E1, Chapter 7, fig:mag-mis-work. Who does the work when a wire with a current moves in a field.

A wire along y carries the current up, in a field B = B z out of the page, and moves to the right with the speed u.
A positive carrier in it has the velocity v = (u, vd): the drift vd along the wire and the motion u of the wire. The
magnetic force is F = q v x B = q B (vd, -u), at a right angle to v, so F . v = 0. Its part along x, q B vd, pushes
the wire and does the work q B vd u. Its part along -y, q B u, acts against the drift and does the work -q B u vd. The
battery does this work back on the carriers; the two works cancel.
"""

import numpy as np

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph
from _e1_07 import dots

U, VD = 0.75, 1.1
v = np.array([U, VD])
F = 0.85 * np.array([VD, -U])            # q B (vd, -u) in the units of the drawing
assert abs(float(np.dot(F, v))) < 1e-12
assert F[0] * U > 0 and F[1] * VD < 0        # one part does positive work, the other negative work

ALT = ("A vertical strip, a wire with the current up, among dots that show a field out of the page. An arrow u to "
       "the right shows that the wire moves to the right. At a carrier in the wire, an arrow v_d points up along the "
       "wire, and their sum v points up and to the right. The magnetic force F on the carrier is at a right angle to "
       "v, pointing to the right and down. Its two parts are dashed: one to the right, along the motion of the wire, "
       "and one down, against the drift.")


@figure("e1-07-mis-work", size=(WIDE * 0.6, 2.6), alt=ALT)
def mis_work(c):
    dots(c, -1.6, 2.6, -1.2, 1.6, step=0.5, color=tint("accent", 0.5), skip=lambda x, y: -0.5 < x < 1.5)
    c.polygon([(-0.27, -1.3), (0.27, -1.3), (0.27, 1.7), (-0.27, 1.7)], fill=tint("ink", 0.88), color="ink",
              width=style.VECTOR)
    c.arrow((0, -1.15), (0, -0.55), color="ink", width=style.VECTOR, label="I", pos="right")
    c.arrow((0.35, 1.45), (0.35 + U, 1.45), color="ink", width=style.VECTOR, label=r"\mathbf{u}", pos="right")
    p = np.array([0.0, 0.0])
    ph.charge(c, p, 1, r=0.12)
    c.arrow(p, p + (0, VD), color="ink", width=style.VECTOR, label=r"\mathbf{v}_\mathrm{d}", pos="above")
    c.arrow(p, p + v, color="ink", width=1.2, label=r"\mathbf{v}", pos="above right")
    c.segment(p + (0, VD), p + v, color="muted", width=style.CONSTR, dash="dashed")
    ph.force(c, p, F, r"\mathbf{F}", pos="right")
    c.arrow(p, p + (F[0], 0), color="accent", width=style.CTRL, dash="dashed")
    c.arrow(p + (F[0], 0), p + F, color="accent", width=style.CTRL, dash="dashed")
    c.label(p + (F[0] / 2, 0), r"qv_\mathrm{d}B", pos="above", size="footnotesize", color="accent")
    c.label(p + (F[0], F[1] / 2), r"quB", pos="right", size="footnotesize", color="accent")
    c.label((2.3, 1.55), r"\mathbf{B}", pos="right", color="accent")
