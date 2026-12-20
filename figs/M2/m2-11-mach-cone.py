"""M2, Chapter 11, fig:wsp-mach-cone. A source at Mach 2 (v_src = 2v) seen at one time. The crest sent n steps ago
is a circle of radius n v dt round the point where the source was then, 2 n v dt behind it. All circles touch two
lines from the source, the Mach cone, at the angle theta_M with sin(theta_M) = v/v_src = 1/2, so 30 degrees. For one
circle the radius v t and the path v_src t of the source are marked: the right triangle gives the angle."""

import math

import numpy as np

from phb.figlib import FULL, figure, style

ALT = ("A source at the right tip of a cone of two straight lines that open to the left. Circles of growing size, "
       "with centres on the axis behind the source, all touch the two lines. For the largest circle a radius v t "
       "goes from its centre to the point where it touches the cone, at a right angle, and the distance v src t "
       "from the centre to the source is marked along the axis. The angle theta M between the axis and the cone is "
       "marked at the source.")

M = 2.0
N = 4
DT = 0.42


@figure("m2-11-mach-cone", size=(FULL, 2.5), alt=ALT)
def cone(c):
    th = math.asin(1 / M)
    assert abs(math.degrees(th) - 30.0) < 1e-9
    S = np.array([0.0, 0.0])
    for n in range(1, N + 1):
        cx = -M * n * DT
        c.circle((cx, 0), n * DT, color="ink", width=style.VECTOR)
        c.point((cx, 0), color="muted", r=1.0)
    Lc = M * (N + 0.6) * DT
    for s in (1, -1):
        c.path([S, (-Lc * math.cos(th), s * Lc * math.sin(th))], color="accent", width=style.CURVE)
    c.path([(-M * (N + 0.6) * DT, 0), (0.9, 0)], color="muted", width=style.CONSTR, dash="dashed")
    c.point(S, color="accent", r=2.4)
    c.arrow(S, (0.85, 0), color="accent", width=1.2, label="v_\\mathrm{src}", pos="above")
    # the triangle of the largest circle
    cx = -M * N * DT
    r = N * DT
    T = np.array([-(M * N * DT) * math.cos(th) ** 2, (M * N * DT) * math.cos(th) * math.sin(th)])
    assert abs(np.linalg.norm(T - (cx, 0)) - r) < 1e-9
    c.path([(cx, 0), T], color="ink", width=style.VECTOR)
    c.label(((cx + T[0]) / 2, T[1] / 2), "v t", pos="left")
    c.right_angle(T, (cx, 0), S, s=5)
    c.path([(cx, 0), S], color="ink", width=style.CTRL)
    c.label((cx + 0.42, 0), "v_\\mathrm{src} t", pos="below", gap=4)
    c.angle(S, (-math.cos(th), math.sin(th)), (-1, 0), r=26, label="\\theta_\\mathrm{M}")
