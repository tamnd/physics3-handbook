"""F4, Chapter 12, fig:tns-opening. The phone of the opening on two threads, in four ways, drawn to one scale of
10 units per metre (the threads drawn 0.9 units long instead of 5).

The phone is 147.6 mm by 71.6 mm by 7.8 mm and 171 g; the threads are 6.0 cm apart. (a) The long edge upright,
T = 0.98 s. (b) The short edge upright, 2.02 s. (c) Lying flat, seen from a little above, the thickness upright,
2.24 s. (d) The diagonal of the face upright, 25.9 degrees from the long edge, the phone turned by 64.1 degrees and
hung from a light straw 0.8 units long at its top corner, 1.25 s. The upright line through the centre is dashed in
each panel; the periods come from _f4_12 and are asserted there.
"""

import math

import numpy as np

from _f4_12 import DIAG, PA, PB, PC, PI1, PI2, PI3, TD, P3, box3, moment, period, phone, threads

from phb.figlib import FULL, figure, style, tint

S = 10.0                      # units per metre
A, B, C, D = S * PA, S * PB, S * PC, S * TD
H = 0.9                       # the threads, drawn
TS = [period(i) for i in (PI1, PI2, PI3, moment(DIAG))]
assert [round(t, 2) for t in TS] == [0.98, 2.02, 2.24, 1.25]

ALT = ("Four drawings of the same phone hanging from a ceiling on two threads. (a) Standing on its short end, the long "
       "edge upright: 0.98 seconds for a swing. (b) On its long side, the short edge upright: 2.02 seconds. (c) Lying "
       "flat, seen from a little above: 2.24 seconds. (d) Hung by one corner from a short straw, so that the diagonal "
       "of the face is upright: 1.25 seconds. A dashed upright line through the centre of the phone marks the line "
       "it twists about in each drawing.")


def upright(c, x, y0, y1):
    c.path([(x, y0), (x, y1)], color="muted", width=style.CTRL, dash="dashed")


def time(c, t, y):
    c.label((0, y), f"T = {t:.2f}\\,\\mathrm{{s}}", pos="below", size="small", gap=2)


@figure("f4-12-opening", size=(FULL, 2.5), panels=4, ratios=(1.25, 1.45, 1.45, 1.4), alt=ALT)
def opening(a, b, c, d):
    phone(a, B, A, centre=(0, A / 2))
    threads(a, [(-D / 2, A), (D / 2, A)], H, w=0.2)
    upright(a, 0, -0.12, A + H)
    time(a, TS[0], -0.12)
    a.caption = "long edge upright"

    phone(b, A, B, centre=(0, B / 2))
    threads(b, [(-D / 2, B), (D / 2, B)], H, w=0.2)
    upright(b, 0, -0.12, B + H)
    time(b, TS[1], -0.12)
    b.caption = "short edge upright"

    box3(c, (0, 0, C / 2), (A, B, C))
    tops = [P3(-D / 2, 0, C), P3(D / 2, 0, C)]
    for p in tops:
        c.point(p, r=1.0)
    threads(c, tops, H, w=0.2)
    upright(c, P3(0, 0, 0)[0], P3(0, 0, 0)[1] - 0.35, tops[0][1] + H)
    time(c, TS[2], P3(0, 0, 0)[1] - 0.35)
    c.caption = "lying flat"

    half = math.hypot(A, B) / 2
    phone(d, A, B, deg=90 - DIAG, centre=(0, half))
    top = 2 * half
    d.path([(-0.4, top + 0.02), (0.4, top + 0.02)], color="ink", width=style.CURVE)
    threads(d, [(-D / 2, top + 0.02), (D / 2, top + 0.02)], H, w=0.2)
    upright(d, 0, -0.12, top + H)
    time(d, TS[3], -0.12)
    d.caption = "diagonal upright"
