"""M1, Chapter 8, fig:rolling-slope-fbd. A body of radius R rolls down a slope at the angle theta without slipping. The
forces on it: the weight Mg at the centre, the normal force F_N and the static friction F_f up the slope at the contact
point P. Drawn for a solid ball (beta = 0.4) at theta = 25 degrees, so F_f = (beta/(1 + beta)) Mg sin(theta) =
0.29 Mg sin(theta) (eq:rolling-friction) and F_N = Mg cos(theta)."""

import math

from _m1_08 import slope_ground, turn_arrow, wheel

from phb.figlib import WIDE, figure, style

TH = 25.0
BETA = 0.4
FF = BETA / (1 + BETA) * math.sin(math.radians(TH))     # in units of Mg
FN = math.cos(math.radians(TH))
assert abs(FF - 0.1208) < 1e-3

ALT = ("A slope that falls to the right at the angle theta. A ball rests on it and rolls down to the right, turning "
       "clockwise. Three forces act on it: the weight M g straight down from the centre, the normal force F N from "
       "the contact point P at right angles to the slope, and a short friction force F f from P up the slope.")


@figure("m1-08-rolling-slope-fbd", size=(WIDE, 2.2), alt=ALT)
def fbd(c):
    t = math.radians(TH)
    top, bot = (0.0, 2.5 * math.tan(t) + 0.3), (5.0, 0.3 - 2.5 * math.tan(t))
    slope_ground(c, top, bot)
    c.segment((bot[0] - 1.2, bot[1]), (bot[0] + 0.2, bot[1]), color="muted", width=style.CONSTR)
    c.angle(bot, top, (bot[0] - 1, bot[1]), label=r"\theta", r=18)
    ux, uy = math.cos(t), -math.sin(t)             # down the slope
    nx, ny = math.sin(t), math.cos(t)              # out of the slope
    s = 2.3
    R = 0.75
    p = (top[0] + s * ux, top[1] + s * uy)
    o = (p[0] + R * nx, p[1] + R * ny)
    wheel(c, o, R, kind="ball")
    c.point(o, r=1.3)
    turn_arrow(c, o, R + 0.22, 130, 50, color="ink", width=style.VECTOR)
    k = 1.6                                        # drawing units per Mg
    c.arrow(o, (o[0], o[1] - k), color="accent", width=style.CURVE, label=r"M\mathbf{g}", pos="right")
    c.arrow(p, (p[0] + k * FN * nx, p[1] + k * FN * ny), color="accent", width=style.CURVE,
            label=r"\mathbf{F}_N", pos="left", at=1.0)
    c.arrow(p, (p[0] - k * FF * ux, p[1] - k * FF * uy), color="accent", width=style.CURVE,
            label=r"\mathbf{F}_f", pos="above left", at=1.0)
    c.point(p, "P", pos="below left", r=1.4)
