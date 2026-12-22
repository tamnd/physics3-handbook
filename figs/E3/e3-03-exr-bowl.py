"""E3, Chapter 3, fig:lns-exr-bowl (exr:lns-fish-bowl). A round bowl of water (n = 1.333) of radius 15 cm with thin
glass, centre C at the origin; lengths in cm. The fish O is 5.0 cm inside the near wall (x = 10.0), on the line from C to
the eye. One surface with the water on the left, n1 = 1.333, n2 = 1.0 and R = -15 cm gives s_i = -4.09 cm (asserted):
the image I is 4.09 cm inside the wall, a little closer to it than O. Two narrow rays from O, refracted at the wall by
the exact law of Snell, reach the eye; drawn back (dashed) they cross the axis within 0.1 cm of I (asserted).
"""

import numpy as np

from _e3_03 import N_WATER, W, axis, hit_sphere, ray, refract, surface_image, unit
from phb.figlib import figure, style
from phb.figlib import physics as ph

RB = 15.0
SO = 5.0
SI = surface_image(SO, N_WATER, 1.0, -RB)
assert round(SI, 2) == -4.09
O = np.array([RB - SO, 0.0])
I = np.array([RB + SI, 0.0])
EYE, REYE = np.array([19.8, 0.0]), 2.5

ALT = ("A round bowl of water seen from the side, with its centre C. An eye looks at it from the right. A fish O is on "
       "the line from C to the eye, 5 centimetres inside the near wall. Two rays from O bend away from the normal at the "
       "wall and go to the eye. Dashed lines continue them back into the water, where they meet at the image I, a "
       "little closer to the wall than O.")


def trace(yw):
    """The ray from O to the wall at the height yw: the point on the wall and the direction in the air."""
    q = RB * unit(np.degrees(np.arcsin(yw / RB)))
    d = (q - O) / np.linalg.norm(q - O)
    return q, refract(d, q / RB, N_WATER, 1.0)


def aim(target):
    """The height on the wall of the ray from O that passes through the point target, by bisection."""
    lo, hi = 0.0, 6.0
    for _ in range(80):
        mid = (lo + hi) / 2
        q, d = trace(mid)
        t = (target[0] - q[0]) / d[0]
        if q[1] + t * d[1] > target[1]:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


@figure("e3-03-exr-bowl", size=(W(0.6), 2.6), alt=ALT)
def bowl(c):
    t = np.radians(np.linspace(0, 360, 181))
    c.region(np.stack([RB * np.cos(t), RB * np.sin(t)], axis=1), color="accent", k=0.88)
    c.circle((0.0, 0.0), RB, color="ink", width=style.VECTOR)
    axis(c, -RB - 1.0, EYE[0] - REYE)
    for ang in (155.0, 118.0):
        target = EYE + REYE * unit(ang)
        q, d = trace(aim(target))
        assert np.hypot(*(q + (target[0] - q[0]) / d[0] * d - target)) < 1e-6
        x_cross = q[0] - q[1] * d[0] / d[1]
        assert abs(x_cross - I[0]) < 0.1
        ray(c, O, q, width=style.VECTOR)
        ray(c, q, target, width=style.VECTOR)
        c.segment(q, (x_cross, 0.0), color="muted", width=style.CTRL, dash="dashed")
    c.circle(EYE, REYE, color="ink", width=style.VECTOR, fill="white")
    c.point(EYE + (-0.55 * REYE, 0.0), r=1.8)
    c.text(EYE + (0.0, -REYE), "eye", pos="below")
    c.point(O, "O", pos="below left")
    c.point(I, "I", pos="below right", hollow=True)
    c.point((0.0, 0.0), "C", pos="below")
    ph.dimension(c, (0.0, 0.0), RB * unit(125.0), r"15\ \mathrm{cm}", offset=0.0)
