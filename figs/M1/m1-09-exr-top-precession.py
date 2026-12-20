"""M1, Chapter 9, fig:exr-top-precession (exr:top-precession). A toy top, M = 0.20 kg, I = 1.6e-4 kg m^2, centre of
mass d = 3.0 cm from the tip, spins at 25 Hz with its axis 20 degrees from the vertical. It precesses at
Omega = Mgd/(I omega) = 2.34 rad/s about the vertical through its tip."""

import math

from phb.figlib import WIDE, figure, style, tint

M, I, D, F = 0.20, 1.6e-4, 0.030, 25.0
OMEGA = M * 9.81 * D / (I * 2 * math.pi * F)
assert round(OMEGA, 2) == 2.34

TILT = 20.0
S = 30.0                    # drawing units per metre

ALT = ("A top stands on its tip on the floor, with its axis tilted to the right of a dashed vertical line through "
       "the tip, at the angle theta. Its centre of mass is a dot on the axis at the distance d from the tip, with "
       "the weight Mg pointing down from it. A curved arrow omega round the stem shows the spin. A dashed ellipse "
       "round the vertical line, at the height of the top of the stem, has an arrow Omega: the axis turns about the "
       "vertical.")


@figure("m1-09-exr-top-precession", size=(WIDE, 2.05), alt=ALT)
def top(c):
    t = math.radians(TILT)
    u = (math.sin(t), math.cos(t))          # along the axis
    n = (math.cos(t), -math.sin(t))         # at right angles to it, in the plane of the page

    def at(s, w=0.0):
        return (s * u[0] + w * n[0], s * u[1] + w * n[1])

    c.segment((-1.6, 0.0), (2.0, 0.0), color="ink", width=style.AXIS)
    for k in range(9):
        x = -1.5 + 0.4 * k
        c.segment((x, 0.0), (x - 0.12, -0.12), color="muted", width=style.CONSTR)
    d = D * S                               # 0.9 drawing units
    # the body: a cone from the tip to a disc at the centre of mass, and a stem
    def width(sa):
        if sa <= 0.85:
            return 0.6 * (sa / 0.85) ** 0.9
        return 0.6 * math.sqrt(max(0.0, 1.0 - ((sa - 0.85) / 0.24) ** 2))

    ss = [0.85 * k / 20 for k in range(21)] + [0.85 + 0.23 * k / 15 for k in range(1, 16)]
    body = [at(sa, width(sa)) for sa in ss] + [at(sa, -width(sa)) for sa in reversed(ss[1:])]
    c.path(body, color="ink", width=style.VECTOR, closed=True, fill=tint("accent", 0.6))
    c.segment(at(1.05), at(d + 1.15), color="ink", width=3.0)
    c.helper((0.0, 0.0), (0.0, 2.6))
    c.angle((0.0, 0.0), at(1.0), (0.0, 1.0), label=r"\theta", r=24.0)
    cm = at(d)
    c.point(cm, r=2.2)
    c.arrow(cm, (cm[0], cm[1] - 0.65), color="ink", width=style.VECTOR, label=r"M\mathbf{g}", pos="right",
            at=0.35)
    c.brace(at(0.0, -0.95), at(d, -0.95), label="d")
    # the spin about the stem
    top_end = at(d + 1.15)
    c.path([(top_end[0] - 0.05 + 0.22 * math.cos(math.radians(a)), top_end[1] - 0.25 + 0.07 * math.sin(math.radians(a)))
            for a in range(-200, 101, 10)], color="accent", width=style.VECTOR, arrow="->")
    c.label((top_end[0] + 0.25, top_end[1] - 0.25), r"\omega", pos="right", color="accent")
    # the cone of precession
    h = top_end[1]
    r = top_end[0]
    c.path([(r * math.cos(math.radians(a)), h + 0.18 * math.sin(math.radians(a))) for a in range(0, 361, 6)],
           color="muted", width=style.CTRL, dash="dashed")
    c.path([(r * math.cos(math.radians(a)), h + 0.18 * math.sin(math.radians(a))) for a in range(200, 300, 4)],
           color="accent", width=style.CURVE, arrow="->")
    c.label((-r * 0.75, h - 0.2), r"\Omega", pos="below left", color="accent")
