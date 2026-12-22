"""S14, Chapter 5, fig:tdm-walk-345. The walk of ex:tdm-walk to scale (WALK of _s14_05a): 3.0 km east, then 4.0 km
north. The displacement is 5.0 km long, at 53.13 degrees from east toward north, which a protractor reads as about 53
degrees. Scale: one square, 0.4 in, for 1 km.
"""

from _s14_05a import WALK_E, WALK_N, disp_arrow, north, scale_bar, squared_paper

from phb.figlib import figure

S = 0.4

ALT = ("A scale drawing on squared paper. From a point marked start, an arrow goes 3 squares to the right, marked "
       "3.0 km. From its head an arrow goes 4 squares up to a point marked end, marked 4.0 km. A coloured arrow from "
       "the start to the end is marked 5.0 km. An arc at the start between the first arrow and the coloured arrow is "
       "marked 53°. On the right are a north arrow marked N and a scale bar of one square marked 1 km.")


@figure("s14-05-walk-345", size=(4.6, 2.3), alt=ALT)
def walk_345(c):
    squared_paper(c, -0.5 * S, 4.5 * S, -0.5 * S, 4.5 * S, S)
    o, corner, end = (0.0, 0.0), (S * WALK_E, 0.0), (S * WALK_E, S * WALK_N)
    disp_arrow(c, o, corner, label=r"3.0\,\mathrm{km}", pos="below", mid=True)
    disp_arrow(c, corner, end, label=r"4.0\,\mathrm{km}", pos="right", mid=True)
    disp_arrow(c, o, end, color="accent")
    c.label((S * WALK_E / 2, S * WALK_N / 2), r"5.0\,\mathrm{km}", pos="above left", color="accent", gap=4)
    c.angle(o, corner, end, label=r"53^\circ", r=22.0)
    c.text(o, "start", pos="below left")
    c.text(end, "end", pos="above")
    north(c, (2.4, 1.0))
    scale_bar(c, (2.2, 0.3), S, "1 km")
