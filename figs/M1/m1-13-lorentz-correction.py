"""M1, Chapter 13, fig:lorentz-correction. The part gamma - 1 by which the momentum of relativity, gamma m v, is larger
than m v (eq:lorentz-factor). (a) Against the speed v/c on log scales: the exact gamma - 1 and the approximation
v^2/2c^2 of a slow body lie on one line of slope 2. The points: a car at 30 m/s (5.0e-15), a GPS satellite at
3874 m/s (8.4e-11, the 7.21 microseconds a day of ex:gps-clocks), an electron at 0.1 c (0.00504) and the electron of
a television tube at 25 keV (v = 0.302 c, gamma = 1.0489). (b) On linear scales from 0 to c: the exact curve leaves
the approximation and rises without bound near c. The points: the television tube and an electron of 0.5 MeV in the
experiment of Bertozzi (gamma - 1 = K/mc^2 = 0.978, v = 0.863 c). gamma - 1 = expm1(-log1p(-b^2)/2), so that the
small values have no rounding error."""

import math

from phb.figlib import FULL, figure, style

from _m1_13 import C_LIGHT, GPS_V, Frame

ALT = ("Two graphs of gamma minus 1 against the speed as a part of the speed of light. Left, both on logarithmic "
       "scales, the speed from 10 to the minus 8 to 1: gamma minus 1 and v squared over 2 c squared lie on one "
       "straight line, with points for a car near 10 to the minus 15, a GPS satellite near 10 to the minus 10, an "
       "electron at 0.1 c and the electron of a television tube. Right, on linear scales from 0 to 1: the solid "
       "curve of relativity stays near the dashed curve v squared over 2 c squared up to about 0.3, then bends up "
       "and rises without bound near the dashed line at 1. Points mark the television tube and an electron of "
       "Bertozzi at 0.86 c.")


def gm1(b):
    """gamma - 1 at the speed b = v/c, with no loss of digits for small b."""
    return math.expm1(-0.5 * math.log1p(-b * b))


MC2 = 511.0      # keV, the rest energy of the electron


def speed(k):
    """v/c of an electron of kinetic energy k keV."""
    return math.sqrt(1 - 1 / (1 + k / MC2) ** 2)


B_CAR = 30.0 / C_LIGHT
B_GPS = GPS_V / C_LIGHT
B_TV, B_BZ = speed(25), speed(500)
assert abs(B_CAR - 1.0e-7) < 0.005e-7 and abs(gm1(B_CAR) - 5.0e-15) < 0.05e-15
assert abs(GPS_V - 3874) < 0.5 and abs(gm1(B_GPS) * 86400e6 - 7.21) < 0.005
assert abs(gm1(0.1) + 1 - 1.00504) < 0.000005
assert abs(B_TV - 0.302) < 0.0005 and abs(gm1(B_TV) - 0.0489) < 0.00005
assert abs(B_BZ - 0.86) < 0.005
LOG = [(B_CAR, "\\text{car}", "above left", None), (B_GPS, "\\text{GPS}", "above left", None),
       (0.1, "0.1\\,c", "left", (-2.4, -3.3)), (B_TV, "\\text{TV tube}", "left", (-2.4, -0.7))]
LIN = [(B_TV, "\\text{TV tube}", "above left"), (B_BZ, "\\text{Bertozzi}", "left")]
YMAX = 3.0
B_TOP = math.sqrt(1 - 1 / (1 + YMAX) ** 2)     # where gamma - 1 reaches the top of (b)


@figure("m1-13-lorentz-correction", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def correction(a, b):
    f = Frame(a, (-8, 0), (-16, 0), (0.0, 0.0, 3.6, 3.0))
    f.axes(xlabel="v/c", ylabel="\\gamma - 1", xticks=[-8, -6, -4, -2, 0],
           xticklabels=["10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1"], yticks=[-16, -12, -8, -4, 0],
           yticklabels=["10^{-16}", "10^{-12}", "10^{-8}", "10^{-4}", "1"], xat=-16)
    xs = [-8 + 8 * i / 400 for i in range(400)]
    a.curve([f(x, math.log10(gm1(10 ** x))) for x in xs])
    a.label(f(-4.0, math.log10(gm1(1e-4))), "\\gamma - 1 \\approx v^2/2c^2", pos="below right", gap=4)
    for v, lab, pos, end in LOG:              # the two top dots get leader lines to the left
        p = f(math.log10(v), math.log10(gm1(v)))
        if end:
            q = f(*end)
            a.segment(p, q, color="muted", width=style.CONSTR)
        a.point(p, color="accent", r=2.0)
        a.label(q if end else p, lab, pos=pos, gap=3)
    a.caption = "log scales"
    g = Frame(b, (0, 1), (0, YMAX), (0.0, 0.0, 3.6, 3.0))
    g.axes(xlabel="v/c", ylabel="\\gamma - 1", xticks=[0, 0.25, 0.5, 0.75, 1],
           xticklabels=["0", "0.25", "0.5", "0.75", "1"], yticks=[1, 2, 3])
    b.path([g(1, 0), g(1, YMAX)], color="ink", width=style.CTRL, dash="dashed")
    b.curve(g.fn(lambda x: x * x / 2, 0, 1, 200), color="ink", width=style.VECTOR, dash="dashed")
    b.label(g(1.0, 0.5), "v^2/2c^2", pos="right", gap=3)
    b.curve(g.fn(gm1, 0, B_TOP, 400))
    b.label(g(0.94, 2.2), "\\text{relativity}", pos="left", gap=6, color="accent")
    for v, lab, pos in LIN:
        p = g(v, gm1(v))
        b.point(p, color="accent", r=2.0)
        b.label(p, lab, pos=pos, gap=3)
    b.caption = "linear scales"
