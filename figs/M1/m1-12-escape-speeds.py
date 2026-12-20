"""M1, Chapter 12, fig:escape-speeds. The circular speed and the escape speed against the distance from the centre.

v_c = sqrt(G M / r) and v_esc = sqrt(2 G M / r) = sqrt(2) v_c (eq:escape-circular), with G M of the Earth and of the
Sun (IAU 2015). (a) Around the Earth, r in thousands of km from the centre, with the Earth (R_E = 6378 km) shaded: the
International Space Station at r = 6795 km moves at 7.66 km/s, where the escape speed is 10.83 km/s, so it needs
3.17 km/s more. (b) Around the Sun, r in au: the Earth at 1 au moves at 29.8 km/s, where the escape speed is
42.1 km/s, so a probe needs 12.3 km/s more. The program computes these speeds and checks them against the text, with
the escape speed 11.18 km/s at the surface of the Earth.
"""

import math

from _m1_12 import AU, GM_E, GM_SUN, R_E

from phb.figlib import FULL, figure, style

R_ISS = 6.795e6


def vc(gm, r):
    return math.sqrt(gm / r) / 1e3          # km/s


VC_ISS, VE_ISS = vc(GM_E, R_ISS), math.sqrt(2) * vc(GM_E, R_ISS)
VC_1AU, VE_1AU = vc(GM_SUN, AU), math.sqrt(2) * vc(GM_SUN, AU)
assert abs(math.sqrt(2) * vc(GM_E, R_E) - 11.18) < 0.005
assert abs(VC_ISS - 7.66) < 0.005 and abs(VE_ISS - 10.83) < 0.005 and abs(VE_ISS - VC_ISS - 3.17) < 0.005
assert abs(VC_1AU - 29.8) < 0.05 and abs(VE_1AU - 42.1) < 0.05 and abs(VE_1AU - VC_1AU - 12.3) < 0.05

ALT = ("Two graphs of speed against distance from the centre, each with two falling curves: the circular speed v_c "
       "and, higher by a factor root 2, the escape speed. Left, around the Earth: a shaded band for the Earth, and at "
       "the space station, close outside it, dots at 7.66 and 10.83 km/s with an arrow of 3.17 km/s between them. "
       "Right, around the Sun: at the Earth, 1 au, dots at 29.8 and 42.1 km/s with an arrow of 12.3 km/s between them.")


def panel(c, gm, unit, x1, y1, xticks, yticks, xlabel, x0_curve, at, vlo, vhi, gap, name, ylab_at, where, frac=0.4):
    c.aspect = "auto"
    c.view(-0.08 * x1, 1.22 * x1, -0.1 * y1, 1.12 * y1)
    c.axes(0, x1, 0, 1.04 * y1, xlabel=xlabel, ylabel=r"v\ (\mathrm{km/s})", xticks=xticks, yticks=yticks,
           over=0.03 * x1)
    rmin_c = max(x0_curve, gm / (y1 * 1e3) ** 2 / unit)
    rmin_e = max(x0_curve, 2 * gm / (y1 * 1e3) ** 2 / unit)
    c.function(lambda x: vc(gm, x * unit), rmin_c, x1, n=300, color="ink", width=style.VECTOR)
    c.function(lambda x: math.sqrt(2) * vc(gm, x * unit), rmin_e, x1, n=300, color="accent", width=style.CURVE)
    x = ylab_at
    c.label((x, vc(gm, x * unit)), "v_c", pos="below left")
    c.label((x, math.sqrt(2) * vc(gm, x * unit)), r"v_\text{esc}", pos="above right", color="accent")
    c.segment((at, 0), (at, vlo), color="muted", width=style.CONSTR, dash="dashed")
    c.arrow((at, vlo), (at, vhi), color="accent", width=style.VECTOR, both=True)
    c.point((at, vlo), r=2.0)
    c.point((at, vhi), r=2.0, color="accent")
    c.label((at, vlo), f"{vlo:.{2 if vlo < 10 else 1}f}", pos=where[0])
    c.label((at, vhi), f"{vhi:.{2 if vhi < 20 else 1}f}", pos=where[1], color="accent")
    c.label((at, vlo + frac * (vhi - vlo)), rf"+{gap:.{2 if gap < 10 else 1}f}", pos=where[2], color="accent")
    c.label((at, 0), name, pos="above right", math=False, color="muted")


@figure("m1-12-escape-speeds", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def escape_speeds(pa, pb):
    re = R_E / 1e6
    pa.region([(0, 0), (re, 0), (re, 12), (0, 12)], color="muted", k=0.85)
    pa.label((re / 2, 0), "Earth", pos="below", math=False)
    panel(pa, GM_E, 1e6, 30, 12, (10, 20, 30), (4, 8, 12), r"r\ (10^3\ \mathrm{km})", re, R_ISS / 1e6,
          VC_ISS, VE_ISS, VE_ISS - VC_ISS, "ISS", 20, ("left", "above right", "left"))
    pa.caption = "around the Earth"
    pb.point((0, 0), r=2.6)
    pb.label((0, 0), "Sun", pos="above right", math=False)
    panel(pb, GM_SUN, AU, 2.0, 50, (0.5, 1, 1.5, 2), (20, 40), r"r\ (\mathrm{au})", 0.05, 1.0,
          VC_1AU, VE_1AU, VE_1AU - VC_1AU, "Earth", 1.6, ("below left", "above right", "right"), frac=0.25)
    pb.caption = "around the Sun"
