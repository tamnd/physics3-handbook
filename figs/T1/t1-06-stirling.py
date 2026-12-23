"""T1, Chapter 6, fig:eng-stirling. A toy Stirling engine, and the ideal Stirling cycle of ex:eng-toy.

(a) The toy engine of _t1_06 on a mug of hot water, in cross-section and not to scale. (b) The ideal cycle of the
toy: air between 80 and 82 cm^3, n = p V/(R T) with p = 101 kPa, V = 82 cm^3 and T = 318 K, the mean of the plates,
so n = 3.13e-3 mol; T_c = 293 K and T_h = 343 K. The corners: 1 at 82 cm^3 and T_c, 93.1 kPa; 2 at 80 cm^3 and
T_c, 95.4 kPa; 3 at 80 cm^3 and T_h, 111.7 kPa; 4 at 82 cm^3 and T_h, 108.9 kPa. The work, the shaded area, is
n R (T_h - T_c) ln(82/80) = 0.0322 J. Asserted: n, the four pressures, and the work both from eq:eng-stirling-work
and by the trapezoid rule on the two isotherms.
"""

import math

from _t1_06 import HOT, R, mid_arrow, toy, vessel

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

VMIN, VMAX, TC, TH = 80e-6, 82e-6, 293.0, 343.0
N = 101e3 * VMAX / (R * 318.0)
P = lambda v, t: N * R * t / (v * 1e-6) / 1e3      # kPa, with v in cm^3
W = N * R * (TH - TC) * math.log(VMAX / VMIN)


def area(k=2000):
    h = (VMAX - VMIN) * 1e6 / k
    vs = [80 + i * h for i in range(k + 1)]
    return sum(0.5 * h * ((P(a, TH) - P(a, TC)) + (P(b, TH) - P(b, TC))) for a, b in zip(vs, vs[1:])) * 1e-3


assert round(N, 5) == 0.00313 and round(W, 4) == 0.0322 and abs(area() - W) < 1e-6
assert [round(P(v, t), 1) for v, t in ((82, TC), (80, TC), (80, TH), (82, TH))] == [93.1, 95.4, 111.7, 108.9]

ALT = ("Two panels. (a) A toy Stirling engine in cross-section on a mug of hot water. A short can is closed by the hot "
       "plate below and the cold plate above. Inside, a foam displacer nearly fills it. A small power piston sits in "
       "a tube on the cold plate, and rods from it and from the displacer go up to the crank of a flywheel. (b) A p-V "
       "diagram of the ideal cycle: the pressure from 90 to 115 kilopascals against the volume from 79.5 to 82.5 "
       "cubic centimetres. Two isotherms, at 343 kelvins above and 293 kelvins below, join two vertical lines at 80 "
       "and 82 cubic centimetres. The loop runs clockwise, and its inside, the work, is shaded.")


@figure("t1-06-stirling", size=(FULL, 2.6), panels=2, alt=ALT)
def stirling(a, b):
    w = toy(a, 0.0, 0.0, turn=30.0)
    vessel(a, 0.0, 0.0, "mug", HOT)
    a.text(w["hot"], "hot plate", pos="right", gap=3)
    a.text(w["cold"], "cold plate", pos="right", gap=3)
    a.path([w["displacer"], (-1.0, w["displacer"][1])], color="ink", width=style.CTRL)
    a.text((-1.0, w["displacer"][1]), "displacer", pos="left", gap=2)
    a.path([w["piston"], (0.9, 0.95)], color="ink", width=style.CTRL)
    a.text((0.9, 0.95), "power piston", pos="right", gap=2)
    cx, cy = w["wheel"]
    a.text((cx - w["r"], cy), "flywheel", pos="left", gap=3)
    a.text((0.0, -0.5), "hot water", pos="center")
    a.caption = "the toy engine"
    f = ph.Frame(b, (79.5, 82.5), (90, 115), box=(0, 0, 2.2, 1.9))
    f.axes("V", "p", "cm^3", "kPa", xticks=[80, 81, 82], yticks=[90, 95, 100, 105, 110, 115], grid=True, over=0.12)
    vs = [80 + 2 * i / 100 for i in range(101)]
    hot = [(v, P(v, TH)) for v in vs]
    cold = [(v, P(v, TC)) for v in vs]
    b.region([f(*p) for p in cold + hot[::-1]], color="accent")
    for pts in (hot, cold, [(80, P(80, TC)), (80, P(80, TH))], [(82, P(82, TH)), (82, P(82, TC))]):
        b.path([f(*p) for p in pts], color="accent", width=style.CURVE)
    mid_arrow(b, f, (81.02, P(81.02, TC)), (80.98, P(80.98, TC)))
    mid_arrow(b, f, (80, P(80, TC)), (80, P(80, TH)))
    mid_arrow(b, f, (80.98, P(80.98, TH)), (81.02, P(81.02, TH)))
    mid_arrow(b, f, (82, P(82, TH)), (82, P(82, TC)))
    for v, t, k, pos in ((82, TC, "1", "below right"), (80, TC, "2", "below left"), (80, TH, "3", "above left"),
                         (82, TH, "4", "above right")):
        f.point(v, P(v, t), r=1.9, color="ink")
        b.label(f(v, P(v, t)), k, pos=pos)
    b.label(f(80.55, P(80.55, TH)), r"343\,\mathrm{K}", pos="above", gap=3)
    b.label(f(81.45, P(81.45, TC)), r"293\,\mathrm{K}", pos="above", gap=3)
    b.caption = "the ideal cycle"
