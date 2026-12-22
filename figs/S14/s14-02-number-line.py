"""S14, Chapter 2, fig:vel-number-line. A number line with its origin and positive direction, and a person at three
positions A, B and C: x = -3 m, +1 m and +3 m (sec:vel-position). A and C are at the same distance from the origin,
on opposite sides.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

PEOPLE = (("A", -3.0), ("B", 1.0), ("C", 3.0))

ALT = ("A horizontal number line from -4 to 4 with a tick at each metre and an arrow at the right end marked x (m). "
       "The word origin is under 0. Under the right part an arrow points right and is marked positive direction. "
       "Three stick people stand on the line, marked A at -3, B at 1 and C at 3.")


@figure("s14-02-number-line", size=(4.6, 1.9), alt=ALT)
def number_line(c):
    c.path([(-4.4, 0), (4.5, 0)], color="ink", width=style.AXIS, arrow="->")
    for k in range(-4, 5):
        c.tick((k, 0), (0, 1), length=4.0)
        c.label((k, 0), str(k), pos="below", size="footnotesize", gap=3, tick=True)
    c.label((4.5, 0), r"x\ (\mathrm{m})", pos="right", gap=2)
    c.text((0, -0.42), "origin", pos="below")
    c.arrow((1.4, -0.8), (3.6, -0.8), color="ink", width=style.CTRL)
    c.text((2.5, -0.8), "positive direction", pos="below")
    for name, x in PEOPLE:
        ph.person(c, (x, 0.04), h=1.0)
        c.label((x, 1.08), r"\text{" + name + "}", pos="above")
