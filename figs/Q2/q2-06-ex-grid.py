"""Q2, Chapter 6, exr:cmt-grid. Two functions on a grid of seven places, on squared paper.
"""

from phb.figlib import FULL, figure, style

SMOOTH, ZIGZAG = (0, 1, 3, 4, 3, 1, 0), (0, 1, -3, 4, -3, 1, 0)
assert all(abs(p) == abs(q) for p, q in zip(SMOOTH, ZIGZAG))
ALT = ("Two graphs with dots at the seven places from minus 3 to 3. In picture a the values are 0, 1, 3, 4, 3, 1, 0 and make a "
       "smooth hill. In picture b they are 0, 1, minus 3, 4, minus 3, 1, 0 and jump up and down.")


@figure("q2-06-ex-grid", size=(FULL, 2.0), panels=2, share=True, alt=ALT)
def grid(a, b):
    k = 0.42
    for c, v in ((a, SMOOTH), (b, ZIGZAG)):
        for y in range(-4, 6):
            c.segment((-3.5, k * y), (3.5, k * y), color="light", width=style.GRID)
        for x in range(-3, 4):
            c.segment((x, -4 * k), (x, 5 * k), color="light", width=style.GRID)
            c.label((x, -4 * k), str(x), pos="below", size="footnotesize", gap=3)
        for y in (-4, -2, 0, 2, 4):
            c.label((-3.5, k * y), str(y), pos="left", size="footnotesize", gap=3)
        c.segment((-3.5, 0), (3.5, 0), color="ink", width=style.AXIS)
        c.path([(x, k * y) for x, y in zip(range(-3, 4), v)], color="muted", width=style.CTRL)
        for x, y in zip(range(-3, 4), v):
            c.point((x, k * y), color="accent", r=2.6)
        c.view(-4.2, 3.7, -2.3, 2.2)
    a.caption, b.caption = "a smooth function", "a function that jumps"
