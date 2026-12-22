"""F3, Chapter 8, fig:ith-circle-circulation. The flow on a turntable, its circulation around the rim and its curl.

A top view of a turntable of radius R = 0.15 m (drawn in centimetres) that turns at 33 1/3 turns per minute,
omega = 3.4907 rad/s. Arrows of v = omega (-y, x) on a grid of step 3 cm inside the disc, from 4 cm to 13 cm from the
centre, each centred on its point, with the length 5.5 cm per m/s (a key arrow gives 0.5 m/s): the speed grows in
proportion to the distance from the centre. The rim is in the accent with four arrows, counterclockwise. A small
paddle wheel off the centre, at (7.5, -6.5) cm, has a curved arrow: it turns at omega. The labels give the rim speed
omega R = 0.524 m/s, the circulation 2 pi omega R^2 = 0.4935 m^2/s and the curl 2 omega = 6.981 1/s. Asserted:
omega R = 0.5236 m/s; the circulation by the trapezoid rule around the rim equals 2 pi omega R^2 = 0.4935 m^2/s to
1e-12; 2 omega = 6.981; pi R^2 = 0.07069 m^2, and the curl times the area is the circulation; the curl by central
differences at the paddle wheel is 2 omega.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style

R, OMEGA = 0.15, 3.4907
assert abs(OMEGA - 2 * math.pi * (100 / 3) / 60) < 1e-4


def v(x, y):
    return OMEGA * np.array([-y, x])


assert round(OMEGA * R, 4) == 0.5236 and round(OMEGA * R, 3) == 0.524
_t = np.linspace(0.0, 2 * math.pi, 401)[:-1]
_rim = R * np.stack([np.cos(_t), np.sin(_t)], axis=1)
_tan = R * np.stack([-np.sin(_t), np.cos(_t)], axis=1)
GAMMA = float(np.mean(np.sum(v(_rim[:, 0], _rim[:, 1]).T * _tan, axis=1))) * 2 * math.pi
assert abs(GAMMA - 2 * math.pi * OMEGA * R ** 2) < 1e-12 and round(GAMMA, 4) == 0.4935
CURL = 2 * OMEGA
assert round(CURL, 3) == 6.981
assert round(math.pi * R ** 2, 5) == 0.07069 and abs(CURL * math.pi * R ** 2 - GAMMA) < 1e-12
PADDLE = np.array([7.5, -6.5])                     # cm
_h, (_px, _py) = 1e-4, PADDLE / 100
_curl = ((v(_px + _h, _py)[1] - v(_px - _h, _py)[1]) - (v(_px, _py + _h)[0] - v(_px, _py - _h)[0])) / (2 * _h)
assert abs(_curl - CURL) < 1e-6

K = 5.5                                            # cm of the drawing per m/s
RC = 100 * R                                       # the radius in cm

ALT = ("A turntable seen from above: a disc of radius 0.15 m with its centre marked. Arrows on a grid inside the disc "
       "show the velocity of the surface; they run counterclockwise round the centre, short near the centre and "
       "longer toward the rim, in proportion to the distance. The rim is drawn in the accent colour with arrows "
       "counterclockwise. Off the centre a small paddle wheel with four vanes has a curved arrow round it: it turns "
       "at omega. Beside the disc: the rim speed 0.524 m/s, the circulation Gamma = 2 pi omega R squared = 0.4935 "
       "square metres per second, the curl 2 omega = 6.981 per second, and a key arrow of 0.5 m/s.")


@figure("f3-08-circle-circulation", size=(WIDE, 2.4), alt=ALT)
def circle_circulation(c):
    c.circle((0, 0), RC, color="accent", width=style.CURVE)
    for a in (40, 130, 220, 310):
        t = math.radians(a)
        p = RC * np.array([math.cos(t), math.sin(t)])
        d = np.array([-math.sin(t), math.cos(t)])
        c.arrow(p - 0.4 * d, p + 0.6 * d, color="accent", width=style.CURVE)
    for x in np.arange(-12.0, 12.1, 3.0):
        for y in np.arange(-12.0, 12.1, 3.0):
            r = math.hypot(x, y)
            if r < 4.0 or r > 13.0 or math.dist((x, y), PADDLE) < 3.0:
                continue
            w = K * v(x / 100, y / 100)
            c.arrow((x - w[0] / 2, y - w[1] / 2), (x + w[0] / 2, y + w[1] / 2), color="ink", width=style.VECTOR)
    c.point((0, 0), color="ink", r=1.4)
    # the paddle wheel: a hub, four vanes and a curved arrow counterclockwise
    c.circle(tuple(PADDLE), 0.35, color="ink", width=style.VECTOR, fill="white")
    for a in (20, 110, 200, 290):
        t = math.radians(a)
        c.segment(PADDLE + 0.35 * np.array([math.cos(t), math.sin(t)]),
                  PADDLE + 1.5 * np.array([math.cos(t), math.sin(t)]), color="ink", width=style.CURVE)
    arc = np.array([PADDLE + 2.1 * np.array([math.cos(t), math.sin(t)]) for t in np.radians(np.linspace(-60, 75, 30))])
    c.path(arc, color="ink", width=style.VECTOR, arrow="->")
    c.segment(PADDLE + (1.6, -2.4), PADDLE + (3.7, -5.6), color="muted", width=style.CONSTR)
    c.text(PADDLE + (3.7, -5.6), "turns at $\\omega$", pos="below right", gap=1)
    x0 = 18.0
    c.text((x0, 11.0), "rim speed $\\omega R = 0.524$ m/s", pos="right", gap=0)
    c.label((x0, 6.5), "\\Gamma = 2\\pi\\omega R^2 = 0.4935\\ \\mathrm{m^2/s}", pos="right", gap=0, color="accent")
    c.text((x0, 2.0), "curl $= 2\\omega = 6.981$ 1/s", pos="right", gap=0)
    c.text((x0, -2.5), "$R = 0.15$ m, $\\omega = 3.4907$ rad/s", pos="right", gap=0, color="muted")
    c.arrow((x0, -7.0), (x0 + K * 0.5, -7.0), color="ink", width=style.VECTOR)
    c.label((x0 + K * 0.5, -7.0), "0.5\\ \\mathrm{m/s}", pos="right", gap=3)
