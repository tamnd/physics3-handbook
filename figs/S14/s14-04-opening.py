"""S14, Chapter 4, fig:ffa-opening. A phone slips from a hand 1.0 m above the floor and falls flat, pictured every
0.1 s, beside a ruler, with the graph of its height above the floor against the time.

The phone of _s14_04a.PHONE: it falls 0.049, 0.196, 0.441 and 0.785 m in 0.1 to 0.4 s, so it is 1.0, 0.951, 0.804,
0.559 and 0.215 m above the floor, and it lands after 0.4515 s. The person and the phone are drawn to one scale of
1.6 in per metre; the phone is drawn edge on. The landing time is left as a question mark on the graph.
"""

import math

from _s14_04a import G, PHONE_H, PHONE_T, phone_flat, ruler

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

K = 1.6                       # in per metre
FLOOR = 0.25
TALL = 1.75
TIMES = [0.0, 0.1, 0.2, 0.3, 0.4]
HEIGHTS = [PHONE_H - 0.5 * G * t * t for t in TIMES]
assert [f"{h:.3f}" for h in HEIGHTS] == ["1.000", "0.951", "0.804", "0.559", "0.215"]

# the angle of the front arm so that the hand is 1.0 m above the floor (see physics.person)
ARM = math.degrees(math.asin((PHONE_H - 0.73 * TALL) / (0.32 * TALL)))
PX = 1.55

ALT = ("Left: a stick person stands on a floor and holds out one hand. Under the hand the same flat phone is "
       "drawn five times, one above the other, with gaps that grow downward, marked t = 0, 0.1 s, 0.2 s, 0.3 s and "
       "0.4 s. Beside the phones is an upright ruler from 0 at the floor to 1 m at the hand. Right: a graph of the "
       "height above the floor h in metres, from 0 to 1, against the time t in seconds, from 0 to 0.5. Five dots at "
       "0, 0.1, 0.2, 0.3 and 0.4 s lie on a curve that starts flat at 1 m and bends down more and more steeply to the "
       "time axis, where a question mark stands at the landing time.")


@figure("s14-04-opening", size=(FULL, 3.3), alt=ALT)
def opening(c):
    ph.ground(c, 0.0, 2.8, FLOOR)
    hand = ph.person(c, (0.55, FLOOR), h=TALL * K, arm=ARM)
    assert abs(hand[1] - (FLOOR + K * PHONE_H)) < 1e-9
    for t, h in zip(TIMES, HEIGHTS):
        y = FLOOR + K * h
        phone_flat(c, (PX, y))
        where = {0.0: ((PX, y), "above")}.get(t, ((PX + 0.13, y), "right"))
        c.label(where[0], "t = 0" if t == 0 else rf"t = {t:g}\,\mathrm{{s}}", pos=where[1], gap=4)
    ruler(c, 2.45, FLOOR + K * PHONE_H, FLOOR, 0.1, 0.5, K, side="right", up=True)
    c.text((2.53, FLOOR + K * PHONE_H + 0.22), "m", pos="center")
    f = ph.Frame(c, (0, 0.5), (0, 1.0), box=(3.4, FLOOR + 0.25, 5.05, FLOOR + 1.75))
    f.axes("t", "h", "s", "m", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5], yticks=[0, 0.5, 1.0])
    f.curve(lambda t: PHONE_H - 0.5 * G * t * t, 0, PHONE_T)
    for t, h in zip(TIMES, HEIGHTS):
        f.point(t, h, r=2.2)
    c.label(f(PHONE_T, 0), "?", pos="above right", gap=3)
