"""F5, Chapter 3, fig:rts-hang. The hanging weight of the lab: the set-up and the angle against the pulling weight.

(a) A sketch at 2 inches to the metre: the weight m hangs from O on a string of length l = 0.500 m, drawn at the angle
for M = 100 g (29.6 degrees). A second string runs from it over the small pulley P, a distance d = 0.800 m from O at
the height of O, to the weight M. (b) theta against M for m = 200 g, l = 0.500 m and d = 0.800 m. Accent: the root of
eq:rts-hang (hang_angle of _f5_03, as HangAngle in examples/F5/roots). Dashed: atan(M/m), a horizontal pull. Hollow
dots with bars of +-1 degree: the simulated readings of TestLabReadings (LAB_READINGS of _f5_03), the predicted
angle with a random error of standard deviation 1 degree, rounded to 0.5 degree.
"""

import math

from _f5_03 import LAB_D, LAB_L, LAB_M, LAB_MASSES, LAB_READINGS, LAB_THETA, hang_angle

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

S = 2.0                                   # inches to the metre in the sketch
TH = hang_angle(LAB_M, LAB_L, 0.100, LAB_D)
assert f"{math.degrees(TH):.1f}" == "29.6" and max(abs(r - t) for r, t in zip(LAB_READINGS, LAB_THETA)) < 1.5


def theta(mm_g):
    return math.degrees(hang_angle(LAB_M, LAB_L, mm_g / 1000, LAB_D))


ALT = ("Two panels. Left: a sketch. A short hatched ceiling holds the point O. A string of length l runs down and "
       "to the right from O to a small ball labelled m. A dotted vertical line goes down from O, and an arc between "
       "it and the string is labelled theta. A dashed horizontal line from O to a pulley P on the right is labelled "
       "d. The pulley hangs from a hatched wall on the right. A second string runs from the ball up over the pulley "
       "and down to a block labelled M. Right: theta in degrees, from 0 to 80, against M in grams, from 0 to 270. An "
       "accent curve labelled root rises from 0, steeply at first and then more slowly, to about 70 degrees at "
       "250 g. A dashed curve labelled tan theta = M/m rises more slowly, to about 51 degrees at 250 g. Five hollow "
       "dots with short vertical bars, labelled simulated readings, at 50, 100, 150, 200 and 250 g, lie close to "
       "the accent curve.")


@figure("f5-03-hang", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def hang(a, b):
    o = (0.0, 0.0)
    p = (S * LAB_D, 0.0)
    w = (S * LAB_L * math.sin(TH), -S * LAB_L * math.cos(TH))
    ph.ceiling(a, -0.25, 0.25, 0.0)
    ph.wall(a, p[0] + 0.3, -0.18, 0.18, side="right")
    pul = ph.pulley(a, p, r=0.07, support=(p[0] + 0.3, 0.0), label="P")
    a.segment(o, (0.0, -S * LAB_L - 0.1), color="ink", width=style.CONSTR, dash="dotted")
    a.segment(o, p, color="ink", width=style.CONSTR, dash="dashed")
    a.label(((o[0] + p[0]) / 2, 0.0), "d", pos="above")
    ph.rope(a, [o, w])
    q = (p[0] + 0.07, -1.25)
    ph.rope_over(a, pul, w, q)
    ph.block(a, (q[0], q[1] - 0.12), w=0.24, h=0.24, label="M")
    ph.ball(a, w, r=0.06)
    a.label(w, "m", pos="below left", gap=5.0)
    a.label((w[0] / 2, w[1] / 2), "l", pos="left")
    a.angle(o, (0.0, -1.0), w, "\\theta", r=22)
    a.label(o, "O", pos="below left")
    a.caption = "the set-up"
    g = ph.Frame(b, (0, 275), (0, 82), box=(0, 0, 2.3, 1.7))
    g.axes("M", "\\theta", "g", "{}^\\circ", xticks=[0, 50, 100, 150, 200, 250], yticks=[0, 20, 40, 60, 80],
           grid=False)
    g.curve(theta, 0.5, 270, color="accent", width=style.CURVE, n=120)
    g.curve(lambda x: math.degrees(math.atan(x / 200)), 0, 270, color="ink", width=style.CURVE, dash="dashed")
    for mm, r in zip(LAB_MASSES, LAB_READINGS):
        b.segment(g(1000 * mm, r - 1), g(1000 * mm, r + 1), color="ink", width=style.CTRL)
        g.point(1000 * mm, r, r=1.8, hollow=True)
    b.text(g(120, theta(120)), "root", pos="above left", color="accent")
    b.label(g(200, 45), "\\tan\\theta = M/m", pos="below right")
    b.text(g(192, 63), "simulated readings", pos="left")
    b.caption = "angle against M"
