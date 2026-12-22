"""S14, Chapter 5, fig:tdm-grid-parts. A velocity and its perpendicular parts on squared paper, one square for 1 m/s
(DRONE of _s14_05a). (a) v_x = 8 m/s and v_y = 6 m/s, so v = 10 m/s. (b) v_x = -4 m/s and v_y = -3 m/s, so v = 5 m/s:
the parts carry signs, the size does not. Scale: 0.18 in per m/s.
"""

from _s14_05a import DRONE_A, DRONE_B, axes, open_arrow, squared_paper

from phb.figlib import figure

S = 0.18
O = (0.0, 0.0)

ALT = ("Two panels on squared paper, each with the axes x and y. (a) A coloured open arrow from the origin goes 8 "
       "squares to the right and 6 up, marked v = 10 m/s. Two thin open arrows make its parts. One goes along the "
       "axis x, 8 squares, marked v_x = 8 m/s. One goes from its head straight up, 6 squares, marked v_y = 6 m/s, "
       "with a right angle between them. (b) A coloured open arrow from the origin goes 4 squares to the left and 3 down, "
       "marked v = 5 m/s. Its parts are 4 squares to the left, marked v_x = -4 m/s, and 3 squares down, marked "
       "v_y = -3 m/s.")


def parts(c, v, lx, ly, lv, px, py, pv):
    vx, vy = v
    corner, tip = (S * vx, 0.0), (S * vx, S * vy)
    open_arrow(c, O, corner, color="ink", w=0.022, head=0.1)
    open_arrow(c, corner, tip, color="ink", w=0.022, head=0.1)
    open_arrow(c, O, tip, color="accent", w=0.03, head=0.12)
    c.right_angle(corner, O, tip)
    c.label((S * vx / 2, 0.0), lx, pos=px, gap=7)
    c.label((S * vx, S * vy / 2), ly, pos=py, gap=7)
    c.label((S * vx / 2, S * vy / 2), lv, pos=pv, color="accent", gap=8)


@figure("s14-05-grid-parts", size=(4.6, 2.3), panels=2, alt=ALT)
def grid_parts(a, b):
    squared_paper(a, -S, 9 * S, -S, 7 * S, S)
    axes(a, O, 9.5 * S, 7.5 * S, xneg=S, yneg=S)
    parts(a, DRONE_A, r"v_x = 8\,\mathrm{m/s}", r"v_y = 6\,\mathrm{m/s}", r"v = 10\,\mathrm{m/s}",
          "below", "right", "above left")
    squared_paper(b, -5 * S, 3 * S, -4 * S, 2 * S, S)
    axes(b, O, 3.5 * S, 2.5 * S, xneg=5 * S, yneg=4 * S)
    parts(b, DRONE_B, r"v_x = -4\,\mathrm{m/s}", r"v_y = -3\,\mathrm{m/s}", r"v = 5\,\mathrm{m/s}",
          "above", "left", "below right")
