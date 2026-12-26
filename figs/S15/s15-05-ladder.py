"""S15, Chapter 5, fig:pwr-ladder. A ladder of powers on a logarithmic axis from 10^-3 W to 10^12 W, with a tick for
each factor of 1000. Filled dots: values of urone2022 Table 7.3 (a pocket calculator, an electric clock, a filament
lamp, a car, a dragster, an aircraft carrier, a nuclear power station). Open dots: the cases of this chapter (the
pupil of ex:pwr-stairs, the kettle of ex:pwr-kettle and the Saturn V of sec:pwr-force-times-velocity), from
LADDER of _s15_05a.py. The names stand in two rows above and two below the axis, placed by hand so that no thin
leader line crosses a name.
"""

import math

from _s15_05a import LADDER

from phb.figlib import figure, style

X0, K = 0.3, 0.32  # the drawing x of 10^-3 W, and the length of one factor of 10
OURS = {"pupil on the stairs", "kettle", "Saturn V"}
# name: (row height above the axis, negative below; shift of the name from its dot)
PLACE = {
    "pocket calculator": (0.35, 0.25), "electric clock": (-0.5, 0.0), "filament lamp": (0.35, -0.1),
    "pupil on the stairs": (-0.85, 0.0), "kettle": (0.7, 0.05), "car": (0.35, 0.0), "dragster": (-0.5, 0.0),
    "aircraft carrier": (0.7, 0.0), "nuclear power station": (-0.85, 0.0), "Saturn V": (0.35, 0.0),
}
NAMES = {"light bulb": "filament lamp", "power station": "nuclear power station"}
ITEMS = [(NAMES.get(n, n), p) for n, p in LADDER if n != "person at rest"]
assert set(PLACE) == {n for n, _ in ITEMS}


def x_of(p):
    return X0 + K * (math.log10(p) + 3)


ALT = ("A horizontal axis of power P in watts on a scale of powers of ten, with ticks at 10 to the minus 3, 10 to "
       "the 0, 10 to the 3, 10 to the 6, 10 to the 9 and 10 to the 12. Dots on the axis are joined by thin lines "
       "to names. From left to right: pocket calculator, electric clock, filament lamp, pupil on the stairs, "
       "kettle, car, dragster, aircraft carrier, nuclear power station and Saturn V. The dots of the pupil, the "
       "kettle and the Saturn V are open; the others are filled.")


@figure("s15-05-ladder", size=(5.3, 1.75), alt=ALT)
def ladder(c):
    x1 = x_of(1e12)
    c.path([(X0 - 0.15, 0.0), (x1 + 0.2, 0.0)], color="ink", width=style.AXIS, arrow="->")
    c.label((x1 + 0.2, 0.0), r"P\;(\mathrm{W})", pos="right", gap=3)
    for e in range(-3, 13, 3):
        c.tick((x_of(10.0 ** e), 0.0), (0, 1))
        c.label((x_of(10.0 ** e), 0.0), f"10^{{{e}}}", pos="below", size="footnotesize", gap=2.6)
    for name, p in ITEMS:
        x = x_of(p)
        y, dx = PLACE[name]
        tip = (x + dx, y - 0.06 if y > 0 else y + 0.06)
        c.path([(x, 0.05 if y > 0 else -0.05), tip], color="muted", width=style.CONSTR)
        c.point((x, 0.0), color="ink", hollow=name in OURS, r=2.0)
        c.text((x + dx, y), name, pos="center")
