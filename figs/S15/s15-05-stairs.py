"""S15, Chapter 5, fig:pwr-stairs (ex:pwr-stairs). A flight of ten steps seen from the side, drawn to scale for a
rise of 3.0 m, with a stick pupil running up in the middle, a dimension for the height 3.0 m on the right and the
time 4.0 s of the climb in the top left corner.
"""

from _s15_03a import person
from _s15_05a import ST_H, ST_T

from phb.figlib import figure, style
from phb.figlib import physics as ph

N, RISE, RUN = 10, 0.16, 0.2  # 10 steps, 1.6 units for 3.0 m
assert (ST_H, ST_T) == (3.0, 4.0)

ALT = ("A flight of ten steps seen from the side rises from the floor on the left to a landing on the right. A "
       "stick pupil runs up the middle of the steps, leaning forward. A double arrow on the right marks the height "
       "of the flight, delta h = 3.0 m. In the top left corner a label reads delta t = 4.0 s.")


@figure("s15-05-stairs", size=(2.6, 1.9), alt=ALT)
def stairs(c):
    ph.ground(c, -0.4, 0.3, 0.0)
    pts = [(0.3, 0.0)]
    for i in range(N):
        pts += [(0.3 + i * RUN, (i + 1) * RISE), (0.3 + (i + 1) * RUN, (i + 1) * RISE)]
    top = N * RISE
    xe = 0.3 + N * RUN
    pts += [(xe + 0.3, top), (xe + 0.3, 0.0)]
    c.path(pts, color="ink", width=style.VECTOR, closed=True, fill="muted!20")
    k = 5
    person(c, (0.3 + (k - 0.5) * RUN, k * RISE), 0.75, arm=-20.0, back=-150.0, lean=0.12, stride=0.08)
    ph.dimension(c, (xe + 0.3, 0.0), (xe + 0.3, top), r"\Delta h = 3.0\,\mathrm{m}", offset=-0.25)
    c.label((-0.3, top), r"\Delta t = 4.0\,\mathrm{s}", pos="right", gap=0)
