"""S15, Chapter 10, fig:rot-slowdown (ex:rot-fan), the still of the moving figure rot-slowdown. The angular velocity
of a fan against time: from 125.7 rad/s (1200 rpm) at the switch to zero at 8.0 s, a straight line of slope
-15.7 rad/s^2. A slope triangle from 2 s to 6 s (Delta t = 4.0 s, Delta omega = -62.8 rad/s), and the shaded area
under the line, the angle turned, 503 rad. The start numbers of rot-slowdown are _s15_10b.FAN_W0 and FAN_TSTOP.
"""

from _s15_10b import FAN_A, FAN_DTH, FAN_T1, FAN_T2, FAN_TSTOP, FAN_W0

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert f"{FAN_A * (FAN_T2 - FAN_T1):.1f}" == "-62.8" and f"{FAN_DTH:.0f}" == "503"


def w(t):
    return FAN_W0 + FAN_A * t


ALT = ("A graph of the angular velocity omega in radians per second, from 0 to 140, against the time t in seconds, "
       "from 0 to 9. A straight line falls from about 126 at time 0 to 0 at 8 seconds. The triangle under the line "
       "is shaded and marked delta theta equals 503 rad. Dashed lines make a slope triangle on the line between 2 "
       "and 6 seconds: the level side is marked delta t equals 4.0 s, and the upright side is marked delta omega "
       "equals minus 62.8 rad/s.")


@figure("s15-10-slowdown", size=(3.6, 1.9), alt=ALT)
def slowdown(c):
    f = ph.Frame(c, (0, 9), (0, 140), box=(0, 0, 2.9, 1.45))
    f.axes("t", r"\omega", "s", "rad/s", xticks=[0, 2, 4, 6, 8], yticks=[0, 40, 80, 120], over=(0.15, 0.12))
    c.polygon([tuple(f(0, 0)), tuple(f(0, FAN_W0)), tuple(f(FAN_TSTOP, 0))], fill="light", color="light",
              width=style.CONSTR)
    f.curve(w, 0, FAN_TSTOP, color="accent")
    y1, y2 = w(FAN_T1), w(FAN_T2)
    c.path([tuple(f(FAN_T1, y1)), tuple(f(FAN_T2, y1)), tuple(f(FAN_T2, y2))], color="ink", width=style.CTRL,
           dash="dashed")
    c.label(tuple(f((FAN_T1 + FAN_T2) / 2, y1)), r"\Delta t = 4.0\,\mathrm{s}", pos="above", gap=2)
    c.label(tuple(f(FAN_T2, (y1 + y2) / 2)), rf"\Delta\omega = {FAN_A * (FAN_T2 - FAN_T1):.1f}\,\mathrm{{rad/s}}",
            pos="right", gap=3)
    c.label(tuple(f(1.9, 28)), rf"\Delta\theta = {FAN_DTH:.0f}\,\mathrm{{rad}}", pos="center")
