"""F4, Chapter 12, fig:tns-wax. Sénarmont's wax on a plate of glass and on a plate of quartz cut along its axis.

The melted patch is drawn 0.8 units across on glass; on quartz it has the half axes 0.4 * 1.29 along the axis and 0.4
across it, with the same area of plate in view. Two more lines of equal temperature lie outside it, 1.45 and 1.9
times as large. (c) The edge of the quartz ellipse: at the point 30.8 degrees round from the axis the slope -grad T,
at right angles to the ellipse, is at 45 degrees, and the flow q runs along the radius, 14.2 degrees off the slope.
"""

import math

import numpy as np

from _f4_12 import WAXPT, WAXR

from phb.figlib import FULL, figure, style, tint

R0, SQ = 0.4, 1.05
A, B = R0 * WAXR, R0
assert round(45.0 - WAXPT, 1) == 14.2

ALT = ("Three square plates seen from above. (a) Glass: a shaded circle of melted wax round a dot, the hot wire, and "
       "two larger circles round it. (b) Quartz, its axis an arrow along the plate: the melted wax and the lines "
       "round it are ellipses, longer along the axis. (c) The edge of the ellipse on quartz with a point 30.8 "
       "degrees round from the axis. At the point the slope of the temperature points out at 45 degrees, at right "
       "angles to the ellipse, and the highlighted flow of heat points out along the radius from the wire, 14.2 "
       "degrees nearer the axis.")


def ell(a, b, n=120):
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return np.stack([a * np.cos(t), b * np.sin(t)], axis=1)


def plate(c, a, b):
    c.path([(-SQ, -SQ), (SQ, -SQ), (SQ, SQ), (-SQ, SQ)], color="ink", width=style.CTRL, closed=True,
           fill=tint("ink", 0.94))
    c.path(ell(a, b), color="ink", width=style.CTRL, closed=True, fill=tint("ink", 0.72))
    for k in (1.45, 1.9):
        c.path(ell(k * a, k * b), color="ink", width=style.CONSTR, closed=True, dash="dashed")
    c.point((0, 0), r=1.8)


@figure("f4-12-wax", size=(FULL, 1.9), panels=3, alt=ALT)
def wax(a, b, c):
    plate(a, R0, R0)
    a.caption = "glass"

    plate(b, A, B)
    b.arrow((-0.8, -SQ - 0.22), (0.8, -SQ - 0.22), color="ink", width=style.VECTOR)
    b.text((0.8, -SQ - 0.22), "axis", pos="right", size="small")
    b.caption = "quartz"

    s = 1.9
    c.path(ell(s * A, s * B), color="ink", width=style.CTRL, closed=True, fill=tint("ink", 0.85))
    c.path([(-s * A - 0.15, 0), (s * A + 0.25, 0)], color="muted", width=style.CONSTR, dash="dashed")
    c.point((0, 0), r=1.8)
    t = math.radians(WAXPT)
    # the point of the ellipse whose polar angle is WAXPT
    rr = 1 / math.sqrt((math.cos(t) / (s * A)) ** 2 + (math.sin(t) / (s * B)) ** 2)
    p = rr * np.array([math.cos(t), math.sin(t)])
    nrm = np.array([p[0] / (s * A) ** 2, p[1] / (s * B) ** 2])
    nrm = nrm / np.linalg.norm(nrm)
    assert round(math.degrees(math.atan2(nrm[1], nrm[0])), 1) == 45.0
    c.path([(0, 0), p], color="muted", width=style.CONSTR, dash="dashed")
    g = p + 0.62 * nrm
    q = p + 0.7 * np.array([math.cos(t), math.sin(t)])
    c.arrow(p, g, color="ink", width=style.VECTOR)
    c.label(g, "-\\nabla T", pos="above", gap=2)
    c.arrow(p, q, color="accent", width=style.CURVE)
    c.label(q, "\\mathbf{q}", pos="right", gap=2)
    c.point(p, r=1.5)
    c.arc(p, 0.42, WAXPT, 45.0, color="ink", width=style.CTRL)
    m = math.radians((WAXPT + 45.0) / 2)
    c.label(p + 0.42 * np.array([math.cos(m), math.sin(m)]), f"{45.0 - WAXPT:.1f}^\\circ", pos=math.degrees(m) - 60,
            size="small", gap=2)
    c.arc((0, 0), 0.5, 0.0, WAXPT, color="ink", width=style.CTRL)
    m = math.radians(WAXPT / 2)
    c.label(0.5 * np.array([math.cos(m), math.sin(m)]), f"{WAXPT:.1f}^\\circ", pos="right", size="small", gap=2)
    c.caption = "slope and flow"
