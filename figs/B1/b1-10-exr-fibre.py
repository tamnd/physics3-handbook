"""B1, Chapter 10, fig:col-exr-fibre, exr:col-fibre. A glass fibre in section: a core of index 1.48 between two
layers of a coat of index 1.46, and a ray that zigzags along the core by total internal reflection. The slope of
the ray is drawn far steeper than the 5 degrees from the wall of the exercise, so that the zigzag can be seen."""

from phb.figlib import figure

ALT = ("A long horizontal strip, the core, labelled core, n = 1.48, between two thinner strips above and below, "
       "each labelled coat, n = 1.46. A ray enters at the left and runs along the core in a zigzag, bouncing off "
       "the upper and lower walls of the core, and leaves at the right.")

SLOPE = 0.45
L = 8.0


@figure("b1-10-exr-fibre", size=(4.4, 1.6), alt=ALT)
def fibre(c):
    c.region([(0, 1), (L, 1), (L, 1.45), (0, 1.45)], color="muted", k=0.7)
    c.region([(0, -1), (L, -1), (L, -1.45), (0, -1.45)], color="muted", k=0.7)
    c.region([(0, -1), (L, -1), (L, 1), (0, 1)], color="accent", k=0.88)
    for y in (1, -1):
        c.segment((0, y), (L, y), color="ink", width=0.8)
    pts, x, y, s = [(0.0, 0.0)], 0.0, 0.0, 1
    while True:
        nx = x + (s - y) / (SLOPE * s)
        if nx > L:
            pts.append((L, y + SLOPE * s * (L - x)))
            break
        x, y = nx, float(s)
        pts.append((x, y))
        s = -s
    c.polyline(pts, color="accent", width=1.1)
    c.label((L / 2, 1.22), r"\text{coat},\ n = 1.46", pos="center")
    c.label((L / 2, -1.22), r"\text{coat},\ n = 1.46", pos="center")
    c.label((0.3, -0.55), r"\text{core},\ n = 1.48", pos="right")
    c.view(-0.2, L + 0.2, -1.55, 1.55)
