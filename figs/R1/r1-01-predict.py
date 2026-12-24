"""R1, Chapter 1, fig:gal-predict. The Predict box: a car at 30 m/s along a straight road, a ball thrown forward at
20 m/s relative to the car, and the headlamps switched on. The light carries a question mark: its speed over the road
and relative to the car is the question of the box.
"""

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

V_CAR, U_BALL = 30, 20
assert V_CAR + U_BALL == 50          # the answer of sec:gal-transformation for the ball

ALT = ("A car seen from the side on a straight road, with an arrow above it marked 30 metres per second. A ball "
       "leaves the passenger window with a forward arrow along the road marked 20 metres per second relative to "
       "the car. A beam of light "
       "spreads ahead of the headlamps, marked with a question mark.")


@figure("r1-01-predict", size=(0.85 * WIDE, 1.7), alt=ALT)
def predict(c):
    ph.ground(c, -0.4, 6.2, 0.0)
    # the car: a body and a cabin on two wheels
    c.polygon([(0.0, 0.18), (2.2, 0.18), (2.2, 0.62), (1.75, 0.66), (1.35, 1.0), (0.45, 1.0), (0.15, 0.66),
               (0.0, 0.62)], color="ink", width=ph.PART, fill=tint("accent", 0.75))
    c.polygon([(1.3, 0.68), (1.25, 0.92), (0.82, 0.92), (0.82, 0.68)], color="ink", width=style.CONSTR, fill="white")
    for x in (0.45, 1.75):
        c.circle((x, 0.18), 0.18, color="ink", width=ph.PART, fill="white")
    c.arrow((0.4, 1.35), (1.9, 1.35), color="ink", width=1.1)
    c.label((1.15, 1.35), r"30\ \mathrm{m/s}", pos="above")
    # the ball
    ph.ball(c, (1.55, 1.02), 0.08, fill="muted")
    c.arrow((1.68, 1.02), (2.9, 1.02), color="ink", width=style.VECTOR)
    c.label((2.9, 1.02), r"20\ \mathrm{m/s}", pos="right")
    c.text((2.9, 1.02), "relative to the car", pos="below right", gap=6)
    # the beam of the lamps
    c.polygon([(2.2, 0.5), (5.6, 0.85), (5.6, 0.2)], color=None, fill=tint("accent", 0.88))
    c.point((2.2, 0.5), r=1.8, color="accent")
    c.label((4.6, 0.52), "?", pos="center", size="large", color="accent")
    c.text((5.6, 0.52), "light", pos="right", color="accent")
