"""S14, Chapter 5, fig:tdm-direction. Three right triangles with the parts 4 across and 3 up, 8 and 6, 12 and 9
(DIR_TRIS of _s14_05a). The ratio is 3 up for 4 across in each, so they have the same shape, and the long sides, 5, 10
and 15, are parallel. Scale: 0.12 in per unit.
"""

from _s14_05a import DIR_TRIS, disp_arrow

from phb.figlib import figure, style

S = 0.12
X0 = [0.0, 0.95, 2.4]

ALT = ("Three right triangles side by side on a common base line, small, middle and large. Each has a flat side, an "
       "upright side on the right with a right angle, and a coloured arrow as the long side, up and to the right. "
       "The sides are marked 4, 3 and 5 for the small one, 8, 6 and 10 for the middle one, and 12, 9 and 15 for the "
       "large one. The three coloured arrows are parallel. Under them stands: 3 up for 4 across.")


@figure("s14-05-direction", size=(4.6, 1.8), alt=ALT)
def direction(c):
    for x0, (dx, dy) in zip(X0, DIR_TRIS):
        o, corner, tip = (x0, 0.0), (x0 + S * dx, 0.0), (x0 + S * dx, S * dy)
        c.path([o, corner, tip], color="ink", width=style.VECTOR)
        disp_arrow(c, o, tip, color="accent")
        c.right_angle(corner, o, tip)
        c.label((x0 + S * dx / 2, 0.0), f"{dx}", pos="below", gap=3)
        c.label((x0 + S * dx, S * dy / 2), f"{dy}", pos="right", gap=3)
        c.label((x0 + S * dx / 2, S * dy / 2), f"{round((dx * dx + dy * dy) ** 0.5)}", pos="above left",
                color="accent", gap=4)
    c.text((1.6, -0.3), "3 up for 4 across", pos="below")
