"""M1, Chapter 11, fig:summary-gravitation. The chapter on one page. (a) The field g(r) of the Earth from the centre
to four radii: PREM inside (_m1_11.prem_profile), with its peak of 10.7 m/s^2 at the core, and GM/r^2 outside. (b) The
potential of a uniform Earth, -GM(3R^2 - r^2)/(2R^3) inside and -GM/r outside, in the unit g_s R; a body escapes when
its energy is not below zero. (c) The torsion balance from above, which gives G and so the mass of the Earth."""

import math

from _m1_11 import PREM_A, Frame, ball, force, prem_profile

from phb.figlib import FULL, figure, style

RS, _, GS = prem_profile()
GSURF = GS[-1]
assert abs(max(GS) - 10.69) < 0.01

ALT = ("Three small panels. (a) The field of gravity against the distance from the centre of the Earth, up to four "
       "Earth radii: it grows from zero at the centre to a peak of 10.7 metres per second squared at the core, is "
       "about 9.8 at the surface, and falls as one over r squared outside. (b) The potential against the distance: "
       "lowest at the centre, minus 1.5 g s R, minus 1 at the surface, and rising toward zero, the level of escape. "
       "(c) A torsion balance seen from above: a rod with small balls, pulled round by two large balls.")


@figure("m1-11-summary-gravitation", size=(FULL, 1.9), panels=3, ratios=(1.0, 1.0, 0.7), share=False, alt=ALT)
def summary(a, b, c):
    F = Frame(a, (0, 4), (0, 12), (0, 0, 1.9, 1.5))
    F.axes(xlabel=r"r/R", ylabel=r"g / (\mathrm{m/s^2})", xticks=[0, 1, 2, 3, 4], yticks=[0, 5, 10], over=0.2)
    a.curve([F(r / PREM_A, g) for r, g in zip(RS[::20], GS[::20])] + [F(1, GSURF)], color="accent")
    a.curve(F.fn(lambda x: GSURF / x ** 2, 1, 4), color="accent")
    a.helper(F(1, 0), F(1, 12))
    a.label(F(2, GSURF / 4), r"\propto 1/r^2", pos="above right", size="small", gap=4)
    P = Frame(b, (0, 4), (-1.6, 0.3), (0, 0, 1.9, 1.5))
    P.axes(xlabel=r"r/R", ylabel=r"\Phi/(g_\text{s}R)", xticks=[0, 1, 2, 3, 4], yticks=[-1.5, -1, -0.5, 0],
           yticklabels=["-1.5", "-1", "-0.5", "0"], over=0.2)
    b.curve(P.fn(lambda x: -(3 - x * x) / 2, 0, 1), color="accent")
    b.curve(P.fn(lambda x: -1 / x, 1, 4), color="accent")
    b.helper(P(1, -1.6), P(1, 0.3))
    b.text(P(4, 0), "escape", pos="above left", size="small", color="mutedtext")
    th = math.radians(10)
    u, n = (math.cos(th), math.sin(th)), (-math.sin(th), math.cos(th))
    p, q = (0.8 * u[0], 0.8 * u[1]), (-0.8 * u[0], -0.8 * u[1])
    c.segment(q, p, color="ink", width=1.4)
    c.point((0, 0), color="ink")
    for s in (p, q):
        ball(c, s, 0.07, color="muted", k=0.5)
    for s, sg in ((p, 1), (q, -1)):
        ball(c, (s[0] + sg * 0.42 * n[0], s[1] + sg * 0.42 * n[1]), 0.24, color="accent", k=0.6)
        force(c, s, (sg * 0.2 * n[0], sg * 0.2 * n[1]))
    c.label((0, -0.8), r"G", pos="below", size="small")
