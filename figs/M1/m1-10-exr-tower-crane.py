"""M1, Chapter 10, fig:exr-tower-crane and exr:tower-crane. A tower crane: a counterweight of 15 t at 10 m on the left
of the tower, a jib of 5.0 t with its centre of gravity at 18 m on the right, and a load on the hook at the distance d.
The program checks the numbers of the solution: 60 t m (588.6 kN m) with no load, and the largest loads 3.0 t at 40 m
and 6.0 t at 20 m. The load is drawn at d = 30 m, and the weights are not to scale."""

from _m1_10 import G, WEIGHT, cg_mark, dim, force, ground

from phb.figlib import FULL, figure, style, tint

MC, XC, MJ, XJ = 15.0, 10.0, 5.0, 18.0          # t, m
T0 = MC * XC - MJ * XJ                          # t m, toward the counterweight
assert abs(T0 - 60.0) < 1e-12 and abs(T0 * 1000 * G / 1000 - 588.6) < 0.05
LMAX = {d: 2 * T0 / d for d in (40.0, 20.0)}
assert abs(LMAX[40.0] - 3.0) < 1e-12 and abs(LMAX[20.0] - 6.0) < 1e-12
S = 0.06      # units of the drawing for each metre
D = 30.0      # the hook in the drawing

ALT = ("A tower crane. A tall lattice tower stands on the ground. At its top a long jib reaches to the right and a "
       "short counter-jib to the left. A block, the counterweight, hangs under the counter-jib 10 metres from the "
       "tower. A mark on the jib 18 metres from the tower shows its centre of gravity. A load hangs from a hook on the "
       "jib at the distance d. Arrows point down at the counterweight, the centre of gravity of the jib, and the "
       "load.")


@figure("m1-10-exr-tower-crane", size=(FULL, 2.4), alt=ALT)
def crane(c):
    h = 1.9
    w = 0.14
    ground(c, -1.2, 3.2, 0.0, step=0.2, depth=0.1)
    c.polygon([(-w, 0.0), (w, 0.0), (w, h), (-w, h)], fill=None, color="ink", width=style.VECTOR)
    y = 0.0
    while y < h - 0.01:                          # the lattice
        c.segment((-w, y), (w, y + 0.2), color="ink", width=style.CTRL)
        c.segment((w, y + 0.2), (-w, y + 0.4), color="ink", width=style.CTRL)
        y += 0.4
    c.polygon([(-12.5 * S, h), (45 * S, h), (45 * S, h + 0.08), (-12.5 * S, h + 0.08)], fill=tint("ink", 0.85),
              color="ink", width=style.VECTOR)
    c.polygon([(-w, h + 0.08), (w, h + 0.08), (0.0, h + 0.45)], fill=None, color="ink", width=style.VECTOR)
    for x in (-12.5 * S, 45 * S):
        c.segment((0.0, h + 0.45), (x, h + 0.08), color="ink", width=style.CTRL)
    xc = -XC * S
    c.polygon([(xc - 0.13, h - 0.3), (xc + 0.13, h - 0.3), (xc + 0.13, h), (xc - 0.13, h)], fill=tint("ink", 0.6),
              color="ink", width=style.VECTOR)
    force(c, (xc, h - 0.3), (0, -0.5), "15\\,\\mathrm{t}", color=WEIGHT, pos="left")
    cg_mark(c, (XJ * S, h + 0.04), r=0.045)
    force(c, (XJ * S, h), (0, -0.3), "5.0\\,\\mathrm{t}", color=WEIGHT, pos="right")
    xd = D * S
    c.segment((xd, h), (xd, h - 0.9), color="ink", width=style.CTRL)
    c.polygon([(xd - 0.12, h - 0.9), (xd + 0.12, h - 0.9), (xd + 0.12, h - 1.12), (xd - 0.12, h - 1.12)],
              fill=tint("ink", 0.75), color="ink", width=style.VECTOR)
    force(c, (xd, h - 1.12), (0, -0.4), None, color=WEIGHT)
    c.text((xd + 0.15, h - 1.01), "load", pos="right")
    yd = h + 0.62
    for x in (xc, XJ * S, xd):
        c.segment((x, h + 0.1), (x, yd + 0.05), color="muted", width=style.CONSTR, dash="dotted")
    c.segment((0.0, h + 0.45), (0.0, yd + 0.05), color="muted", width=style.CONSTR, dash="dotted")
    dim(c, (xc, yd), (0.0, yd), "10\\,\\mathrm{m}", off=(0, 0), pos="above")
    dim(c, (0.0, yd), (XJ * S, yd), "18\\,\\mathrm{m}", off=(0, 0), pos="above")
    dim(c, (0.0, yd + 0.4), (xd, yd + 0.4), "d", off=(0, 0), pos="above")
    c.segment((xd, yd), (xd, yd + 0.45), color="muted", width=style.CONSTR, dash="dotted")
    c.segment((0.0, yd), (0.0, yd + 0.45), color="muted", width=style.CONSTR, dash="dotted")
