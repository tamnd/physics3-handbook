"""M1, Chapter 11, fig:tunnel-components. A tunnel through a uniform Earth that misses the centre. (a) At the point P,
at the distance x along the tunnel from its middle and r from the centre, the field g_s r/R points to the centre. Its
part along the tunnel is g_s x/R, as for a tunnel through the centre (eq:tunnel-force); the part across it, g_s d/R,
presses the ball on the wall. (b) The position along three tunnels, d = 0, 0.6 R and 0.8 R, from velocity Verlet with
the part of the field along the tunnel (1 s steps), for R = 6.371e6 m and g_s = 9.82 m/s^2 of ex:tunnel-period. The
ball starts at rest at one end; in each tunnel it reaches the far end after T/2 = 42.2 min."""

import math

from _m1_11 import Frame, earth

from phb.figlib import FULL, figure, style

R, GS = 6.371e6, 9.82                       # m, m/s^2 (ex:tunnel-period)
T = 2 * math.pi * math.sqrt(R / GS)
assert f"{T:.3g}" == "5.06e+03" and f"{math.sqrt(GS * R):.3g}" == "7.91e+03"


def field(p):
    """The field inside a uniform Earth at the point p (m): -g_s r/R, toward the centre."""
    return (-GS * p[0] / R, -GS * p[1] / R)


def run(d, dt=1.0):
    """The ball in the tunnel y = d, from rest at the end x = +sqrt(R^2 - d^2): the times (s) and the positions x (m).
    The acceleration is the part of the field along the tunnel, the dot product with the unit vector (1, 0)."""
    h = math.sqrt(R * R - d * d)
    x, v, t = h, 0.0, 0.0
    acc = lambda x: field((x, d))[0]
    a = acc(x)
    out = [(t, x)]
    while True:
        v += 0.5 * dt * a
        x += dt * v
        a = acc(x)
        v += 0.5 * dt * a
        t += dt
        out.append((t, x))
        if v >= 0:                            # the ball stops at the far end
            return out, h


DS = (0.0, 0.6, 0.8)
RUNS = [run(k * R) for k in DS]
for (pts, h) in RUNS:
    assert abs(pts[-1][0] / 60 - 42.2) < 0.05 and abs(pts[-1][1] + h) < 1e-3 * R

ALT = ("(a) A cross-section of the Earth with a straight tunnel at the distance d above the centre O. A ball at the "
       "point P in the tunnel, at the distance x from the middle M of the tunnel and r from the centre. The field "
       "at P, g s r over R, points to the centre. Drawn with the length R for g s, it is the arrow from P to O, the "
       "sum of the arrow from P to M along the tunnel, g s x over R, and the arrow from M to O across it, g s d over "
       "R. (b) A graph of the position along the tunnel, in units of R, against the time in minutes, for three "
       "tunnels at d = 0, 0.6 R and 0.8 R. The three cosine curves have different heights, but each reaches the far "
       "end after 42.2 minutes.")

D, XP = 0.6, 0.7                           # the tunnel and the ball, in Earth radii


@figure("m1-11-tunnel-components", size=(FULL, 2.4), panels=2, ratios=(0.85, 1.15), share=False, alt=ALT)
def components(a, b):
    earth(a, (0, 0), 1.0, k=0.85)
    h = math.sqrt(1 - D * D)
    w = 0.04
    hl, hh = math.sqrt(1 - (D - w) ** 2), math.sqrt(1 - (D + w) ** 2)
    a.path([(-hl, D - w), (hl, D - w), (hh, D + w), (-hh, D + w)], color=None, closed=True, fill="white")
    a.segment((-hl, D - w), (hl, D - w), color="ink", width=style.VECTOR)
    a.segment((-hh, D + w), (hh, D + w), color="ink", width=style.VECTOR)
    O, M, P = (0.0, 0.0), (0.0, D), (XP, D)
    # the field at P, drawn with the length R for g_s: then -g_s r/R is the arrow from P to O, and its parts are the
    # arrows from P to M (along the tunnel) and from M to O (across it), the sides of the triangle OMP
    gx, gy = field((XP * R, D * R))
    tip = (P[0] + gx / GS, P[1] + gy / GS)
    assert math.dist(tip, O) < 1e-12
    a.arrow(P, M, color="ink", width=style.VECTOR)
    a.arrow(M, O, color="ink", width=style.VECTOR)
    a.arrow(P, O, color="accent", width=style.CURVE)
    a.right_angle(M, O, P)
    a.point(O, color="ink")
    a.label(O, "O", pos="below", gap=3)
    a.label(M, "M", pos="above left", gap=7)
    a.point(P, color="ink", r=2.6)
    a.label(P, "P", pos="below right", gap=4)
    a.label((XP / 2, D), r"g_\text{s} x/R", pos="above", gap=7)
    a.label((0, D / 2), r"g_\text{s} d/R", pos="left", gap=3)
    a.label((XP / 2, D / 2), r"g_\text{s} r/R", pos="below right", color="accent", gap=3)
    a.label((XP / 2, D), "x", pos="below", color="mutedtext", gap=6)
    a.label((0, D / 2), "d", pos="right", color="mutedtext", gap=3)
    a.label((XP * 0.42, D * 0.42), "r", pos="above left", color="mutedtext", gap=2)
    F = Frame(b, (0, 45), (-1.2, 1.1), (0, 0, 3.0, 2.0))
    F.axes(xlabel=r"t / \mathrm{min}", ylabel=r"x/R", xticks=[0, 10, 20, 30, 40], yticks=[-1, -0.5, 0, 0.5, 1],
           over=0.25, xlabelpos="below")
    for k, (pts, hh) in zip(DS, RUNS):
        col = "accent" if k == D else "muted"
        b.curve([F(t / 60, x / R) for t, x in pts[::30]] + [F(pts[-1][0] / 60, pts[-1][1] / R)], color=col,
                width=style.CURVE if k == D else style.VECTOR)
        lab = "d = 0" if k == 0 else rf"d = {k:g}\,R"
        b.label(F(pts[-1][0] / 60, pts[-1][1] / R), lab, pos="right", color="accent" if k == D else "ink", gap=3)
    Tm = RUNS[0][0][-1][0] / 60
    b.path([F(Tm, -1.2), F(Tm, 1.1)], color="muted", width=style.CTRL, dash="dashed")
    b.label(F(Tm, 1.1), rf"{Tm:.1f}\ \mathrm{{min}}", pos="above", gap=2)
