"""M1, Chapter 11, fig:moon-falls. One minute of the path of the Moon, and its fall from the straight line in that
minute: 4.9 m, the same as the fall of an apple in its first second. Not to scale: the angle of one minute is drawn
35 degrees wide."""

import math

from _m1_11 import G_SURF, R_MOON_ORBIT, T_MOON, ball, earth, moon_acceleration

from phb.figlib import FULL, figure, style, tint

A_MOON = moon_acceleration()
FALL_MOON = 0.5 * A_MOON * 60.0 ** 2          # m, the fall in one minute
FALL_APPLE = 0.5 * G_SURF * 1.0 ** 2          # m, the fall in one second
assert round(FALL_MOON, 1) == 4.9 and round(FALL_APPLE, 1) == 4.9
# The true angle of one minute is tiny: 2 pi * 60 s / T = 0.0091 degrees.
assert abs(math.degrees(2 * math.pi * 60 / T_MOON) - 0.0091) < 1e-4
assert abs(R_MOON_ORBIT / 6.371e6 - 60.3) < 0.1

ALT = ("Left: the Earth and an arc of the orbit of the Moon around it, not to scale. From the Moon a dashed straight "
       "line goes off along the tangent: the path without gravity. After one minute the Moon is on the arc, below "
       "the straight line, and the gap between them is marked: a fall of 4.9 metres toward the Earth. Right: an apple "
       "near the ground falls 4.9 metres in its first second. The Moon is 60 times as far from the centre of the "
       "Earth and takes 60 times as long to fall the same distance.")

RO, RE, TH = 2.6, 0.55, math.radians(35)


@figure("m1-11-opening-moon-falls", size=(FULL, 2.9), alt=ALT)
def moon_falls(c):
    O = (0.0, 0.0)
    earth(c, O, RE)
    c.text((0, -RE), "Earth", pos="below", size="small")
    c.arc(O, RO, 25, 150, color="muted", width=style.CTRL, dash="dashed")
    A = (0.0, RO)
    B = (RO * math.sin(TH), RO * math.cos(TH))
    T = (RO * math.tan(TH), RO)
    c.curve([(RO * math.sin(t * TH / 40), RO * math.cos(t * TH / 40)) for t in range(41)], color="accent")
    c.segment(A, (RO * math.tan(TH) + 0.5, RO), color="ink", width=style.VECTOR, dash="dashed")
    c.text((0.12, RO), "no gravity", pos="above right", size="small")
    c.helper(O, T)
    ball(c, A, 0.13, color="muted", k=0.5)
    ball(c, B, 0.13, color="muted", k=0.5)
    ball(c, T, 0.13, color="muted", k=0.85, dash="dashed")
    c.text((A[0] - 0.1, A[1] + 0.08), "Moon now", pos="above left", size="small")
    c.text(B, "after 1 min", pos="below right", size="small", gap=7)
    c.arrow(T, (B[0] + 0.05 * (T[0] - B[0]), B[1] + 0.05 * (T[1] - B[1])), color="accent", width=style.CURVE)
    mid = ((T[0] + B[0]) / 2, (T[1] + B[1]) / 2)
    c.label(mid, r"\text{fall } 4.9\ \mathrm{m}", pos="right", color="accent", gap=9)
    c.helper(O, A)
    c.label((0.0, 0.55 * (RE + RO)), r"r = 60\,R", pos="left", gap=4)
    c.text((-RO * 0.95, -0.3), "not to scale", pos="right", size="small", color="mutedtext")
    # the apple
    x0, top, h = 4.4, 2.5, 2.0
    c.segment((x0 - 0.9, top - h), (x0 + 0.9, top - h), color="ink", width=style.VECTOR)
    for i in range(1, 7):
        xx = x0 - 0.9 + 0.3 * i - 0.15
        c.segment((xx, top - h), (xx - 0.15, top - h - 0.15), color="muted", width=style.CONSTR)
    ball(c, (x0, top), 0.11, color="accent", k=0.4)
    ball(c, (x0, top - h + 0.11), 0.11, color="accent", k=0.8, dash="dashed")
    c.arrow((x0 + 0.35, top), (x0 + 0.35, top - h + 0.11), color="accent", width=style.CURVE)
    c.label((x0 + 0.35, top - h / 2), r"4.9\ \mathrm{m}", pos="right", color="accent")
    c.label((x0 - 0.2, top), r"\text{apple, } t = 0", pos="left", gap=6)
    c.label((x0 - 0.2, top - h + 0.11), r"t = 1\ \mathrm{s}", pos="left", gap=6)
