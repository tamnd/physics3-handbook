"""S15, Chapter 3, fig:kpe-exr-tower (exr:kpe-tower). The building of Hoa seen from the side, one unit of the drawing
for each metre (TW_H of _s15_03c.py): the ground at 0, the car park 3.0 m below it, the floor of her flat 15.0 m above
it and the roof 21.0 m above it, with thin grey floors every 3 m and a dashed lift shaft. A stick person stands in the
car park and another on the floor of the flat. Double arrows on the right give the three heights from the ground
floor. No level of zero is drawn (the reader marks the three).
"""

from _s15_03a import person
from _s15_03c import TW_H

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (TW_H["car park"], TW_H["flat"], TW_H["roof"]) == (-3.0, 15.0, 21.0)

ALT = ("A tall building seen from the side, standing on the ground, with thin lines for its floors. A dashed lift "
       "shaft runs from a car park below the ground up to the roof. A person stands in the car park and another on "
       "the floor of a flat. Double arrows on the right mark 3.0 m from the ground floor down to the car park, 15.0 m "
       "up to the flat and 21.0 m up to the roof.")

X0, X1 = 0.0, 8.0     # the walls of the building


@figure("s15-03-exr-tower", size=(4.0, 3.3), alt=ALT)
def tower(c):
    bot, top = TW_H["car park"], TW_H["roof"]
    c.path([(X0, bot), (X1, bot), (X1, top), (X0, top)], color="ink", width=style.VECTOR, closed=True,
           fill="muted!12")
    for y in range(-3, 21, 3):
        if y in (-3, 0, 15):
            continue
        c.path([(X0, y), (X1, y)], color="muted", width=style.CONSTR)
    for y in (0.0, TW_H["flat"]):
        c.path([(X0, y), (X1, y)], color="ink", width=style.CTRL)
    c.path([(5.6, bot), (6.9, bot), (6.9, top), (5.6, top)], color="muted", width=style.CONSTR, closed=True,
           dash="dashed")
    c.text((6.25, top + 0.4), "lift", pos="above")
    person(c, (2.6, bot), 1.7)
    person(c, (2.6, TW_H["flat"]), 1.7)
    c.text((X0 - 0.3, TW_H["flat"]), "flat", pos="left")
    c.text((X0 - 0.3, top), "roof", pos="left")
    c.text((X0 - 0.3, 0.0), "ground floor", pos="left")
    c.text((X0 - 0.3, bot), "car park", pos="left")
    ph.ground(c, X1, X1 + 5.6, 0.0)
    for y in (TW_H["flat"], top):
        c.path([(X1, y), (X1 + 5.4, y)], color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(c, (X1 + 1.2, TW_H["flat"]), (X1 + 1.2, 0.0), r"15.0\,\mathrm{m}", ext=False)
    ph.dimension(c, (X1 + 5.2, top), (X1 + 5.2, 0.0), r"21.0\,\mathrm{m}", ext=False)
    ph.dimension(c, (X1 + 1.2, 0.0), (X1 + 1.2, bot), r"3.0\,\mathrm{m}", ext=False)
