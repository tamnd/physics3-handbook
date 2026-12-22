"""S14, Chapter 9, fig:wgt-bathroom-scale (sec:wgt-scales). A person stands at rest on a bathroom scale on a level floor.
Beside the scene two free-body diagrams, all arrows to one scale (F units for the weight of the person): the forces on
the person (the normal force of the scale up, the weight down, of equal size) and the forces on the scale (the push of
the feet down and the normal force of the floor up, of equal size; the weight of the scale is small and left out). The
normal force of the scale on the person and the push of the feet on the scale are a pair of the third law: one stroke
across each. No numbers.
"""

from _s14_09a import bath_scale, pair_marks

from phb.figlib import figure, style
from phb.figlib import physics as ph

F = 0.5                       # the length of the weight of the person, and of every other arrow

ALT = ("A person stands on a bathroom scale on a hatched floor. To the right, under the words forces on the person, a "
       "small box with an arrow up, marked normal force of the scale, and an arrow down of the same length, marked "
       "weight. Further right, under the words forces on the scale, a flat box with an arrow down onto its top, "
       "marked push of the feet, and an arrow up onto its bottom, marked normal force of the floor, both of the same "
       "length. One short stroke crosses the normal force of the scale and one crosses the push of the feet.")


@figure("s14-09-bathroom-scale", size=(5.3, 1.9), alt=ALT)
def bathroom_scale(c):
    ph.ground(c, -0.45, 0.45, 0.0)
    top = bath_scale(c, (0.0, 0.0))
    ph.person(c, tuple(top), h=1.15, arm=-70.0)

    x, y = 0.85, 0.62
    c.text((x, y + 0.05 + F + 0.12), "forces on the person", pos="right", gap=0)
    c.rounded_rect(x - 0.1, y - 0.05, x + 0.1, y + 0.05, 0.01, color="ink", width=style.CTRL, fill="muted!45")
    ph.force(c, (x, y + 0.05), (0.0, F), kind="normal")
    pair_marks(c, (x, y + 0.05), (0.0, F), n=1, color="series3")
    ph.force(c, (x, y - 0.05), (0.0, -F), kind="weight")
    c.text((x, y + 0.05 + F / 2), "normal force of the scale", pos="right", gap=4, color="series3")
    c.text((x, y - 0.05 - F / 2), "weight", pos="right", gap=4, color="series1")

    x = 2.85
    c.text((x - 0.1, y + 0.05 + F + 0.12), "forces on the scale", pos="right", gap=0)
    c.rounded_rect(x - 0.2, y - 0.03, x + 0.2, y + 0.03, 0.01, color="ink", width=style.CTRL, fill="muted!45")
    ph.force(c, (x, y + 0.03 + F), (0.0, -F), kind="push")
    pair_marks(c, (x, y + 0.03 + F), (0.0, -F), n=1)
    ph.force(c, (x, y - 0.03 - F), (0.0, F), kind="normal")
    c.text((x, y + 0.03 + F / 2), "push of the feet", pos="right", gap=4)
    c.text((x, y - 0.03 - F / 2), "normal force of the floor", pos="right", gap=4, color="series3")
