"""M2, Chapter 1, fig:sho-physical-pendulum. A metre ruler on a nail (ex:sho-ruler), and its period against d.

(a) A uniform ruler of length 1 m hangs on a nail through a hole 1 cm from one end, so that d = 0.49 m, turned by
theta = 15 degrees from the vertical. Its weight acts at the centre of mass. Drawn to scale. (b) T(d) = 2 pi
sqrt((d^2 + rg^2)/(g d)) with rg^2 = L^2/12 for L = 1 m, from @eq:sho-physical-pendulum. The hollow dot is the
shortest period, at d = rg = 0.289 m; the filled dot is the hole of the example, at d = 0.49 m.
"""

import math

from _m2_01 import G

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LR = 1.0                 # m, the length of the ruler
RG2 = LR * LR / 12       # m^2, its radius of gyration squared about the centre of mass
D = 0.49                 # m, from the nail to the centre of mass
S = 2.5                  # drawing units per metre in (a)
TH = math.radians(15)


def period(d):
    return 2 * math.pi * math.sqrt((d * d + RG2) / (G * d))


# The numbers of ex:sho-ruler.
assert abs(period(D) - 1.63) < 0.005
assert abs(math.sqrt(RG2) - 0.289) < 0.0005
assert abs(period(math.sqrt(RG2)) - 1.52) < 0.005

ALT = ("(a) A ruler hangs from a nail through a hole near its upper end and is turned a little from a dashed vertical "
       "line through the nail, by the angle theta. The centre of mass, marked by a circle in four quarters, is at "
       "the distance d from the nail along the ruler. An arrow m g points down from the centre of mass. (b) A graph "
       "of the period in seconds against d in metres, from 0 to 0.5. The curve falls steeply from the top left, "
       "reaches its lowest value of about 1.52 seconds at d equal to r g, marked with a hollow dot, and rises slowly "
       "after it. A filled dot at d = 0.49 metres and about 1.63 seconds marks the hole of the example.")


@figure("m2-01-physical-pendulum", size=(FULL, 2.6), panels=2, ratios=(0.8, 1.2), share=False, alt=ALT)
def physical(a, b):
    nail = (0.0, 0.0)
    u = (math.sin(TH), -math.cos(TH))           # down along the ruler
    n = (math.cos(TH), math.sin(TH))            # across it

    def at(s, t=0.0):
        """The point s metres along the ruler from the nail and t drawing units across it."""
        return (nail[0] + S * s * u[0] + t * n[0], nail[1] + S * s * u[1] + t * n[1])

    a.segment((0.0, 0.25), (0.0, -S * LR - 0.1), color="muted", width=style.CTRL, dash="dashed")
    mid = at(LR / 2 - 0.01)
    ph.block(a, mid, S * LR, 0.14, angle=math.degrees(TH) - 90, fill="ink")
    for k in range(1, 10):
        a.segment(at(k / 10 - 0.01, 0.07), at(k / 10 - 0.01, 0.0), color="ink", width=style.CONSTR)
    a.circle(nail, 0.03, color=None, fill="ink")
    cm = at(D)
    ph.cm_mark(a, cm, r=0.08)
    ph.force(a, cm, (0.0, -0.8), "mg", kind="weight", pos="left")
    a.segment(at(0, 0.3), at(D, 0.3), color="ink", width=style.CTRL, arrow="<->")
    a.label(at(D / 2, 0.3), "d", pos="right", gap=2)
    a.angle(nail, (0.0, -1.0), cm, r=40)
    a.label((0.0, -0.62), "\\theta", pos="left", gap=2)
    a.caption = "a ruler on a nail"

    f = ph.Frame(b, (0, 0.5), (1.4, 2.8), box=(0, 0, 4.2, 2.4))
    f.axes("d", "T", xunit="m", yunit="s", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5], yticks=[1.4, 1.8, 2.2, 2.6])
    f.curve(period, 0.045, 0.5, color="ink")
    rg = math.sqrt(RG2)
    b.point(f(rg, period(rg)), "d = r_\\mathrm{g}", pos="above", hollow=True, r=2.2)
    b.point(f(D, period(D)), r=2.2)
    b.caption = "the period"
