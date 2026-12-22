"""S14, Chapter 3, fig:acc-opening. A car leaves a red light, with its speedometer at four instants and its
velocity-time graph (made up, not to scale).

The car of _s14_03a.CAR starts from rest at the stop line and speeds up at a steady 2.5 m/s^2. At 2, 4, 6 and 8 s it
is at 5, 20, 45 and 80 m (x = 1.25 t^2), and its speedometer reads 18, 36, 54 and 72 km/h (5, 10, 15 and 20 m/s).
The cars stand on the road at their real places, on a scale of 0.054 in per metre; the cars themselves are larger than
to scale. The graph under the road has a point for each instant.
"""

from _s14_03a import CAR_A, dial

from phb.figlib import FULL, figure, school, style
from phb.figlib import physics as ph

TIMES = [2, 4, 6, 8]
XS = [0.5 * CAR_A * t * t for t in TIMES]
VS = [CAR_A * t for t in TIMES]
KMH = [3.6 * v for v in VS]
assert XS == [5.0, 20.0, 45.0, 80.0] and KMH == [18.0, 36.0, 54.0, 72.0]

X0, K = 0.65, 0.054
ROAD = 2.0

ALT = ("Top: a straight road with a traffic light and a stop line at the left end. The same car is drawn four times "
       "on the road, at gaps that grow to the right, and under each car is its time, t = 2 s, 4 s, 6 s and 8 s. "
       "Above each car is a half-round speedometer dial from 0 to 80 km/h. The pointers read about 18, 36, 54 and 72. Bottom: a "
       "graph of velocity v from 0 to 20 m/s against time t from 0 to 8 s, a straight line that rises from 0 at 0 s "
       "to 20 m/s at 8 s, with four dots at 2, 4, 6 and 8 s.")


@figure("s14-03-opening", size=(FULL, 3.3), alt=ALT)
def opening(c):
    school.road(c, 0.0, 5.3, y=ROAD, width=0.35)
    c.path([(X0, ROAD - 0.17), (X0, ROAD + 0.17)], color="white", width=2.0, layer=1)
    c.path([(0.2, ROAD + 0.18), (0.2, 2.6)], color="ink", width=style.CURVE)
    c.rounded_rect(0.12, 2.4, 0.28, 2.9, 0.03, color="ink", width=style.VECTOR, fill="ink")
    for y, fill in ((2.8, "accent"), (2.65, "muted"), (2.5, "muted")):
        c.circle((0.2, y), 0.05, color=None, fill=fill)
    for t, x, kmh in zip(TIMES, XS, KMH):
        px = X0 + K * x
        school.car(c, (px - 0.24, ROAD), s=0.48, color="accent")
        c.label((px - 0.24, ROAD - 0.17), rf"t = {t}\,\mathrm{{s}}", pos="below", gap=2)
        dial(c, (px - 0.24, ROAD + 0.62), 0.3, kmh)
    f = ph.Frame(c, (0, 8), (0, 20), box=(0.9, 0.0, 4.4, 1.05))
    f.axes("t", "v", "s", "m/s", xticks=range(0, 9, 2), yticks=range(0, 21, 10))
    f.curve(lambda t: CAR_A * t, 0, 8)
    for t, v in zip(TIMES, VS):
        f.point(t, v, r=2.2)
