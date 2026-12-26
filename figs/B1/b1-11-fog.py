"""B1, Chapter 11, fig:wth-fog, Section 4 (clouds and fog). Valley fog at night, drawn: the ground radiates heat to
the clear sky, cold air slides down the slopes and pools in the valley, and fog fills the valley floor while the
hilltops stand in clear air. Not to scale."""

import math

from phb.figlib import figure

ALT = ("A drawing, not to scale, of two hills with a valley between them under a night sky with a few stars. Short "
       "wavy arrows rise from the ground, labelled heat radiates to the clear sky. Arrows run down both slopes, "
       "labelled cold air slides down. A grey layer fills the bottom of the valley, labelled fog. Above it, between "
       "the hilltops, the words clear air.")


def ground(x: float) -> float:
    return 0.15 + 1.7 * math.exp(-((x - 0.8) / 1.5) ** 2) + 1.7 * math.exp(-((x - 9.2) / 1.5) ** 2)


FOG = 0.75
XS = [k / 20 for k in range(201)]
LOW = [x for x in XS if ground(x) <= FOG]
assert 2.2 < LOW[0] < 2.5 and 7.5 < LOW[-1] < 7.8


@figure("b1-11-fog", size=(5.0, 2.5), alt=ALT)
def fog(c):
    c.region([(LOW[0], FOG)] + [(x, ground(x)) for x in LOW] + [(LOW[-1], FOG)], color="muted", k=0.7)
    c.region([(0, -0.1)] + [(x, ground(x)) for x in XS] + [(10, -0.1)], color="ink", k=0.75)
    c.curve([(x, ground(x)) for x in XS], color="ink", width=0.9)
    for x, y in ((1.0, 3.3), (3.0, 3.25), (4.4, 3.4), (6.2, 3.1), (8.0, 3.35), (9.3, 3.0)):
        c.point((x, y), r=0.9)
    for x in (0.9, 9.1):
        y = ground(x)
        c.curve([(x + 0.07 * math.sin(7 * t), y + 0.12 + t) for t in [k / 30 * 0.7 for k in range(31)]],
                color="accent", width=0.7)
        c.arrow((x, y + 0.8), (x, y + 0.95), color="accent", width=0.7)
    c.text((1.3, 2.55), "heat radiates to the clear sky", pos="right", halo=True)
    c.arrow((1.9, 1.35), (2.85, 0.75), color="ink", width=1.0)
    c.arrow((8.1, 1.35), (7.15, 0.75), color="ink", width=1.0)
    c.text((2.0, 1.45), "cold air slides down", pos="above right", halo=True)
    c.text((5.0, 0.42), "fog", pos="center")
    c.text((6.8, 2.2), "clear air", pos="center", halo=True)
    c.view(0, 10, -0.1, 3.6)
