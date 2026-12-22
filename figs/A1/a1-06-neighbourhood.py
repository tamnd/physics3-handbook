"""A1, Chapter 6, fig:dst-neighbourhood. What lies within 10 pc of the Sun, from the catalogue of Reyle et al. (2021):
(a) the 540 objects by type, from Table 3 of the paper: 68 of the spectral types A to K (4 A, 8 F, 18 G, 38 K), 249
of type M, 85 of the types L, T and Y (21, 45 and 19), 20 white dwarfs (D), 41 with no spectral type, and 77 planets;
(b) the 339 systems by the number of stars and brown dwarfs
in them: 246 single, 69 double, 19 triple, 3 quadruple and 2 quintuple.
"""

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

KINDS = (("A to K", 4 + 8 + 18 + 38), ("M", 249), ("L to Y", 21 + 45 + 19), ("white|dwarfs", 20), ("no|type", 41),
         ("planets", 77))
SYSTEMS = ((1, 246), (2, 69), (3, 19), (4, 3), (5, 2))
assert sum(n for _, n in KINDS) == 540
assert sum(n for _, n in SYSTEMS) == 339 and sum(n for m, n in SYSTEMS if m > 1) == 93
assert sum(m * n for m, n in SYSTEMS) == 540 - 77 and sum(m * n for m, n in SYSTEMS if m > 1) == 217

ALT = ("Two bar charts of the objects within 10 parsecs of the Sun. (a) By type: 68 of the spectral types A to K, 249 "
       "of type M, 85 of the types L, T and Y, 20 white dwarfs, 41 with no type and 77 planets. (b) The 339 systems by the number of their stars and brown dwarfs: 246 single, 69 "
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
            for j, word in enumerate(name.split("|")):
                c.text(f(x, 0), word, pos="below", gap=3 + 9 * j, size="footnotesize")


@figure("a1-06-neighbourhood", size=(FULL, 2.0), panels=2, share=False, ratios=(1.9, 1.0), alt=ALT)
def neighbourhood(a, b):
    fa = ph.Frame(a, (0.4, 6.6), (0, 290), box=(0, 0, 4.4, 2.0))
    fa.axes("", "", xticks=[], yticks=[0, 100, 200], grid=False, over=(0.0, 0.1))
    bars(a, fa, KINDS, False)
    a.text(fa(0.4, 290), "objects", pos="above right", gap=6)
    fb = ph.Frame(b, (0.4, 5.6), (0, 290), box=(0, 0, 2.4, 2.0))
    fb.axes("", "", xticks=[], yticks=[0, 100, 200], grid=False, over=(0.0, 0.1))
    bars(b, fb, SYSTEMS, True)
    b.text(fb(0.4, 290), "systems", pos="above right", gap=6)
    b.text(fb(3.0, 0), "stars in the system", pos="below", gap=14)
