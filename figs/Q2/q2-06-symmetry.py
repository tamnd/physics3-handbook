"""Q2, Chapter 6, fig:cmt-symmetry. Moving and waiting in two orders, in empty space and on a spring.
"""

import math

from phb.figlib import FULL, figure, style

W1 = 1.5                             # a free packet after the waiting time, in units of its first width
SETS = [  # for each picture: centre and width of start, moved, waited, moved then waited, waited then moved
    [(-0.8, 1), (0.8, 1), (-0.8, W1), (0.8, W1), (0.8, W1)],
    [(0, 1), (1.4, 1), (0, 1), (-1.4, 1), (1.4, 1)],
]
PLACES = [(0, 0), (4.1, 1.75), (4.1, -1.75), (8.2, 1.75), (8.2, -1.75)]
ALT = ("Two pictures. Each starts with a hill on the left. An upper path moves it and then waits, a lower path waits and then "
       "moves it. a: in empty space waiting makes the hill wider. Both paths end with the same wide hill at the same place. "
       "b: on a spring the moved hill swings to the other side while you wait. The upper path ends with a hill on the left "
       "of the middle, the lower path with one on the right.")


@figure("q2-06-symmetry", size=(FULL, 2.2), panels=2, share=True, alt=ALT)
def symmetry(*canvases):
    for c, hills in zip(canvases, SETS):
        for i, ((x0, y0), (m, w)) in enumerate(zip(PLACES, hills)):
            pts = [(x0 + 0.5 * x, y0 + 1.05 / w * math.exp(-((x - m) / 0.75 / w) ** 2)) for x in (-3 + j / 20 for j in range(121))]
            c.region([(x0 - 1.5, y0)] + pts + [(x0 + 1.5, y0)], color="accent" if i in (0, 3, 4) else "muted", k=0.55, edge=None)
            c.path(pts, color="accent" if i in (0, 3, 4) else "ink", width=style.VECTOR)
            c.segment((x0 - 1.5, y0), (x0 + 1.5, y0), color="ink", width=style.AXIS)
            c.segment((x0, y0 - 0.12), (x0, y0 + 0.12), color="ink", width=style.AXIS)
        for p, q, s, pos in (((1.55, 0.7), (2.45, 1.55), "move", "above left"), ((1.55, -0.35), (2.45, -1.2), "wait", "below left"),
                             ((5.7, 2.0), (6.6, 2.0), "wait", "above"), ((5.7, -1.5), (6.6, -1.5), "move", "above")):
            c.arrow(p, q, color="ink", width=style.VECTOR)
            c.text(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), s, pos=pos, size="footnotesize", gap=2)
        c.view(-1.7, 9.9, -2.2, 3.1)
    canvases[0].caption, canvases[1].caption = "in empty space", "on a spring"
