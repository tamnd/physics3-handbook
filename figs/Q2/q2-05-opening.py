"""Q2, Chapter 5, fig:brk-opening. Strips of film on a bright window, with the brightness computed for ideal films: one
film lets a half through, crossed films nothing, and three films one eighth. grey() turns a brightness into a grey.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import grey, ket, overlap, strip, third  # noqa: E402

ALT = ("Two pictures of film strips on a white window. Picture a: a horizontal grey strip, film 1, and a "
       "vertical grey strip, film 2, cross. The square where they overlap is black. Picture b: the same two "
       "strips, with a third strip, film 3, at 45 degrees between them. Where it crosses the black square, the "
       "square is dark grey and no longer black. Two corners of the square stay black.")


@figure("q2-05-opening", size=(FULL, 2.55), panels=2, share=True, alt=ALT)
def opening(a, b):
    one, two, mid = strip(0, 1.75, 0.55), strip(90, 1.75, 0.55), strip(45, 1.75, 0.34)
    assert abs(third(45) / 2 - 0.125) < 1e-12
    for c, films in ((a, (one, two)), (b, (one, two, mid))):
        for f in films:
            c.region(f, color="ink", k=grey(0.5))
        if c is b:
            for f in (one, two):
                c.region(overlap(f, mid), color="ink", k=grey(0.25))
        c.region(overlap(one, two), color="ink", k=0.0)
        if c is b:
            c.region(overlap(overlap(one, two), mid), color="ink", k=grey(0.125))
        for t in (0, 90, 45)[:len(films)]:
            u, v = ket(t)
            c.segment((1.02 * u, 1.02 * v), (1.5 * u, 1.5 * v), color="ink", width=style.CURVE)
        c.text((1.75, 0), "film 1", pos="right", size="footnotesize", gap=3)
        c.text((0, 1.75), "film 2", pos="above", size="footnotesize", gap=3)
        c.view(-1.8, 2.5, -1.8, 2.05)
    b.text((1.03, 1.42), "film 3", pos="right", size="footnotesize", gap=6)
    a.caption, b.caption = "two films", "a third film between them"
