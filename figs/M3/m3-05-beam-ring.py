"""M3, Chapter 5, fig:orb-beam-ring. A sketch of the ring of the beam and the cone it goes into. The particles that
pass through the ring of radius b and width db round the axis are turned through Theta (the push between two
charges, drawn with tan(Theta/2) = d/(2b), b = 0.55 and d = 2b tan 30 degrees, so Theta = 60 degrees at b and 51
degrees at b + db = 0.67). They leave in the cone between Theta - dTheta and Theta, a band of solid angle
2 pi sin(Theta) dTheta on a far sphere. The rings are drawn as ellipses, seen at a slant."""

import math

import numpy as np

import _m3_05 as k
from phb.figlib import figure, style

B, DB = 0.55, 0.12
D = 2 * B * math.tan(math.radians(30))
T1, T2 = k.coulomb_angle(B, D), k.coulomb_angle(B + DB, D)
assert round(math.degrees(T1)) == 60 and round(math.degrees(T2)) == 51
XR, R = -2.8, 2.7                     # the place of the ring and the radius of the far sphere
X0, X1 = -3.8, 3.3


def ellipse(x, h, sq, n=120):
    """An ellipse round the axis at x, of half height h: a circle of radius h seen at a slant."""
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return np.stack([x + sq * h * np.cos(t), h * np.sin(t)], axis=1)


ALT = ("A horizontal axis runs through a dot, the target. On the left a thin shaded ring round the axis, drawn as a "
       "narrow ellipse, has the radius b and the width d b. Curves start from the top and the bottom of the ring, "
       "bend away from the target, and leave at the angle Theta from the axis, upward and downward. On the right two "
       "narrow ellipses round the axis mark the band of directions between Theta minus d Theta and Theta, the solid "
       "angle d Omega.")


@figure("m3-05-beam-ring", size=(4.6, 2.5), alt=ALT)
def beam_ring(c):
    c.segment((X0, 0.0), (X1, 0.0), color="muted", width=style.CONSTR, dash="dash dot")
    out, inn = ellipse(XR, B + DB, 0.3), ellipse(XR, B, 0.3)
    c.region(np.vstack([out, out[:1], inn[:1], inn[::-1]]), color="accent")
    c.path(out, color="ink", width=style.CTRL, closed=True)
    c.path(inn, color="ink", width=style.CTRL, closed=True)
    for s in (1, -1):
        p = k.coulomb_path(B, D, 3000) * np.array([1, s])
        p = p[(p[:, 0] >= X0) & (np.hypot(p[:, 0], p[:, 1]) <= R)]
        c.path(p, color="accent", width=style.VECTOR)
    for t in (T1, T2):
        for s in (1, -1):
            c.segment((0.0, 0.0), (R * math.cos(t), s * R * math.sin(t)), color="muted", width=style.CONSTR,
                      dash="dashed")
        c.path(ellipse(R * math.cos(t), R * math.sin(t), 0.2), color="ink", width=style.CTRL, closed=True)
    c.point((0.0, 0.0), color="ink", r=2.4)
    c.arc((0.0, 0.0), 0.55, 0, math.degrees(T1), color="ink", width=style.CTRL, arrow="->")
    c.label((0.62 * math.cos(T1 / 2), 0.62 * math.sin(T1 / 2)), r"\Theta", pos="right", gap=1)
    c.arc((0.0, 0.0), R + 0.12, math.degrees(T2), math.degrees(T1), color="ink", width=style.CTRL)
    c.label(((R + 0.12) * math.cos(0.5 * (T1 + T2)), (R + 0.12) * math.sin(0.5 * (T1 + T2))),
            r"\mathrm{d}\Theta", pos="above right", gap=1)
    c.label((R * math.cos(T2) + 0.2 * R * math.sin(T2), 0.0), r"\mathrm{d}\Omega", pos="right", gap=3)
    c.segment((XR - 0.45, 0.0), (XR - 0.45, B), color="ink", width=style.CTRL, arrow="<->")
    c.label((XR - 0.45, B / 2), "b", pos="left", gap=2)
    c.label((XR, B + DB), r"\mathrm{d}b", pos="above", gap=3)
    c.label((XR + 0.3 * (B + DB), -0.3), r"\mathrm{d}\sigma", pos="right", gap=3)
