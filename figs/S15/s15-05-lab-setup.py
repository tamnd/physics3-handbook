"""S15, Chapter 5, fig:pwr-lab-setup (sec:pwr-stairs-lab, lab:pwr-stairs). The set-up of the lab, not to scale but
drawn in metres: a flight of 16 steps (LAB_N of _s15_05b.py), each 0.170 m high (LAB_STEP) and 0.28 m deep, with a
landing and a handrail. A pupil 1.6 m tall climbs on the seventh step, and a partner at the foot of the stairs holds a
stopwatch. A dimension at the right marks the height of the flight, Delta h, and a small one under the thirteenth
step marks the height of one step.
"""

from _s15_02b import stairs
from _s15_03a import person
from _s15_05b import LAB_N, LAB_STEP, stopwatch

from phb.figlib import figure, style
from phb.figlib import physics as ph

DX = 0.28                       # the depth of one step (m), as drawn
RUN, RISE = LAB_N * DX, LAB_N * LAB_STEP
LAND, RAIL = 0.8, 0.85          # the landing and the height of the rail above the noses (m)
assert LAB_N == 16 and f"{RISE:.2f}" == "2.72"

ALT = ("A flight of stairs rises to the right from a floor to a landing, with a handrail along it. A stick person "
       "climbs about halfway up, one hand near the rail. At the foot of the stairs a second stick person, marked "
       "partner, holds a stopwatch. A dimension line at the right, from the floor to the landing, is marked Delta h. "
       "A small dimension on one step, near the top, is marked one step.")


@figure("s15-05-lab-setup", size=(5.0, 2.4), alt=ALT)
def lab_setup(c):
    stairs(c, 0.0, 0.0, RUN, RISE, LAB_N)
    c.path([(RUN, 0.0), (RUN + LAND, 0.0), (RUN + LAND, RISE), (RUN, RISE)], color=None, closed=True,
           fill="muted!20", layer=1)
    c.path([(RUN, RISE), (RUN + LAND, RISE), (RUN + LAND, 0.0)], color="ink", width=style.VECTOR)
    ph.ground(c, -1.7, RUN + LAND + 0.9, 0.0)
    # the handrail on posts at every fourth step
    k = LAB_STEP / DX
    c.path([(0.0, LAB_STEP + RAIL), (RUN, RISE + RAIL), (RUN + LAND, RISE + RAIL)], color="ink",
           width=style.VECTOR)
    for i in range(0, LAB_N, 4):
        x = i * DX + DX / 2
        c.path([(x, (i + 1) * LAB_STEP), (x, LAB_STEP + RAIL + k * x)], color="ink", width=style.CTRL)
    # the climber on the seventh step, the partner on the floor
    i = 6
    person(c, (i * DX + DX / 2, (i + 1) * LAB_STEP), 1.6, arm=-10.0, lean=0.12, stride=0.07)
    hand = person(c, (-0.9, 0.0), 1.6, arm=25.0, stride=0.1)
    stopwatch(c, (hand[0] + 0.06, hand[1] + 0.06), r=0.09)
    c.text((-0.9, 1.85), "partner", pos="above")
    # Delta h and one step
    xd = RUN + LAND + 0.3
    ph.dimension(c, (xd, 0.0), (xd, RISE), None, ext=False)
    c.label((xd + 0.05, RISE / 2), r"\Delta h", pos="right")
    j = 12
    xs = j * DX + 0.07
    ph.dimension(c, (xs, j * LAB_STEP), (xs, (j + 1) * LAB_STEP), None, ext=False)
    c.text((xs + 0.05, (j + 0.5) * LAB_STEP - 0.12), "one step", pos="below right")
