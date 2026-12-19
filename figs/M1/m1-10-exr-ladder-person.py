"""M1, Chapter 10, fig:exr-ladder-person and exr:ladder-person. A uniform ladder of 5.0 m and 15 kg at 65 degrees
against a smooth wall, with a person of 75 kg 3.0 m from the foot. The answers, from the torques about the foot:
N_w = 240 N, N_f = 883 N, f_f = 240 N, and the least mu_f = 0.272."""

import math

from _m1_10 import G, GROUND, add, dim, ground, mul, person, polar, wall

from phb.figlib import FULL, figure, style

LEN, TH, M_L, M_P, S_P = 5.0, 65.0, 15.0, 75.0, 3.0
T = math.radians(TH)
NW = (M_L * LEN / 2 + M_P * S_P) * G * math.cos(T) / (LEN * math.sin(T))
NF = (M_L + M_P) * G
assert round(NW) == 240 and round(NF) == 883 and round(NW / NF, 3) == 0.272
D = 0.5     # units of the drawing for each metre

ALT = ("A ladder leans at 65 degrees against a smooth wall on the right. A person stands on it 3.0 metres from the "
       "foot, measured along the ladder, which is 5.0 metres long.")


@figure("m1-10-exr-ladder-person", size=(FULL, 2.2), alt=ALT)
def ladder_person(c):
    dx, dy = LEN * D * math.cos(T), LEN * D * math.sin(T)
    xw = dx + 0.4
    foot, top = (xw - dx, 0.0), (xw, dy)
    ground(c, -0.3, xw, 0.0, step=0.2, depth=0.12, color=GROUND)
    wall(c, xw, 0.0, dy + 0.3, step=0.2, depth=0.12, side=1)
    u = polar(1, TH)
    n = polar(0.06, TH + 90)
    for o in (n, mul(-1, n)):  # each rail, cut at the floor and at the wall
        a = add(foot, o)
        t0, t1 = -a[1] / u[1], (top[0] - a[0]) / u[0]
        c.segment(add(a, mul(t0, u)), add(a, mul(t1, u)), color="ink", width=style.CURVE)
    k = 0.15
    while k < LEN * D:
        p = add(foot, mul(k, u))
        c.segment(add(p, n), add(p, mul(-1, n)), color="ink", width=style.CTRL)
        k += 0.25
    p = add(foot, mul(S_P * D, u))
    person(c, add(p, (-0.03, 0.0)), h=0.75, lean=0.1, arms="forward")
    c.angle(foot, (xw, 0.0), top, label="65^\\circ", r=18)
    dim(c, foot, p, "3.0\\,\\mathrm{m}", off=polar(0.3, TH + 90), pos="left")
    dim(c, foot, top, "5.0\\,\\mathrm{m}", off=polar(1.1, TH + 90), pos="left")
    c.text((xw + 0.12, dy), "smooth", pos="right", color="mutedtext")
