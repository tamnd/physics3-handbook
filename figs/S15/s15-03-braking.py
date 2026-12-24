"""S15, Chapter 3, fig:kpe-braking (sec:kpe-braking, eq:kpe-braking, interactive=kpe-braking). The braking distances
of the Highway Code (HC_KMH and HC_BRAKE of _s15_03a.py, data/S14/highway-code-stopping) as dots against the speed in
km/h, with the curve d = 14 m (v / 48 km/h)^2 that grows as the square of the speed through the 48 km/h row, from 0 to
120 km/h. The ticks of the speed are the speeds of the code. The code prints 48 km/h for 30 mph and so on, each
exactly 16 km/h for 10 mph, so the curve in km/h is the curve 14 m (v / 30 mph)^2 of the helper.
"""

from _s15_03a import HC_BRAKE, HC_CURVE, HC_KMH

from phb.figlib import figure
from phb.figlib import physics as ph


def brake(v):
    """The braking distance in m at v km/h, as the square of the speed through 14 m at 48 km/h."""
    return 14.0 * (v / 48.0) ** 2


assert all(abs(brake(k) - d) < 1e-9 for k, d in zip(HC_KMH, HC_CURVE, strict=True))
assert max(abs(brake(k) - d) for k, d in zip(HC_KMH, HC_BRAKE, strict=True)) < 1.3

ALT = ("A graph of the braking distance d in metres, from 0 to 85, against the speed v in kilometres per hour, from 0 "
       "to 125, with ticks at the speeds 32, 48, 64, 80, 96 and 112. Six dots mark the braking distances of the "
       "Highway Code at those speeds: 6, 14, 24, 38, 55 and 75 metres. A curve starts flat at the origin and bends "
       "upward more and more steeply. It passes through the dot at 48 and close to all the others.")


@figure("s15-03-braking", size=(4.8, 2.8), aspect="auto", alt=ALT)
def braking(c):
    f = ph.Frame(c, (0, 125), (0, 85))
    f.axes("v", "d", "km/h", "m", xticks=[0] + HC_KMH, yticks=[0, 20, 40, 60, 80], grid=False, over=(8, 6))
    f.curve(brake, 0, 120, color="series1")
    for k, d in zip(HC_KMH, HC_BRAKE, strict=True):
        f.point(k, d, color="ink", r=2.2)
