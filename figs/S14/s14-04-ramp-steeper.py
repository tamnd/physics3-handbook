"""S14, Chapter 4, fig:ffa-ramp-steeper. A ramp is a slow free fall. The places of a body after 0, 1, 2 and 3 equal
times from rest, on a gentle board (its top 0.4 of its length above its foot), a steep board (0.7 of its length) and
a board that stands upright, where the body falls freely.

Drawn for a body that slides with no friction, whose acceleration along the board is g times the rise divided by the
length: 0.4 g, 0.7 g and g. On each board the distances from the start are as 1, 4 and 9, and only their size grows
with the slope. Not to scale; a rolling ball has smaller distances.
"""

import math

from _s14_04a import ball

from phb.figlib import figure, style

L = 2.0                       # length of each board in the drawing
STEP = L / 9 * 0.95           # the distance after one equal time on the upright board
SLOPES = [0.4, 0.7, 1.0]
WORDS = ["gentle", "steep", "upright"]

ALT = ("Three panels, each with a straight board of the same length, high on the left, and a ball that starts at "
       "its top. Left: a gentle board, marked gentle. Middle: a steeper board, marked steep. Right: an upright "
       "board, marked upright. On each board four balls mark the places after 0, 1, 2 and 3 equal times, numbered "
       "0 to 3. The gaps between the balls grow down each board, and they are largest on the upright board, where "
       "the last ball is near the foot.")


@figure("s14-04-ramp-steeper", size=(4.6, 2.3), panels=3, share=True, alt=ALT)
def ramp(*cs):
    for c, s, word in zip(cs, SLOPES, WORDS):
        rise = s * L
        run = math.sqrt(max(0.0, L * L - rise * rise))
        top, foot = (0.1, 0.1 + rise), (0.1 + run, 0.1)
        u = ((foot[0] - top[0]) / L, (foot[1] - top[1]) / L)
        n = (-u[1], u[0])
        c.path([top, foot], color="ink", width=style.CURVE)
        if run > 0:
            c.path([(0.1, 0.1), foot], color="muted", width=style.CONSTR)
            c.path([(0.1, 0.1), top], color="muted", width=style.CONSTR, dash="dashed")
        for k in range(4):
            d = s * STEP * k * k
            p = (top[0] + d * u[0] + 0.06 * n[0], top[1] + d * u[1] + 0.06 * n[1])
            ball(c, p, r=0.045)
            side = "left" if (k == 0 and s < 1.0) else math.degrees(math.atan2(n[1], n[0]))
            c.label(p, str(k), pos=side, gap=5, size="footnotesize", tick=True)
        c.text((0.1 + max(run, 0.0) / 2, 0.0), word, pos="below")
