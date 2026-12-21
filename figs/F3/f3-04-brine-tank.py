"""F3, Chapter 4, fig:mul-brine-tank. The tank of salt water of @ex:mul-brine-tank, and its density against depth.

The tank has the base a = 2.0 m by b = 1.0 m and the water the depth H = 1.5 m; the density grows evenly with the
depth z below the surface, rho = rho_0 + (rho_1 - rho_0) z/H, from 1000 to 1100 kg/m^3. (a) The tank in the camera
of chapter 1 (x toward the lower left, y to the right, z of the drawing up), with the water in 6 bands of 0.25 m,
each shaded by its mean density: light at the top, darker at the bottom. The slab of the accent, from the depth 0.9 m
to 1.0 m, runs across the whole tank; its back edges are dashed. The depth axis points down. (b) The density against
the depth, with the depth down as in (a). The mass M = ab H (rho_0 + rho_1)/2 = 3150 kg and the depth of the centre
of mass 0.76190 m = 0.762 m are computed by Gauss-Legendre quadrature of the slabs ab rho dz (asserted); the middle
depth 0.75 m is dashed. The two depths differ by 0.012 m, less than the size of the dot.
"""

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

A, B, H, RHO0, RHO1 = 2.0, 1.0, 1.5, 1000.0, 1100.0
XG, WG = np.polynomial.legendre.leggauss(8)
ZS, WZ = H / 2 * (XG + 1), H / 2 * WG
RHO = RHO0 + (RHO1 - RHO0) * ZS / H
M = float(np.sum(WZ * A * B * RHO))
ZCM = float(np.sum(WZ * A * B * RHO * ZS)) / M
assert abs(M - 3150) < 1e-9 and abs(ZCM - 0.76190) < 5e-6 and round(ZCM, 3) == 0.762
assert round(ZCM - H / 2, 3) == 0.012
NB, TOP = 6, 1.75                                 # the bands of the shading; the height of the walls
ZA, DZ = 0.9, 0.1                                 # the slab of the accent: depths 0.9 m to 1.0 m

ALT = ("Two panels. (a) An open rectangular tank in space, with a base a by b, holding water to the depth H. The "
       "water is shaded in six horizontal bands, light at the top and darker toward the bottom. A thin horizontal "
       "slab across the whole tank, at the depth z below the surface and of the thickness d z, is in the accent "
       "colour; its back edges are dashed. A depth axis z points down from the surface at the left, with the marks "
       "0, z and H. (b) A graph with the depth z in metres from 0 at the top to 1.5 at the bottom, and the density "
       "rho in kilograms per cubic metre from 1000 to 1100 across the top. The density is a straight line from "
       "1000 at the surface to 1100 at the bottom. A dashed horizontal line marks the middle depth 0.75. An accent "
       "dot on the depth axis marks the centre of mass at 0.762, just below the dashed line.")


def h(z):
    """The height above the floor of the tank of the depth z below the surface."""
    return H - z


def fronts(z0, z1):
    """The two faces the camera sees, x = a and y = b, of the water between the depths z0 and z1."""
    return [[(A, 0, h(z1)), (A, B, h(z1)), (A, B, h(z0)), (A, 0, h(z0))],
            [(A, B, h(z1)), (0, B, h(z1)), (0, B, h(z0)), (A, B, h(z0))]]


@figure("f3-04-brine-tank", size=(FULL, 2.6), panels=2, ratios=(1.15, 1.0), share=False, view=(35, 22), alt=ALT)
def brine_tank(a, b):
    edges = np.linspace(0, H, NB + 1)
    for z0, z1 in zip(edges[:-1], edges[1:]):
        k = 0.93 - 0.3 * ((z0 + z1) / 2) / H
        for f in fronts(z0, z1):
            a.path(f, color=None, closed=True, fill=tint("muted", k), layer=0)
    a.path([(0, 0, H), (A, 0, H), (A, B, H), (0, B, H)], color="muted", width=style.CONSTR, closed=True,
           fill=tint("muted", 0.95), layer=0)
    for f in fronts(ZA, ZA + DZ):
        a.path(f, color="accent", width=style.CTRL, closed=True, fill=tint("accent", 0.45), layer=1)
    for p, q in (((0, 0), (A, 0)), ((0, 0), (0, B))):
        for z in (ZA, ZA + DZ):
            a.path([(*p, h(z)), (*q, h(z))], color="accent", width=style.CONSTR, dash="dashed")
    for p, q in (((0, 0, 0), (A, 0, 0)), ((0, 0, 0), (0, B, 0)), ((0, 0, 0), (0, 0, H))):
        a.path([p, q], color="muted", width=style.CONSTR, dash="dashed")
    a.path([(0, 0, H), (0, 0, TOP)], color="ink", width=style.CTRL)
    for p, q in (((A, 0), (A, B)), ((A, B), (0, B)), ((0, 0), (A, 0)), ((0, 0), (0, B))):
        a.path([(*p, TOP), (*q, TOP)], color="ink", width=style.VECTOR)
    for p, q in (((A, 0), (A, B)), ((A, B), (0, B))):
        a.path([(*p, 0), (*q, 0)], color="ink", width=style.VECTOR)
    for p in ((A, 0), (A, B), (0, B)):
        a.path([(*p, 0), (*p, TOP)], color="ink", width=style.VECTOR)
    a.label(a.P((A, B / 2, 0)), "b", pos="below left", gap=2)
    a.label(a.P((A / 2, B, 0)), "a", pos="below right", gap=2)
    left = a.P((A, 0, H))[0] - 0.35
    ys = {z: a.P((A, 0, h(z)))[1] for z in (0.0, ZA, ZA + DZ, H)}
    a.path([(left, ys[0.0]), (left, ys[H] - 0.45)], color="ink", width=style.AXIS, arrow="->")
    for z in (0.0, ZA, H):
        a.tick((left, ys[z]), (1, 0))
        a.construction((left + 0.06, ys[z]), (a.P((A, 0, h(z)))[0] - 0.04, ys[z]))
    a.label((left, ys[0.0]), "0", pos="left", gap=3)
    a.label((left, ys[ZA]), "z", pos="left", gap=3)
    a.label((left, ys[H]), "H", pos="left", gap=3)
    a.label((left, ys[H] - 0.45), "z", pos="right", gap=3)
    a.label(a.P((0, B, h(ZA + DZ / 2))), "\\mathrm{d}z", pos="right", gap=3)
    a.caption = "the tank"

    W, D = 2.0, 1.9                                  # the box of the graph in the drawing
    f = ph.Frame(b, (RHO0, RHO1), (0.0, H), box=(0, 0, W, -D))
    over = 0.25
    b.path([f(RHO0, 0), f(RHO1, 0) + (over, 0)], color="ink", width=style.AXIS, arrow="->", layer=0)
    b.path([f(RHO0, 0), f(RHO0, H) + (0, -over)], color="ink", width=style.AXIS, arrow="->", layer=0)
    for r in (1000, 1050, 1100):
        b.path([f(r, 0), f(r, H)], color="light", width=style.GRID, layer=0)
        b.tick(f(r, 0), (0, 1))
        b.label(f(r, 0), f"{r}", pos="above", size="footnotesize", gap=2.6, tick=True)
    for z in (0.5, 1.0, 1.5):
        b.path([f(RHO0, z), f(RHO1, z)], color="light", width=style.GRID, layer=0)
    for z, t in ((0.0, "0"), (0.5, "0.5"), (1.0, "1.0"), (1.5, "1.5")):
        b.tick(f(RHO0, z), (1, 0))
        b.label(f(RHO0, z), t, pos="left", size="footnotesize", gap=2.6, tick=True)
    b.label(f(RHO1, 0) + (over, 0), ph.quantity("\\rho", "kg/m^3"), pos="right", gap=3)
    b.label(f(RHO0, H) + (0, -over), ph.quantity("z", "m"), pos="below", gap=3)
    b.path(f.pts([RHO0, RHO1], [0.0, H]), color="ink", width=style.CURVE)
    b.segment(f(RHO0, H / 2), f(RHO1, H / 2), color="muted", width=style.CTRL, dash="dashed")
    b.label(f(RHO1, H / 2), "0.75", pos="right", gap=3, color="mutedtext")
    b.point(f(RHO0, ZCM), r=2.4, color="accent")
    b.label(f(RHO0, ZCM), "0.762", pos="left", gap=3.5, color="accent")
    b.caption = "the density"
