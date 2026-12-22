"""S14, Chapter 9, fig:wgt-mis-gravity (mis:wgt-no-gravity). Bars of the gravitational field strength
g (R / (R + h))^2 at four heights h above the ground (GRAV_G of _s14_09b, R the mean radius of the Earth): the ground
9.81, the top of Mount Everest (8.849 km) 9.78, an airliner (11 km) 9.78, the space station (420 km) 8.63 m/s^2.
"""

from _s14_09b import G, GRAV_G

from phb.figlib import figure, style
from phb.figlib import physics as ph

BARS = [("ground", "0 km", G)] + [(name, lab, g) for (name, _, g), lab in zip(GRAV_G, ("8.8 km", "11 km", "420 km"))]
NAMES = {"ground": "ground", "Everest": "Everest", "airliner": "airliner", "ISS": "space station"}
assert [f"{g:.2f}" for _, _, g in BARS] == ["9.81", "9.78", "9.78", "8.63"]

ALT = ("A bar chart of the gravitational field strength in metres per second squared, from 0 to 10, at four heights. "
       "The ground, 0 km: 9.81. The top of Everest, 8.8 km: 9.78. An airliner, 11 km: 9.78. The space station, "
       "420 km: 8.63. The first three bars have nearly the same height, and the last bar is a little shorter.")


@figure("s14-09-mis-gravity", size=(4.4, 2.3), aspect="auto", alt=ALT)
def mis_gravity(c):
    f = ph.Frame(c, (0.0, 4.0), (0.0, 11.0), box=(0.0, 0.0, 3.4, 1.6))
    f.axes("", "g", "", "m/s^2", xticks=[], yticks=[0, 2, 4, 6, 8, 10], grid=True, over=0.12)
    for i, (name, lab, g) in enumerate(BARS):
        x0, x1 = i + 0.25, i + 0.75
        c.path([tuple(f(x0, 0.0)), tuple(f(x1, 0.0)), tuple(f(x1, g)), tuple(f(x0, g))], color="accent",
               width=style.CTRL, closed=True, fill="accent!30")
        c.label(tuple(f(i + 0.5, g)), f"{g:.2f}", pos="above", gap=3)
        c.text(tuple(f(i + 0.5, 0.0)), NAMES[name], pos="below", gap=4)
        c.text(tuple(f(i + 0.5, 0.0) - (0.0, 0.2)), lab, pos="below", gap=4)
