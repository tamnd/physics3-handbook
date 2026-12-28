"""M3, Chapter 5, fig:orb-opening. (a) The apparatus of Geiger and Marsden seen from above, as a sketch: a source in
a lead block sends a narrow beam of alpha particles at a gold foil, and a microscope with a screen of zinc sulphide
turns round the foil to count the flashes at the angle Theta. (b) Paths of alpha particles past one gold nucleus,
computed for the repulsive force k/r^2, in units of the distance d of closest approach head on. Paths with the
impact parameters b = +-0.1, +-0.25, +-0.5, +-1, +-2 and +-3.5 d; the path with b = 0.1 d turns by 157 degrees, by
tan(Theta/2) = d/(2b)."""

import math

import numpy as np

import _m3_05 as k
from phb.figlib import FULL, figure, style

BS = (0.1, 0.25, 0.5, 1.0, 2.0, 3.5)
X0, XMAX, YMAX = -7.0, 7.0, 5.6


def f(_, y):
    """The repulsion 0.5 r/|r|^3: units with d = 1 and the speed far away 1."""
    x, z, vx, vz = y
    r3 = (x * x + z * z) ** 1.5
    return np.array([vx, vz, 0.5 * x / r3, 0.5 * z / r3])


def path(b, t1=30.0, n=6000):
    """A path from x = X0 at the height b, cut where it leaves the box of the panel."""
    _, ys = k.rk4(f, [X0, b, 1.0, 0.0], t1, n)
    keep = (np.abs(ys[:, 0]) <= XMAX + 1e-9) & (np.abs(ys[:, 1]) <= YMAX)
    end = len(ys) if keep.all() else int(np.argmin(keep))
    return ys[:end, :2]


# far from the nucleus the path with b = 0.1 leaves at 180 - 2 atan(5) = 157 degrees from the beam
_, FAR = k.rk4(f, [-400.0, 0.1, 1.0, 0.0], 800.0, 80000)
assert abs(math.degrees(math.atan2(FAR[-1, 3], FAR[-1, 2])) - 2 * math.degrees(math.atan(5))) < 0.3
assert round(2 * math.degrees(math.atan(5))) == 157
ALT = ("Two panels. (a) A sketch from above: a lead block on the left sends a straight beam to a thin foil in the "
       "middle. A dashed circle round the foil is the track of a microscope with a screen in front of it, set at an "
       "angle Theta from the beam. (b) Straight lines come in from the left at different heights and bend away from "
       "a dot, the nucleus. The line that comes in closest turns back almost the way it came; lines far away hardly "
       "bend.")


@figure("m3-05-opening", size=(FULL, 2.6), panels=2, share=False, ratios=(1.0, 1.15), alt=ALT)
def opening(a, b):
    # (a) the apparatus
    R = 1.5
    a.circle((0, 0), R, color="muted", width=style.CONSTR, dash="dashed")
    a.polygon([(-2.9, -0.32), (-2.1, -0.32), (-2.1, 0.32), (-2.9, 0.32)], fill="light", color="ink",
              width=style.VECTOR)
    a.point((-2.55, 0.0), color="accent", r=2.2)
    a.text((-2.5, -0.32), "source", pos="below", gap=2)
    a.arrow((-2.1, 0.0), (-0.05, 0.0), color="accent", width=style.VECTOR)
    a.segment((0.0, -0.32), (0.0, 0.32), color="ink", width=style.CURVE)
    a.text((0.0, -0.32), "gold foil", pos="below", gap=2)
    th = math.radians(55)
    u, n = np.array([math.cos(th), math.sin(th)]), np.array([-math.sin(th), math.cos(th)])
    a.arrow((0.05 * u[0], 0.05 * u[1]), tuple((R - 0.08) * u), color="accent", width=style.CTRL, dash="dashed")
    a.segment(tuple(R * u - 0.25 * n), tuple(R * u + 0.25 * n), color="ink", width=style.CURVE)
    q = [R * u + 0.06 * u - 0.16 * n, R * u + 0.75 * u - 0.16 * n, R * u + 0.75 * u + 0.16 * n,
         R * u + 0.06 * u + 0.16 * n]
    a.polygon([tuple(p) for p in q], fill="white", color="ink", width=style.VECTOR)
    a.text(tuple(R * u + 0.75 * u), "microscope", pos="right", gap=3)
    a.text(tuple(R * u - 0.25 * n), "screen", pos="below right", gap=2)
    a.arc((0, 0), 0.55, 0, 55, color="ink", width=style.CTRL, arrow="->")
    a.label((0.62 * math.cos(math.radians(27)), 0.62 * math.sin(math.radians(27))), r"\Theta", pos="right",
            color="ink", gap=1)
    a.caption = "the apparatus"
    # (b) paths past a nucleus
    b.segment((X0, 0.0), (XMAX, 0.0), color="muted", width=style.CONSTR, dash="dash dot")
    for s in (1, -1):
        for v in BS:
            b.path(path(v) * np.array([1, s]), color="accent", width=style.CTRL)
    b.point((0, 0), color="ink", r=2.6)
    b.text((0, 0), "nucleus", pos="right", gap=6, halo=True)
    b.segment((X0 + 0.4, 0.0), (X0 + 0.4, 2.0), color="ink", width=style.CTRL, arrow="<->")
    b.label((X0 + 0.4, 1.0), "b", pos="right", gap=2)
    b.caption = "paths past one nucleus"
