"""E1, Chapter 10, fig:far-lenz-grid. Lenz's rule in four cases: a bar magnet moves along the axis of a ring of wire.

The magnet hangs above the ring with its axis on the axis of the ring. Its field at the ring points away from its
lower pole: down below a north pole, up below a south pole. When the magnet comes near, the flux through the ring
grows; when it goes away, the flux falls. The induced field B_ind (dashed accent arrow on the axis) points against a
growth of the flux and along a fall of it, and the induced current I goes round the axis with B_ind by the right-hand
rule: sense +1 (counterclockwise seen from above) for B_ind up, -1 for B_ind down. The four cases, as in the text:
(a) N down, moving down: B_ind up. (b) N down, moving up: B_ind down. (c) S down, moving down: B_ind down. (d) S down,
moving up: B_ind up. Not to scale.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from _e1_10 import magnet, ring, ring_points

R = 1.0            # the radius of the ring in the drawing
TILT = 0.26
MLEN, MW = 0.9, 0.34
MY = 1.1           # the centre of the magnet
AT = 0.5 * math.pi - 0.8       # the place of the arrow of the current on the near half of the ring
CASES = [          # (lower pole, motion of the magnet: -1 down, +1 up, caption)
    ("N", -1, "N comes near"),
    ("N", +1, "N goes away"),
    ("S", -1, "S comes near"),
    ("S", +1, "S goes away"),
]


def b_ind(pole, motion):
    """The direction of the induced field on the axis (+1 up, -1 down). The field of the magnet at the ring points
    down below N and up below S; the flux along it grows when the magnet comes near (motion -1). The induced field
    points against a growth and along a fall."""
    field = -1 if pole == "N" else +1
    grows = motion < 0
    return -field if grows else field


assert [b_ind(p, m) for p, m, _ in CASES] == [+1, -1, -1, +1]     # the senses of the caption

ALT = ("Four panels in a grid. In each, a bar magnet hangs upright above a flat ring of wire, on its axis. In the "
       "first two the north pole is at the bottom, in the last two the south pole. An arrow beside the magnet shows "
       "it move down toward the ring in the first and third panels and up away from it in the second and fourth. "
       "A current arrow I goes round each ring. A dashed arrow on the axis for the induced field points up, down, "
       "down and up in the four panels.")


@figure("e1-10-lenz-grid", size=(FULL, 3.4), panels=4, cols=2, alt=ALT)
def lenz_grid(*panels):
    for c, (pole, motion, words) in zip(panels, CASES, strict=True):
        up = b_ind(pole, motion)
        sense = up                       # the current goes round B_ind by the right-hand rule
        # the ring, and the arrow of the current on its near half, right of the axis: sense +1 (counterclockwise
        # seen from above) points to the right on the near half, where x = R cos t falls as t grows
        ring(c, (0, 0), R, axis="y", tilt=TILT)
        t, pts, _ = ring_points((0, 0), R, "y", TILT)
        i = int(np.argmin(np.abs(t - AT)))
        seg = pts[i - 9:i + 10]
        seg = seg[::-1] if sense > 0 else seg
        c.path(seg, color="ink", width=style.VECTOR, arrow="->")
        c.label(pts[i], "I", pos="below right", gap=4)
        assert min(abs(p[0]) for p in seg) > 0.3                     # clear of the axis
        # the magnet, with its lower pole as given
        magnet(c, (0, MY), MLEN, MW, angle=-90 if pole == "N" else 90)
        # the motion of the magnet
        x = 0.5
        top, bot = MY + 0.3, MY - 0.3
        p, q = ((x, top), (x, bot)) if motion < 0 else ((x, bot), (x, top))
        c.arrow(p, q, color="ink", width=style.VECTOR, label=r"\mathbf{v}", pos="right")
        # the induced field on the axis, through the centre of the ring
        lo, hi = -0.6, 0.5
        p, q = ((0, lo), (0, hi)) if up > 0 else ((0, hi), (0, lo))
        c.arrow(p, q, color="accent", width=style.VECTOR, dash="dashed")
        c.label((0, -0.45), r"\mathbf{B}_\mathrm{ind}", pos="left", color="accent", gap=3)
        c.caption = words
