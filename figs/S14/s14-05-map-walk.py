"""S14, Chapter 5, fig:tdm-map-walk. A walk along streets on a map with squares of 100 m (made up, MAP of _s14_05a):
200 m east, 300 m north, 200 m east. The path is 700 m long; the displacement, from the start to the end, is 400 m east
and 300 m north, 500 m long. Scale: 0.5 in for 100 m.
"""

from _s14_05a import MAP_DISP, MAP_LEGS, disp_arrow, north, scale_bar, squared_paper

from phb.figlib import figure, style

S = 0.5 / 100        # in per metre

ALT = ("A map on squared paper. A path of street lines starts at a point marked start, goes 2 squares to the right, "
       "3 squares up and 2 squares to the right to a point marked end. The path is marked path: 700 m. A straight "
       "arrow goes from the start to the end and is marked displacement: 500 m. On the right are a north arrow that "
       "points up, marked N, and a scale bar of one square marked 100 m.")


@figure("s14-05-map-walk", size=(4.6, 2.3), alt=ALT)
def map_walk(c):
    squared_paper(c, -0.25, 2.25, -0.25, 1.75, 0.5)
    pts = [(0.0, 0.0)]
    for dx, dy in MAP_LEGS:
        pts.append((pts[-1][0] + S * dx, pts[-1][1] + S * dy))
    c.path(pts, color="ink", width=style.CURVE)
    for p in pts:
        c.circle(p, 0.035, color="ink", width=style.CTRL, fill="ink")
    end = (S * MAP_DISP[0], S * MAP_DISP[1])
    assert all(abs(a - b) < 1e-12 for a, b in zip(pts[-1], end))
    disp_arrow(c, (0.0, 0.0), end, color="accent")
    c.text((0.0, 0.0), "start", pos="below left")
    c.text(end, "end", pos="above right")
    c.text((1.5, 1.5), "path: 700 m", pos="above")
    c.text((0.75, 0.56), "displacement: 500 m", pos="above left")
    north(c, (2.75, 1.1))
    scale_bar(c, (2.55, 0.25), 0.5, "100 m")
