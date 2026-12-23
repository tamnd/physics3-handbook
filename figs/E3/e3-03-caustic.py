"""E3, Chapter 3, fig:lns-caustic (eq:lns-ball-exact, ex:lns-ball-aberration). Spherical aberration of the glass ball
of ex:lns-ball, D = 10 mm and n = 1.52, centre C at the origin, units mm.

(a) Parallel rays at the heights 1.0 to 3.0 mm, above and below the axis (12 rays), traced exactly with Snell's law
(ball_ray of _e3_03). They cross the axis between 6.55 mm (h = 3 mm) and the paraxial focus at 7.31 mm from C. The
inset magnifies the region near the focus ten times. The caustic is the envelope of the rays with 0 < h <= 3 mm,
found where neighbouring rays meet; its tip is the paraxial focus. The circle of least confusion of the bundle with
h up to 3 mm (traced with 2000 rays) has the radius 0.0875 mm at 6.72 mm from C; at the paraxial focus the blur
has the radius 0.39 mm.
(b) The longitudinal spherical aberration LSA = 7.3077 - z(h), with z(h) = h / sin(2(theta_1 - theta_2)),
sin theta_1 = h/R and sin theta_1 = n sin theta_2 (eq:lns-ball-exact), against h from 0 to 4.5 mm: the exact trace
(solid) and the h^2 law 0.0795 h^2 fitted at h = 1 mm (dashed). They agree within 1 per cent below h = 1.5 mm.
The numbers of the text are asserted.
"""

import math

import numpy as np

from _e3_03 import BALL_D, BALL_EFL, N_GLASS, W, axis, ball_ray, glass
from phb.figlib import figure, style
from phb.figlib import physics as ph

R = BALL_D / 2
X0, X1 = -7.0, 8.3
HS = (1.0, 1.4, 1.8, 2.2, 2.6, 3.0)


def z_exact(h):
    t1 = math.asin(h / R)
    t2 = math.asin(h / R / N_GLASS)
    return h / math.sin(2 * (t1 - t2))


def exit_line(h):
    """The point where the ray at the height h leaves the ball, and its slope dy/dx."""
    _, _, q2, end = ball_ray(h, x0=X0, x1=X1)
    d = end - q2
    return q2, d[1] / d[0]


def crossing(h):
    q, m = exit_line(h)
    return q[0] - q[1] / m


assert round(BALL_EFL, 4) == 7.3077
assert all(abs(crossing(h) - z_exact(h)) < 1e-9 for h in (0.5, 1.0, 2.0, 3.0))
assert round(z_exact(3.0), 2) == 6.55 and round(BALL_EFL - z_exact(3.0), 2) == 0.75
LSA1 = BALL_EFL - z_exact(1.0)
assert round(LSA1, 3) == 0.080 and round(LSA1, 4) == 0.0795


def blur(x, lines):
    return max(abs(q[1] + (x - q[0]) * m) for q, m in lines)


_LINES = [exit_line(h) for h in np.linspace(-3.0, 3.0, 2000)]
_XS = np.linspace(6.6, 6.85, 251)
_B = [blur(x, _LINES) for x in _XS]
X_CLC, R_CLC = float(_XS[int(np.argmin(_B))]), float(min(_B))
assert abs(R_CLC - 0.0875) < 5e-4 and round(X_CLC, 2) == 6.72 and round(blur(BALL_EFL, _LINES), 2) == 0.39


def envelope(h, dh=1e-5):
    """The point of the caustic made by the rays near the height h: where the ray at h meets its neighbour."""
    (qa, ma), (qb, mb) = exit_line(h - dh), exit_line(h + dh)
    x = (qb[1] - qa[1] + ma * qa[0] - mb * qb[0]) / (ma - mb)
    return np.array([x, qa[1] + (x - qa[0]) * ma])


CAUSTIC = np.array([(BALL_EFL, 0.0)] + [envelope(h) for h in np.linspace(0.02, 3.0, 150)])

# The inset: the region ZX by ZY of the drawing, magnified K times, with its left edge at IX.
ZX, ZY, K, IX = (6.3, 7.5), (-0.55, 0.55), 10.0, 9.6


CAUSTIC_IN = CAUSTIC[CAUSTIC[:, 0] >= ZX[0]]
assert len(CAUSTIC_IN) > 50 and np.abs(CAUSTIC_IN[:, 1]).max() < ZY[1]


def inset(p):
    p = np.asarray(p, float)
    return np.array([IX + K * (p[0] - ZX[0]), K * p[1]])


def clip(q, m):
    """The part of the line through q with the slope m inside the zoomed box, or None."""
    xs = [ZX[0], ZX[1]] + [q[0] + (y - q[1]) / m for y in ZY]
    xs = sorted(x for x in xs if ZX[0] - 1e-9 <= x <= ZX[1] + 1e-9)
    pts = [np.array([x, q[1] + (x - q[0]) * m]) for x in (xs[0], xs[-1])] if xs else []
    pts = [p for p in pts if ZY[0] - 1e-9 <= p[1] <= ZY[1] + 1e-9]
    return pts if len(pts) == 2 else None


ALT = ("Two parts. (a) Parallel rays at several heights pass through a glass ball with its centre C. Behind the ball "
       "they cross the axis at different points. An inset magnifies the region of the crossings ten times. The rays "
       "far from the axis cross closest to the ball. The envelope of the rays, the caustic, ends in a tip at the "
       "paraxial focus. The narrowest waist of the bundle is the circle of least confusion. (b) A graph of the "
       "longitudinal spherical aberration against the height h, from 0 to 4.5 millimetres. The exact curve rises to "
       "about 1.9 millimetres. The dashed h squared law agrees with it below about 1.5 millimetres and falls below "
       "it above.")


@figure("e3-03-caustic", size=(W(1.0), 1.95), panels=2, share=False, ratios=(1.9, 1.0), alt=ALT)
def caustic(a, b):
    a.view(-7.2, IX + K * (ZX[1] - ZX[0]) + 0.2, -6.9, 6.9)
    t = np.radians(np.linspace(0, 360, 145)[:-1])
    glass(a, [(R * np.cos(s), R * np.sin(s)) for s in t])
    a.circle((0.0, 0.0), R, color="ink", width=style.VECTOR)
    axis(a, X0, X1)
    lines = []
    for h in HS:
        for s in (1, -1):
            p0, q1, q2, end = ball_ray(s * h, x0=X0, x1=X1)
            a.arrow(p0, p0 + (1.6, 0.0), color="accent", width=style.CTRL)
            a.path([p0 + (1.6, 0.0), q1, q2, end], color="accent", width=style.CTRL)
            lines.append(exit_line(s * h))
    a.point((0.0, 0.0))
    a.label((0.0, 0.0), "C", pos="below", gap=2, halo=True)
    box = [(ZX[0], ZY[0]), (ZX[1], ZY[0]), (ZX[1], ZY[1]), (ZX[0], ZY[1])]
    a.polygon(box, color="muted", width=style.CONSTR)
    ibox = [inset(p) for p in box]
    a.polygon(ibox, color="ink", width=style.CTRL)
    a.segment(box[1], ibox[0], color="muted", width=style.CONSTR)
    a.segment(box[2], ibox[3], color="muted", width=style.CONSTR)
    a.segment(inset((ZX[0], 0.0)), inset((ZX[1], 0.0)), color="muted", width=style.CTRL, dash="dash dot")
    for q, m in lines:
        part = clip(q, m)
        if part:
            a.segment(inset(part[0]), inset(part[1]), color="accent", width=style.CTRL)
    for s in (1, -1):
        a.path([inset((x, s * y)) for x, y in CAUSTIC_IN], color="ink", width=style.VECTOR)
    fp = inset((BALL_EFL, 0.0))
    a.point(fp)
    a.segment(fp, inset((BALL_EFL, ZY[1])), color="muted", width=style.CONSTR, dash="dotted")
    a.text(inset((BALL_EFL, ZY[1])), "paraxial focus", pos="above")
    w0, w1 = inset((X_CLC, -R_CLC)), inset((X_CLC, R_CLC))
    a.segment(w0, w1, color="ink", width=style.VECTOR)
    for w in (w0, w1):
        a.tick(w, (1, 0), length=5.0)
    a.segment(w0, inset((X_CLC, ZY[0])), color="muted", width=style.CONSTR, dash="dotted")
    a.text(inset((X_CLC, ZY[0])), "circle of least confusion", pos="below")
    a.text(inset((6.42, 0.36)), "caustic", pos="right")
    a.caption = "rays near the focus"

    f = ph.Frame(b, (0.0, 4.5), (0.0, 3.0), box=(0.0, 0.0, 5.0, 4.4))
    f.axes("h", r"7.31 - z", "mm", "mm", xticks=[0, 1, 2, 3, 4], yticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0], over=0.3)
    hs = np.linspace(1e-4, 4.5, 181)
    f.curve((hs, [BALL_EFL - z_exact(h) for h in hs]))
    f.curve((hs, [LSA1 * h * h for h in hs]), color="ink", width=style.CTRL, dash="dashed")
    assert round(BALL_EFL - z_exact(4.5), 1) == 1.9
    for y, dash, color, width in ((2.75, "solid", "accent", style.CURVE), (2.25, "dashed", "ink", style.CTRL)):
        b.segment(f(0.2, y), f(0.7, y), color=color, width=width, dash=dash)  # a key above the curves
    b.text(f(0.8, 2.75), "exact", pos="right", halo=True)
    b.label(f(0.8, 2.25), r"0.0795\,h^2", pos="right", halo=True)
    b.caption = "aberration against height"
