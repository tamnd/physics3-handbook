"""A1, Chapter 6, fig:dst-neighbourhood. What lies within 10 pc of the Sun, from the catalogue of Reyle et al. (2021):
(a) the 540 objects by kind: 355 stars that are not white dwarfs, 20 white dwarfs, 85 brown dwarfs and 77 planets
(the catalogue lists 375 stars, white dwarfs included); (b) the 339 systems by the number of stars and brown dwarfs
in them: 246 single, 69 double, 19 triple, 3 quadruple and 2 quintuple.
"""

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

KINDS = (("stars", 355), ("white dwarfs", 20), ("brown dwarfs", 85), ("planets", 77))
SYSTEMS = ((1, 246), (2, 69), (3, 19), (4, 3), (5, 2))
assert sum(n for _, n in KINDS) == 537 and KINDS[0][1] + KINDS[1][1] == 375
assert sum(n for _, n in SYSTEMS) == 339 and sum(n for m, n in SYSTEMS if m > 1) == 93

ALT = ("Two bar charts of the objects within 10 parsecs of the Sun. (a) By kind: 355 stars, 20 white dwarfs, 85 brown "
       "dwarfs and 77 planets. (b) The 339 systems by the number of their stars and brown dwarfs: 246 single, 69 "
       "double, 19 triple, 3 quadruple and 2 quintuple.")


def bars(c, f, items, labels_math: bool):
    for i, (name, n) in enumerate(items):
        x = i + 1
        c.path([f(x - 0.35, 0), f(x + 0.35, 0), f(x + 0.35, n), f(x - 0.35, n)], color="accent", width=0.4,
               closed=True, fill=tint("accent", 0.55))
        c.label(f(x, n), str(n), pos="above", gap=2, size="footnotesize")
        if labels_math:
            c.label(f(x, 0), str(name), pos="below", gap=2.5, size="footnotesize", tick=True)
        else:
            for j, word in enumerate(name.split()):
                c.text(f(x, 0), word, pos="below", gap=3 + 9 * j, size="footnotesize")


@figure("a1-06-neighbourhood", size=(FULL, 2.0), panels=2, share=False, ratios=(1.3, 1.0), alt=ALT)
def neighbourhood(a, b):
    fa = ph.Frame(a, (0.4, 4.6), (0, 440), box=(0, 0, 3.2, 2.0))
    fa.axes("", "", xticks=[], yticks=[0, 100, 200, 300, 400], grid=False, over=(0.0, 0.1))
    bars(a, fa, KINDS, False)
    a.text(fa(0.4, 440), "objects", pos="above right", gap=6)
    fb = ph.Frame(b, (0.4, 5.6), (0, 330), box=(0, 0, 2.4, 2.0))
    fb.axes("", "", xticks=[], yticks=[0, 100, 200, 300], grid=False, over=(0.0, 0.1))
    bars(b, fb, SYSTEMS, True)
    b.text(fb(0.4, 330), "systems", pos="above right", gap=6)
    b.text(fb(3.0, 0), "stars in the system", pos="below", gap=14)
