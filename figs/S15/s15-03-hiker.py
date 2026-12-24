"""S15, Chapter 3, fig:kpe-hiker (ex:kpe-hiker). A hill seen from the side, not to scale, its top 300 m (HIKE_H of
_s15_03a.py) above the valley floor on both sides. The short steep face on the left is one path up, the long gentle
face on the right the other, each drawn as a thick line in its own colour and named in words of that colour. The
hiker is a stick person at the foot of the steep path and again on the flat top; a dimension line on the right gives
the 300 m between the floor and the dashed level of the top.
"""

from _s15_03a import HIKE_H, person

from phb.figlib import figure, style
from phb.figlib import physics as ph

TOP = 1.2                                      # the 300 m as drawn
FOOT, T0, T1, END = 0.2, 1.0, 1.5, 4.0         # the feet and the ends of the flat top
XD = 4.5                                       # the dimension line

ALT = ("A hill seen from the side stands on a level valley floor. Its left face is short and steep, and is marked "
       "steep path. Its right face is long and gentle, and is marked gentle path. A stick person stands on the floor "
       "at the foot of the steep face, and the same person stands on the flat top. A dashed level line runs from the "
       "top to the right, and a dimension line marks 300 m from the floor up to it.")


@figure("s15-03-hiker", size=(4.6, 1.9), alt=ALT)
def hiker(c):
    hill = [(FOOT, 0.0), (T0, TOP), (T1, TOP), (END, 0.0)]
    c.path(hill, color="ink", width=style.CTRL, closed=True, fill="muted!20")
    ph.ground(c, -0.7, XD + 0.3, 0.0)
    c.path([(FOOT, 0.0), (T0, TOP)], color="series2", width=style.VECTOR)
    c.path([(T1, TOP), (END, 0.0)], color="series1", width=style.VECTOR)
    c.text((0.55, 0.65), "steep path", pos="left", color="series2")
    c.text((3.35, 0.6), "gentle path", pos="above right", color="series1")
    person(c, (-0.3, 0.0), 0.4, arm=-70.0)
    person(c, ((T0 + T1) / 2, TOP), 0.4, arm=-70.0)
    c.helper((T1, TOP), (XD, TOP))
    ph.dimension(c, (XD, TOP), (XD, 0.0), rf"{HIKE_H:.0f}\,\mathrm{{m}}")
