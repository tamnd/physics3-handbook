"""M1, Chapter 11, fig:plumb-line-tilt. The measured g on a round Earth that turns. (a) At the latitude lambda = 45 deg
the field of gravity g_0 points to the centre O, and the place has the centripetal acceleration omega^2 R cos(lambda)
toward the axis. The measured g = g_0 - omega^2 R cos(lambda) (as vectors) does not point to O, and a plumb line
along it meets the axis south of O. The centripetal acceleration is drawn 100 times too long. (b) The angle delta
between g and the line to the centre against the latitude, with omega = 7.292115e-5 rad/s, R_eq = 6.3781e6 m and
g_0 = GM_E/R_eq^2: largest, 0.099 deg, near 45 deg; omega^2 R_eq = 0.0339 m/s^2."""

import math

from _m1_11 import GM_E, R_EQ, Frame, earth

from phb.figlib import FULL, figure, style

OMEGA = 7.292115e-5                          # rad/s
G0 = GM_E / R_EQ ** 2                        # m/s^2, the field of a round Earth at its surface
AC = OMEGA ** 2 * R_EQ                       # m/s^2, the centripetal acceleration at the equator
assert round(AC, 4) == 0.0339


def tilt(lam):
    """The angle (deg) between the measured g and the line to the centre at the latitude lam (deg)."""
    l = math.radians(lam)
    return math.degrees(math.atan2(AC * math.sin(l) * math.cos(l), G0 - AC * math.cos(l) ** 2))


LAMS = [0.1 * i for i in range(901)]
DMAX = max(tilt(l) for l in LAMS)
LMAX = max(LAMS, key=tilt)
assert round(DMAX, 3) == 0.099 and round(DMAX, 1) == 0.1 and abs(LMAX - 45) < 0.5
assert tilt(0) == 0 and abs(tilt(90)) < 1e-12

EX = 100                                     # the factor by which panel (a) draws the centripetal acceleration
LAM = 45.0

ALT = ("(a) A cross-section of the Earth with its axis, and a point P at the latitude 45 degrees. At P an arrow g 0, "
       "the field of gravity, points to the centre O. A short arrow points from P to the axis: the centripetal "
       "acceleration, drawn 100 times too long. The measured g, the field minus the centripetal acceleration, points a "
       "little away from O, and its line meets the axis below O. (b) A graph of the angle between the measured g and "
       "the line to the centre against the latitude: zero at the equator and at the poles, and largest, 0.099 "
       "degrees, at 45 degrees.")


@figure("m1-11-plumb-line-tilt", size=(FULL, 2.4), panels=2, ratios=(0.9, 1.1), share=False, alt=ALT)
def plumb(a, b):
    O = (0.0, 0.0)
    earth(a, O, 1.0, k=0.85)
    a.view(-0.3, 1.12, -0.62, 1.12)
    a.path([(0, -0.62), (0, 1.12)], color="muted", width=style.CTRL, dash="dashed")
    a.text((0, 1.07), "axis", pos="right", size="small", color="mutedtext", gap=4)
    a.helper((-1.0, 0), (1.0, 0))
    l = math.radians(LAM)
    P = (math.cos(l), math.sin(l))
    a.helper(O, P)
    a.helper(P, (0, P[1]))
    a.label((0.24, P[1]), r"R\cos\lambda", pos="above", gap=3)
    a.angle(O, (1, 0), P, r=16)
    a.label((0.27 * math.cos(l / 2), 0.27 * math.sin(l / 2)), r"\lambda", pos="center")
    a.point(O, color="ink")
    a.label(O, "O", pos="below left", gap=3)
    L0 = 0.55                                # the drawing length of g_0
    Q = (P[0] - L0 * math.cos(l), P[1] - L0 * math.sin(l))
    s = EX * L0 * AC * math.cos(l) / G0      # the drawing length of the centripetal acceleration
    Q2 = (Q[0] + s, Q[1])
    a.arrow(P, Q, color="ink", width=style.VECTOR)
    a.arrow(P, (P[0] - s, P[1]), color="ink", width=style.VECTOR)
    a.arrow(Q, Q2, color="ink", width=style.CTRL, dash="dashed")
    a.arrow(P, Q2, color="accent", width=style.CURVE)
    # the plumb line along g meets the axis below O
    k = P[0] / (P[0] - Q2[0])
    hit = (0.0, P[1] + k * (Q2[1] - P[1]))
    assert hit[1] < 0
    a.path([Q2, hit], color="accent", width=style.CTRL, dash="dotted")
    a.point(hit, color="accent")
    a.point(P, color="ink", r=2.4)
    a.label(P, "P", pos="above right", gap=3)
    a.label((P[0] + 0.85 * (Q[0] - P[0]), P[1] + 0.85 * (Q[1] - P[1])), r"\mathbf{g}_0", pos="left", gap=4)
    a.label((P[0] + 0.35 * (Q2[0] - P[0]), P[1] + 0.35 * (Q2[1] - P[1])), r"\mathbf{g}", pos="right",
            color="accent", gap=3)
    a.label((P[0] - s, P[1]), r"\omega^2 R\cos\lambda", pos="below left", gap=3)
    a.angle(P, Q, Q2, r=50)
    t = 0.88                                 # the fraction of g where the arc of the angle delta meets it
    a.label((P[0] + t * (Q2[0] - P[0]), P[1] + t * (Q2[1] - P[1])), r"\delta", pos="right", gap=4)
    F = Frame(b, (0, 90), (0, 0.12), (0, 0, 2.9, 1.8))
    F.axes(xlabel=r"\lambda/{}^\circ", ylabel=r"\delta/{}^\circ", xticks=[0, 15, 30, 45, 60, 75, 90],
           yticks=[0, 0.02, 0.04, 0.06, 0.08, 0.1, 0.12], over=0.2, xlabelpos="below",
           yticklabels=["0", "0.02", "0.04", "0.06", "0.08", "0.10", "0.12"])
    b.curve(F.fn(tilt, 0, 90), color="accent")
    b.point(F(LMAX, DMAX), color="accent")
    b.label(F(LMAX, DMAX), rf"{DMAX:.3f}^\circ", pos="above", gap=4)
