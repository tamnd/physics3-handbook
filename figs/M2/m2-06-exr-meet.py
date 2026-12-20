"""M2, Chapter 6, fig:weq-exr-meet, for exr:weq-meet. Two triangular pulses at t = 0, before they meet.

An upward triangle of height 2.0 cm and half-width 0.50 m, centred at x = -1.0 m, moves to +x, and a downward
triangle of depth 1.0 cm and the same half-width, centred at x = +1.0 m, moves to -x. Both move at v = 1.0 m/s, so
their centres meet at x = 0 at t = 1.0 s. The grid has a line every 0.25 m and every 0.5 cm, so the reader can draw
the sum at later times.
"""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

H1, H2, W, V = 2.0, -1.0, 0.50, 1.0
X1, X2 = -1.0, 1.0
assert abs((X2 - X1) / (2 * V) - 1.0) < 1e-12

ALT = ("The displacement y in centimetres against the place x in metres at the time zero, from minus 2 to 2 metres, "
       "with a fine grid. An upward triangle 2 centimetres tall stands on the base from minus 1.5 to minus 0.5 metres, "
       "with an arrow labelled v pointing right. A downward triangle 1 centimetre deep hangs below the base from 0.5 "
       "to 1.5 metres, with an arrow labelled v pointing left. The string is flat elsewhere.")


def tri(x, x0, h):
    return h * max(0.0, 1 - abs(x - x0) / W)


@figure("m2-06-exr-meet", size=(FULL, 2.3), alt=ALT)
def meet(c):
    f = ph.Frame(c, (-2.0, 2.0), (-1.5, 3.0), box=(0, 0, 5.6, 2.2))
    xt = [k / 4 for k in range(-8, 9)]
    yt = [k / 2 for k in range(-3, 7)]
    f.axes("x", "y", "m", "cm", xticks=xt, xticklabels=[f"{t:g}" if k % 2 == 0 else "" for k, t in enumerate(xt)],
           yticks=yt, yticklabels=[f"{y:g}" if abs(y - round(y)) < 1e-9 else "" for y in yt])
    pts = [-2.0, X1 - W, X1, X1 + W, X2 - W, X2, X2 + W, 2.0]
    c.path([f(x, tri(x, X1, H1) + tri(x, X2, H2)) for x in pts], color="ink", width=1.5)
    c.arrow(f(-1.35, 2.55), f(-0.65, 2.55), color="ink")
    c.label(f(-0.65, 2.55), "v", pos="right")
    c.arrow(f(1.35, -1.25), f(0.65, -1.25), color="ink")
    c.label(f(0.65, -1.25), "v", pos="left")
