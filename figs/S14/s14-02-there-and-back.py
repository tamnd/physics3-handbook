"""S14, Chapter 2, fig:vel-there-and-back. The trip of the dog of ex:vel-dog-trip, drawn from above along its axis.

The dog starts at its owner, x = 0, runs out to the ball at x = +30 m and back to x = +10 m. The path is drawn as two
lines a little apart (out above, back below) so that both show; the displacement is one arrow from 0 to +10 m. The
distance is 30 m + 20 m = 50 m and the displacement +10 m.
"""

from _s14_02a import DOG_END, DOG_START, DOG_TURN

from phb.figlib import figure, style
from phb.figlib import physics as ph

DX = DOG_END - DOG_START
S = abs(DOG_TURN - DOG_START) + abs(DOG_END - DOG_TURN)
assert DX == 10.0 and S == 50.0

ALT = ("An axis x in metres from 0 to 35 with ticks every 5 m. A stick person stands at 0 and a ball lies at 30. "
       "Above the axis a grey path goes right from 0 to 30 and is marked out 30 m, turns down, and comes back left "
       "to 10, marked back 20 m. A thick accent arrow from 0 to 10, under the paths, is marked displacement +10 m. "
       "Text at the right says distance 50 m.")

K = 0.2  # drawing units per metre


@figure("s14-02-there-and-back", size=(4.6, 2.1), alt=ALT)
def trip(c):
    def X(x):
        return K * x

    c.path([(X(-2), 0), (X(36), 0)], color="ink", width=style.AXIS, arrow="->")
    for k in range(0, 36, 5):
        c.tick((X(k), 0), (0, 1))
        c.label((X(k), 0), str(k), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((X(36), 0), r"x\ (\mathrm{m})", pos="right", gap=2)
    ph.person(c, (X(0) - 0.25, 0.02), h=1.1)
    ph.ball(c, (X(DOG_TURN), 0.14), r=0.12, color="ink")
    y_out, y_back = 1.3, 0.95
    c.path([(X(DOG_START), y_out), (X(DOG_TURN), y_out), (X(DOG_TURN), y_back), (X(DOG_END), y_back)],
           color="muted", width=style.CURVE, arrow="->")
    c.text((X(15), y_out), "out 30 m", pos="above")
    c.text((X(20), y_back), "back 20 m", pos="below")
    c.arrow((X(DOG_START), 0.45), (X(DOG_END), 0.45), color="accent", width=style.VECTOR)
    c.text((X(DOG_END), 0.45), "displacement +10 m", pos="right")
    c.text((X(36), 1.1), "distance 50 m", pos="right")
