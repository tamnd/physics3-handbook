"""S14, Chapter 5, fig:tdm-exr-orienteering (exr:tdm-orienteering). An orienteering course on a map with squares of
100 m (ORIENT of _s14_05a, made up): from the start 600 m north to control 1, 800 m east to control 2, 200 m south to
the finish. The displacement, 800 m east and 400 m north (894.4 m), is the answer and is not drawn. Scale: 0.25 in per
100 m.
"""

from _s14_05a import ORIENT_LEGS, disp_arrow, north, scale_bar, squared_paper

from phb.figlib import figure, style

S = 0.25 / 100

ALT = ("A map on squared paper. From a triangle marked start, an arrow goes 6 squares up to a circle marked 1, "
       "and is marked 600 m. From there an arrow goes 8 squares to the right to a circle marked 2, marked 800 m. "
       "From there an arrow goes 2 squares down to a double circle marked finish, marked 200 m. On the right are a "
       "north arrow marked N and a scale bar of one square marked 100 m.")


@figure("s14-05-exr-orienteering", size=(4.6, 2.2), alt=ALT)
def orienteering(c):
    squared_paper(c, -0.25, 2.25, -0.25, 1.75, 0.25)
    pts = [(0.0, 0.0)]
    for dx, dy in ORIENT_LEGS:
        pts.append((pts[-1][0] + S * dx, pts[-1][1] + S * dy))
    words = [r"600\,\mathrm{m}", r"800\,\mathrm{m}", r"200\,\mathrm{m}"]
    for p, q, w, pos in zip(pts, pts[1:], words, ("left", "above", "right")):
        disp_arrow(c, p, q, label=w, pos=pos, mid=True)
    s = 0.09
    c.path([(-s, -0.6 * s), (s, -0.6 * s), (0.0, 1.1 * s)], color="accent", width=style.VECTOR, closed=True)
    c.text((0.0, -0.08), "start", pos="below")
    for p, name in zip(pts[1:3], ("1", "2")):
        c.circle(p, 0.07, color="accent", width=style.VECTOR)
        c.label(p, name, pos="above left", gap=4)
    c.circle(pts[3], 0.07, color="accent", width=style.VECTOR)
    c.circle(pts[3], 0.045, color="accent", width=style.VECTOR)
    c.text((pts[3][0], pts[3][1] - 0.08), "finish", pos="below")
    north(c, (2.75, 0.9))
    scale_bar(c, (2.6, 0.2), 0.25, "100 m")
