"""Q2, Chapter 1, fig:wfn-lab-slide. (a) Two razor blades held flat together, one shifted along the other. (b) The two
scratches in the black paint of a slide, 47 mm long and shifted by 8 mm (to scale along the slide); their distance, 0.1 mm,
is drawn much too large. Three circles show the laser spot, 3 mm wide.
"""

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

ALT = ("Panel a: two flat blades, one in front of the other, the front one shifted to the right, with their edges at the "
       "bottom on one level. A dimension arrow marks the shift of 8 millimetres. Panel b: a long dark rectangle, the "
       "painted slide, with two thin bright lines along it, line 1 a little above line 2 and starting further to the "
       "left. Three circles are drawn on the lines: the left one covers only line 1, the middle one both lines, the "
       "right one only line 2.")


@figure("q2-01-lab-slide", size=(FULL, 1.9), panels=2, alt=ALT)
def lab_slide(a, b):
    for x, col in ((0.0, "series1"), (0.8, "series2")):
        a.polygon([(x, 0), (x + 3.7, 0), (x + 3.7, 1.3), (x, 1.3)], fill=tint(col, 0.25), color=col, width=style.CURVE)
        a.segment((x, 0), (x + 3.7, 0), color=col, width=1.8)
    ph.dimension(a, (0, 1.3), (0.8, 1.3), r"\qty{8}{mm}", offset=0.35)
    a.text((2.2, 0), "edges", pos="below", size="footnotesize", gap=4)
    a.caption = "blades"
    k = 0.09                                                         # cm of the drawing for 1 mm of the slide
    b.polygon([(0, 0), (75 * k, 0), (75 * k, 25 * k), (0, 25 * k)], fill="ink!80", color="ink")
    y1, y2 = 1.21, 1.04
    b.segment((10 * k, y1), (57 * k, y1), color="white", width=1.4)
    b.segment((18 * k, y2), (65 * k, y2), color="white", width=1.4)
    for x, y, name in ((14, y1, "1"), (37.5, (y1 + y2) / 2, r"1\text{ + }2"), (61, y2, "2")):
        b.circle((x * k, y), 0.2, color="series2", width=style.VECTOR)
        b.label((x * k, y + 0.2), name, pos="above", color="white", size="footnotesize", gap=3)
    b.caption = "slide"
