"""A1, Chapter 4, fig:tel-refractor-reflector. Ray diagrams of a refractor and of a reflector (a Newtonian), not
to scale.

(a) The light of a star on the axis, a bundle of parallel rays, passes through the objective lens and meets at the
focus F, at the focal length f behind the lens. (b) The concave primary mirror is a parabola, x = x_v - y^2/(4 f),
which sends every ray parallel to the axis through its focus at the distance f in front of the vertex; the program
checks this for each ray it draws. A flat mirror at 45 degrees turns the rays up out of the tube to the focus F.
"""

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

F_LENS, F_MIRROR = 4.0, 4.6
XV = 5.8                                    # the vertex of the primary mirror
XF = XV - F_MIRROR                          # its focus on the axis
XS = 2.6                                    # the centre of the flat mirror, on the line x + y = XS
FOCUS = np.array([XS, XS - XF])             # the focus after the flat mirror: the image of (XF, 0) in the line
YS = (0.8, 0.45, -0.45, -0.8)

ALT = ("Two ray diagrams, not to scale. a, a refractor: parallel rays from a star on the left pass through a "
       "convex objective lens and meet at the focus F, a focal length f behind it. b, a reflector: parallel rays "
       "pass down a tube to a concave primary mirror at the far end, which sends them back towards a focus a "
       "focal length f in front of it; a small flat mirror at 45 degrees turns them up through the side of the "
       "tube to the focus F.")


def mirror_x(y):
    return XV - y ** 2 / (4 * F_MIRROR)


for y0 in YS:                                # the parabola focuses each ray: the reflected ray passes (XF, 0)
    n = np.array([-1.0, -y0 / (2 * F_MIRROR)]); n /= np.linalg.norm(n)       # the normal, towards the light
    d = np.array([1.0, 0.0]); r = d - 2 * np.dot(d, n) * n
    p = np.array([mirror_x(y0), y0]); t = (XF - p[0]) / r[0]
    assert abs(p[1] + t * r[1]) < 1e-12


def refractor(c):
    h = 1.0
    ys = np.linspace(-h, h, 41)
    c.path([(0.12 * (1 - (y / h) ** 2), y) for y in ys] + [(-0.12 * (1 - (y / h) ** 2), y) for y in ys[::-1]],
           color="ink", width=0.6, closed=True, fill=tint("muted", 0.8))
    for y0 in YS:
        c.path([(-1.6, y0), (0, y0), (F_LENS, 0)], color="accent", width=0.6)
        c.path([(-1.6, y0), (-1.1, y0)], color="accent", width=0.6, arrow="->")
    c.segment((-1.8, 0), (F_LENS + 0.6, 0), color="muted", width=style.CONSTR, dash="dashed")
    c.point((F_LENS, 0), "F", pos="above right")
    ph.dimension(c, (0, -1.35), (F_LENS, -1.35), None)
    c.label((F_LENS / 2, -1.35), "f", pos="below", gap=2)
    c.text((0, h), "objective lens", pos="above", gap=3)
    c.caption = "refractor"


def reflector(c):
    h = 1.0
    c.path([(-1.2, h), (XV + 0.15, h)], color="ink", width=0.6)
    c.path([(-1.2, -h), (XV + 0.15, -h)], color="ink", width=0.6)
    ys = np.linspace(-0.95, 0.95, 41)
    c.path([(mirror_x(y), y) for y in ys], color="ink", width=1.4)
    c.text((XV - 0.6, h), "primary mirror", pos="above", gap=2)
    a = 0.25
    c.path([(XS - a, a), (XS + a, -a)], color="ink", width=1.4)
    c.segment((XS - a - 0.05, a + 0.05), (XS - 1.0, h + 0.3), color="muted", width=style.CONSTR)
    c.text((XS - 1.0, h + 0.3), "flat mirror", pos="left", gap=1)
    for y0 in YS:
        p = np.array([mirror_x(y0), y0])
        q = np.array([XF, 0.0])
        t = (XS - p[0] - p[1]) / ((q - p)[0] + (q - p)[1])       # where the ray meets x + y = XS
        m = p + t * (q - p)
        c.path([(-1.5, y0), p, m, FOCUS], color="accent", width=0.6)
        c.path([(-1.5, y0), (-1.0, y0)], color="accent", width=0.6, arrow="->")
    c.path([(FOCUS[0] - 0.18, h), (FOCUS[0] - 0.18, h + 0.12)], color="ink", width=0.6)
    c.path([(FOCUS[0] + 0.18, h), (FOCUS[0] + 0.18, h + 0.12)], color="ink", width=0.6)
    c.point(FOCUS, "F", pos="above")
    c.segment((-1.5, 0), (XV + 0.3, 0), color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(c, (XF, -1.35), (XV, -1.35), None)
    c.label(((XF + XV) / 2, -1.35), "f", pos="below", gap=2)
    c.caption = "reflector"


@figure("a1-04-refractor-reflector", size=(FULL, 2.0), panels=2, ratios=(1, 1.45), share=False, alt=ALT)
def refractor_reflector(a, b):
    refractor(a)
    reflector(b)
