"""F4, Chapter 11, fig:grn-lab-expect. What lab:grn-elastic-cord should find on the cord of the opening.

From _f4_11: L = 1.20 m, FT = 6.0 N, bags of 50 g (F/FT = 0.0818). (a) The dip under one bag against its place x',
F x'(L - x')/(FT L) in mm, the parabola in the accent, with the dots at the flags: 18.4 mm at 30 cm and 90 cm and
24.5 mm at 60 cm (asserted). (b) The cord under two bags at 30 cm and 80 cm, u = -dip in mm (accent), with the dots
at the flags where the dips are read: 26.6 mm at 30 cm, 28.6 mm at 60 cm and 30.0 mm at 80 cm (asserted).
"""

import numpy as np

from _f4_11 import BAG, FT, G0, L, cord_dip

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

K = BAG * G0 / FT
XS = np.linspace(0, L, 601)
ONE = [(x, 1e3 * K * x * (L - x) / L) for x in (0.3, 0.6, 0.9)]
TWO = [(0.30, BAG), (0.80, BAG)]
READ = [(x, 1e3 * float(cord_dip(x, TWO))) for x in (0.3, 0.6, 0.8)]
assert [round(d, 1) for _, d in ONE] == [18.4, 24.5, 18.4]
assert [round(d, 1) for _, d in READ] == [26.6, 28.6, 30.0]

ALT = ("(a) The dip under one bag of 50 grams against the place of the bag along a cord 1.2 metres long: a parabola, "
       "zero at the posts and deepest at the middle, with dots at 18.4 millimetres for a quarter and three quarters "
       "and 24.5 millimetres for the middle. (b) The cord under two bags at 30 and 80 centimetres, drawn downward: "
       "three straight pieces, 26.6 millimetres down at the first bag, 28.6 at the middle and 30.0 at the second bag.")


@figure("f4-11-lab-expect", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def lab_expect(a, b):
    f = ph.Frame(a, (0, L), (0, 30), box=(0, 0, 2.4, 1.6))
    f.axes("x'", "d", "m", "mm", xticks=[0, 0.3, 0.6, 0.9, 1.2], yticks=[0, 10, 20], grid=False)
    f.curve((XS, 1e3 * K * XS * (L - XS) / L), color="accent", width=style.CURVE)
    for (x, d), pos in zip(ONE, ("left", "above", "right")):
        f.point(x, d, color="accent", r=1.8)
        a.label(f(x, d), f"{d:.1f}", pos=pos, size="small", gap=3)
    a.caption = "one bag, moved along"

    g = ph.Frame(b, (0, L), (-36, 4), box=(0, 0, 2.4, 1.6))
    g.axes("x", "u", "m", "mm", xticks=[0, 0.3, 0.6, 0.9, 1.2], yticks=[-30, -20, -10, 0], xat=0, grid=False)
    g.curve(([0, 0.3, 0.8, L], [0] + [-1e3 * float(cord_dip(x, TWO)) for x in (0.3, 0.8)] + [0]), color="accent",
            width=style.CURVE)
    for (x, d), pos in zip(READ, ("below left", "below", "below right")):
        g.point(x, -d, color="accent", r=1.8)
        b.label(g(x, -d), f"{d:.1f}", pos=pos, size="small", gap=3)
    b.caption = "two bags"
