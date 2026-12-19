"""M1, Chapter 6, fig:cyclist-power-vs-v. (a) The free-body diagram of a cyclist at constant velocity on a level
road: the weight F_g, the normal forces F_N of the road on the wheels, the forward force f of the road on the rear
tyre, the drag F_D and the rolling resistance F_r. The arrows are not to scale. (b) The power
P = (C_rr m g + 1/2 rho C_D A v^2) v against v for m = 80 kg, C_D A = 0.40 m^2, rho = 1.2 kg/m^3, C_rr = 0.005;
the drag part is dashed and the rolling part dotted. The marks are the numbers of ex:cyclist-power."""

import math

from _m1_06 import Frame, roots

from phb.figlib import FULL, figure, style, tint

M, CDA, RHO, CRR, G = 80.0, 0.40, 1.2, 0.005, 9.81


def drag(v):
    return 0.5 * RHO * CDA * v ** 3


def roll(v):
    return CRR * M * G * v


def P(v):
    return drag(v) + roll(v)


V200 = roots(lambda v: P(v) - 200.0, 1.0, 13.0)[0]
assert abs(P(10.0) - 279.24) < 0.01 and abs(V200 - 8.83) < 0.01
assert abs(drag(10.0) / P(10.0) - 0.86) < 0.005

ALT = ("(a) A bicycle with a rider seen from the side, moving to the right. Arrows show the weight down from the "
       "centre of mass, a normal force up at each wheel, the forward force f of the road at the rear wheel, the "
       "rolling resistance back at the front wheel and the drag back from the back of the rider. (b) A graph of "
       "power in watts against speed in metres per second up to 13. The total power curve bends up like a cube: "
       "about 280 W at 10 m/s. A dashed curve, the drag part, lies close below it at high speed; a dotted straight "
       "line, the rolling part, stays below 60 W. Helper lines mark 200 W at 8.8 m/s.")


def bike(c, x, y, r=0.42):
    """A bicycle and rider with the rear contact at (x, y). Returns the points used by the forces."""
    rear, front = (x, y + r), (x + 1.35, y + r)
    for w in (rear, front):
        c.circle(w, r, color="ink", width=style.VECTOR)
    seat, bar = (x + 0.45, y + r + 0.62), (x + 1.2, y + r + 0.68)
    crank = (x + 0.6, y + r)
    c.path([rear, crank, seat, rear], color="ink", width=style.VECTOR)
    c.path([crank, (x + 1.1, y + r + 0.55), seat], color="ink", width=style.VECTOR)
    c.path([(x + 1.1, y + r + 0.55), front], color="ink", width=style.VECTOR)
    c.path([(x + 1.1, y + r + 0.55), bar], color="ink", width=style.VECTOR)
    hip, shoulder = (seat[0] - 0.02, seat[1] + 0.08), (x + 0.95, y + r + 1.2)
    c.path([hip, shoulder], color="ink", width=style.CURVE)
    c.path([shoulder, (x + 1.15, y + r + 0.95), bar], color="ink", width=style.CURVE)
    c.path([hip, (x + 0.85, y + r + 0.35), (crank[0] + 0.12, crank[1] - 0.12)], color="ink", width=style.CURVE)
    c.circle((shoulder[0] + 0.16, shoulder[1] + 0.12), 0.11, color="ink", width=style.VECTOR,
             fill=tint("muted", 0.8))
    return {"rear": (x, y), "front": (x + 1.35, y), "cm": (x + 0.75, y + r + 0.7),
            "back": (0.5 * (hip[0] + shoulder[0]) - 0.02, 0.5 * (hip[1] + shoulder[1]) + 0.05)}


@figure("m1-06-cyclist-power-vs-v", size=(FULL, 2.8), alt=ALT)
def cyclist(c):
    c.segment((-0.6, 0.0), (2.6, 0.0), color="ink", width=style.VECTOR)
    q = bike(c, 0.3, 0.0)
    c.point(q["cm"], r=2.0)
    c.arrow((0.3, 2.75), (1.2, 2.75), color="muted", width=style.VECTOR, label=r"\mathbf{v}", pos="right")
    cm = q["cm"]
    c.arrow(cm, (cm[0], cm[1] - 0.6), color="accent", width=style.CURVE)
    c.label((cm[0], cm[1] - 0.3), r"\mathbf{F}_g", pos="left", color="accent", halo=True)
    for k in ("rear", "front"):
        c.arrow(q[k], (q[k][0], q[k][1] + 0.5), color="accent", width=style.CURVE)
    c.label((q["front"][0], q["front"][1] + 0.5), r"\mathbf{F}_N", pos="right", color="accent")
    c.arrow(q["rear"], (q["rear"][0] + 0.45, q["rear"][1]), color="accent", width=style.CURVE, label=r"\mathbf{F}_f",
            pos="below")
    c.arrow(q["front"], (q["front"][0] - 0.28, q["front"][1]), color="accent", width=style.CURVE,
            label=r"\mathbf{F}_r", pos="below")
    c.arrow(q["back"], (q["back"][0] - 0.6, q["back"][1]), color="accent", width=style.CURVE,
            label=r"\mathbf{F}_D", pos="left")
    c.text((-0.6, 3.6), "(a)", pos="right")
    f = Frame(c, (0, 13), (0, 600), (3.9, 0, 8.9, 3.2))
    f.axes(xlabel=r"v\ (\mathrm{m/s})", ylabel=r"P\ (\mathrm{W})", xticks=(2, 4, 6, 8, 10, 12),
           yticks=(100, 200, 300, 400, 500, 600), xat=0, yat=0)
    c.curve(f.fn(P, 0, 12.4), color="accent")
    c.curve(f.fn(drag, 0, 12.6), color="ink", dash="dashed")
    c.curve(f.fn(roll, 0, 13), color="ink", dash="dotted")
    c.text(f(12.4, P(12.4)), "total", pos="left", size="footnotesize")
    c.text(f(12.6, drag(12.6)), "drag", pos="right", size="footnotesize")
    c.text(f(13, roll(13)), "rolling", pos="above left", size="footnotesize")
    c.helper(f(0, 200), f(V200, 200))
    c.helper(f(V200, 200), f(V200, 0))
    c.point(f(V200, 200), color="accent")
    c.point(f(10, P(10)), color="accent")
    c.text((3.0, 3.6), "(b)", pos="right")
