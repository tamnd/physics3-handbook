"""M1, Chapter 9, fig:gyroscope-vectors. The spinning wheel of fig:predict-wheel after the hand lets go: (a) from the
side, the pull of the string at O, the weight Mg at the centre and the torque about O into the page; (b) from above,
L along the axle, the torque across it, and dL = tau dt at the tip of L, which turns the axle through d phi. The
static state of the moving figure: the wheel of ex:bicycle-wheel-precession at 10 turns each second."""

import math

from phb.figlib import FULL, figure, style, tint

ALT = ("Two drawings of a spinning wheel on a level axle hung from a string at the point O. Left, from the side: the "
       "string pulls up at O with an arrow T, the weight M g points down at the centre of the wheel, L points along "
       "the axle away from O, and the torque tau at O points into the page. Right, from above: the axle and L point "
       "to the right from O, and the wheel is a thin bar across the axle. The torque tau at O points up the page, at "
       "right angles to the axle. A short arrow d L = tau d t at the tip of L points the same way. A dashed copy of "
       "the axle is turned by a small angle d phi, and a curved arrow Omega shows the slow turn of the axle about O.")


def ellipse(cx, cy, rx, ry, a0=0, a1=360, n=90):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * k / n)),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]


def into_page(c, p, r=0.12, label=None, pos="below", color="accent"):
    """The mark of a vector that points into the page: a circle with a cross."""
    c.circle(p, r, color=color, width=style.VECTOR, fill="white")
    s = r * 0.7
    c.segment((p[0] - s, p[1] - s), (p[0] + s, p[1] + s), color=color, width=style.VECTOR)
    c.segment((p[0] - s, p[1] + s), (p[0] + s, p[1] - s), color=color, width=style.VECTOR)
    if label:
        c.label(p, label, pos=pos, color=color, gap=6)


@figure("m1-09-gyroscope-vectors", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def gyro(a, b):
    # (a) from the side
    a.view(-0.9, 3.3, -0.3, 3.0)
    a.segment((-0.5, 2.8), (0.5, 2.8), color="ink", width=style.AXIS)
    for k in range(5):
        x = -0.45 + 0.22 * k
        a.segment((x, 2.8), (x + 0.12, 2.92), color="muted", width=style.CONSTR)
    a.segment((0, 2.8), (0, 1.3), color="ink", width=style.CTRL)
    d, R = 1.5, 0.95
    a.segment((0, 1.3), (2.0, 1.3), color="ink", width=3.0)
    a.path(ellipse(d, 1.3, 0.25 * R, R), color="ink", width=2.2, closed=True)
    a.path(ellipse(d, 1.3, 0.22 * R, 0.9 * R), color="muted", width=style.CONSTR, closed=True)
    a.point((0, 1.3), r=2.2)
    a.label((0, 1.3), "O", pos="below left")
    a.arrow((0.0, 1.3), (0.0, 2.25), color="accent", width=style.CURVE, label=r"\mathbf{T}", pos="left", at=0.7)
    a.arrow((d, 1.3), (d, 0.15), color="accent", width=style.CURVE, label=r"M\mathbf{g}", pos="right", at=0.85)
    a.arrow((2.0, 1.3), (3.0, 1.3), color="ink", width=style.VECTOR, label=r"\mathbf{L}", pos="above")
    into_page(a, (-0.5, 0.85), label=r"\boldsymbol{\tau}", pos="below")
    a.helper((0, 1.3), (d, 1.3))
    a.label((d / 2, 1.3), "d", pos="above")
    a.caption = "from the side"
    # (b) from above
    b.view(-0.9, 3.4, -1.2, 1.9)
    phi = 14.0
    u = (math.cos(math.radians(phi)), math.sin(math.radians(phi)))
    Lt = 3.0
    # the axle at t + dt, dashed
    b.segment((0, 0), (Lt * u[0], Lt * u[1]), color="muted", width=style.CTRL, dash="dashed")
    # the axle and the wheel at t
    b.segment((0, 0), (2.0, 0), color="muted", width=3.0)
    b.rounded_rect(d - 0.07, -0.95, d + 0.07, 0.95, 0.04, color="ink", width=style.VECTOR, fill=tint("accent", 0.6))
    b.arrow((0, 0), (Lt, 0), color="ink", width=style.VECTOR, label=r"\mathbf{L}", pos="below")
    b.arrow((Lt, 0), (Lt, Lt * math.tan(math.radians(phi))), color="accent", width=style.CURVE,
            label=r"\mathrm{d}\mathbf{L} = \boldsymbol{\tau}\,\mathrm{d}t", pos="right", at=0.6)
    b.arrow((0, 0), (0, 0.9), color="accent", width=style.CURVE, label=r"\boldsymbol{\tau}", pos="left")
    b.point((0, 0), r=2.2)
    b.label((0, 0), "O", pos="below left")
    b.arc((0, 0), 1.05, 1, phi - 1, color="ink", width=style.CTRL)
    b.label((1.05 * math.cos(math.radians(phi / 2)), 1.05 * math.sin(math.radians(phi / 2))), r"\mathrm{d}\phi",
            pos="right", size="footnotesize")
    # the slow turn of the axle about O
    b.path(ellipse(0, 0, 2.45, 2.45, 24, 48), color="ink", width=style.VECTOR, arrow="->")
    b.label((2.45 * math.cos(math.radians(40)), 2.45 * math.sin(math.radians(40))), r"\Omega", pos="above right")
    b.caption = "from above"
