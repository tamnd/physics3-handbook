"""E1, Chapter 13, fig:emw-sunlight. Intensities on one scale of powers of ten.

Each value is computed here: a source of the power P that sends it evenly in all directions gives P/(4 pi r^2);
a beam gives P over its area. Sunlight: 1361 W/m^2 at 1 au (kopp2011), and 1361/5.20^2 at Jupiter.
"""

import math

from phb.figlib import FULL, figure, style

SUN = 1361.0
ITEMS = [
    ("FM station, 100 kW at 10 km", 100e3 / (4 * math.pi * 10e3 ** 2)),
    ("Wi-Fi router, 0.1 W at 3 m", 0.1 / (4 * math.pi * 3 ** 2)),
    ("1 W at 1 m", 1 / (4 * math.pi)),
    ("sunlight at Jupiter", SUN / 5.20 ** 2),
    ("sunlight at the Earth", SUN),
    ("laser pointer, 1 mW in 1 mm", 1e-3 / (math.pi * 0.5e-3 ** 2)),
    ("oven waveguide, 1 kW in 9 cm × 4 cm", 1e3 / (0.09 * 0.04)),
]
PLACE = [  # (row, side, pos) of each label: rows go away from the scale; side +1 above, -1 below
    (0, 1, "above"), (0, -1, "below"), (0, 1, "above"), (0, 1, "above"), (1, 1, "above"), (0, -1, "below"),
    (1, -1, "below left"),
]
VAL = dict(ITEMS)
assert abs(VAL["FM station, 100 kW at 10 km"] - 8.0e-5) < 0.05e-5
assert abs(VAL["1 W at 1 m"] - 0.080) < 0.0005
assert abs(VAL["laser pointer, 1 mW in 1 mm"] - 1.27e3) < 10
assert 1e5 < VAL["oven waveguide, 1 kW in 9 cm × 4 cm"] < 1e6

X0, X1 = -5, 6               # log10 of the range in W/m^2
UNIT = 0.92                  # drawing units per factor of ten

ALT = ("A horizontal scale of intensity in watts per square metre, from ten to the minus 5 to ten to the 6, with a "
       "tick at each power of ten. Dots on the scale, with labels alternately above and below, mark: an FM station "
       "of 100 kilowatts at 10 kilometres, about 8 times ten to the minus 5; a Wi-Fi router of 0.1 watt at 3 metres, "
       "about 9 times ten to the minus 4; 1 watt at 1 metre, 0.08; sunlight at Jupiter, 50; sunlight at the Earth, "
       "1361; a laser pointer of 1 milliwatt in a beam of 1 millimetre, about 1300; and the waveguide of a microwave "
       "oven, 1 kilowatt in 9 by 4 centimetres, about 3 times ten to the 5.")


def X(v):
    return (math.log10(v) - X0) * UNIT


@figure("e1-13-sunlight", size=(FULL, 2.0), alt=ALT)
def sunlight(c):
    c.view(-0.4, X(10 ** X1) + 0.9, -1.6, 1.6)
    c.arrow((-0.2, 0), (X(10 ** X1) + 0.5, 0), color="ink", width=style.AXIS)
    for e in range(X0, X1 + 1):
        c.tick((X(10 ** e), 0), (0, 1), length=4)
        if e % 2 == 0:
            c.label((X(10 ** e), 0), f"10^{{{e}}}", pos="below", size="footnotesize", tick=True)
    c.label((X(10 ** X1) + 0.5, 0), "I\\ (\\mathrm{W/m^2})", pos="above left", size="small")
    for (name, v), (row, side, pos) in zip(ITEMS, PLACE, strict=True):
        y = side * (0.55 + 0.4 * row) if side > 0 else -(0.75 + 0.4 * row)
        c.segment((X(v), 0), (X(v), y), color="muted", width=style.CONSTR)
        c.point((X(v), 0), color="series1", r=2.0)
        c.text((X(v), y), name, pos=pos, size="scriptsize")
