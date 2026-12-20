"""E1, Chapter 10, fig:far-exr-pipe-integral. The set-up of the exercise that sums the drag of the rings of a pipe.

The pipe is cut open as in fig:far-pipe-rings, in units of the radius a of the middle of the wall, not to scale: the
wall w and the height dz of the ring are drawn larger than in the lab pipe. The z axis runs up the axis of the pipe
with its origin at the magnet, which moves down at v. The ring of the wall from z to z + dz is shaded: on the inner
surface of the far half it is a band, and on the two cut faces of the wall a small rectangle.
"""

import math

import numpy as np
from _e1_10 import magnet, ring_points

from phb.figlib import HALF, figure, style, tint
from phb.figlib import physics as ph

A = 1.0                        # the radius of the middle of the wall
W = 0.18                       # the wall, drawn thick
Z0, Z1 = -1.7, 2.3             # the part of the pipe that is drawn
ZR, DZ = 1.1, 0.26             # the ring: from z to z + dz
TILT = 0.18
assert Z0 < 0 < ZR and ZR + DZ + TILT * A < Z1 - 0.3          # the magnet and the ring fit in the drawn pipe

ALT = ("A pipe cut open with a small magnet on its axis at z equal to 0, moving down with velocity v. The z axis "
       "points up the axis of the pipe. One ring of the wall at the height z is shaded; its radius a goes from the "
       "axis to the middle of the wall, its thickness is w and its height is d z.")


@figure("e1-10-exr-pipe-integral", size=(HALF, 3.0), alt=ALT)
def pipe_integral(c):
    ri, ro = A - W / 2, A + W / 2
    c.region([(-ri, Z0), (ri, Z0), (ri, Z1), (-ri, Z1)], color="muted", k=0.88)
    # the ring on the inner surface of the far half: the band between the far halves of two circles
    t, lo, _ = ring_points((0, ZR), ri, axis="y", tilt=TILT)
    _, hi, _ = ring_points((0, ZR + DZ), ri, axis="y", tilt=TILT)
    far = t >= math.pi                     # from x = -a round the back to x = +a
    band = np.concatenate([lo[far], hi[far][::-1]])
    c.polygon([tuple(p) for p in band], fill=tint("accent", 0.75), color="accent", width=style.CTRL)
    for s in (-1, 1):
        x0, x1 = sorted((s * ri, s * ro))
        c.polygon([(x0, Z0), (x1, Z0), (x1, Z1), (x0, Z1)], fill=tint("muted", 0.45), color="ink",
                  width=style.CTRL)
        c.polygon([(x0, ZR), (x1, ZR), (x1, ZR + DZ), (x0, ZR + DZ)], fill=tint("accent", 0.6), color="accent",
                  width=style.CTRL)
    # the z axis from the magnet, the magnet and its velocity
    c.arrow((0, 0), (0, Z1 + 0.25), color="ink", width=style.CTRL, label="z", pos="above")
    c.segment((0, Z0), (0, -0.25), color="muted", width=style.CONSTR, dash="dashed")
    magnet(c, (0, 0), length=0.36, width=0.28, angle=-90, letters=False)
    c.label((-0.14, 0), "0", pos="left", gap=3)
    c.arrow((0.4, 0.3), (0.4, -0.3), color="ink", label=r"\mathbf{v}", pos="right")
    # the dimensions
    c.helper((-ro - 0.45, 0), (-0.2, 0))
    c.helper((-ro - 0.45, ZR), (-ro, ZR))
    ph.dimension(c, (-ro - 0.35, 0), (-ro - 0.35, ZR), "z", offset=0)
    ph.dimension(c, (ro + 0.3, ZR), (ro + 0.3, ZR + DZ), r"\mathrm{d}z", offset=0)
    c.helper((ro, ZR), (ro + 0.4, ZR))
    c.helper((ro, ZR + DZ), (ro + 0.4, ZR + DZ))
    ph.dimension(c, (0, -1.2), (A, -1.2), "a", offset=0)
    ph.dimension(c, (ri, Z1 - 0.2), (ro, Z1 - 0.2), "w", offset=0)
