"""R1, Chapter 1, fig:gal-maxwell. The speeds that Maxwell compared in A Dynamical Theory of the Electromagnetic
Field (1865), Part VI, in metres per second: the ratio of the electric units of Weber and Kohlrausch, 310 740 000, and
three values of the speed of light, Fizeau 314 858 000, Foucault 298 000 000 and the aberration of starlight
308 000 000 (the values of exr:gal-maxwell-spread). The grey line is the modern c. The four values spread by 6 percent
of the smallest.
"""

from _r1_01 import C

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ROWS = [("Weber and Kohlrausch, electrical", 310.74e6, "accent"),
        ("Fizeau, toothed wheel", 314.858e6, "ink"),
        ("Foucault, turning mirror", 298.0e6, "ink"),
        ("aberration of starlight", 308.0e6, "ink")]
VALUES = [v for _, v, _ in ROWS]
assert round((max(VALUES) - min(VALUES)) / min(VALUES) * 100) == 6
assert min(VALUES) < 310.74e6 < max(VALUES)        # the electrical value falls among the optical ones

ALT = ("A chart with four rows. Each row has a dot on a scale of speed from 2.9 to 3.2 times 10 to the 8 metres per "
       "second. The top row, the electrical measurement of Weber and Kohlrausch, is at 3.107. Below it are three "
       "measurements of the speed of light: Fizeau at 3.149, Foucault at 2.980 and the aberration of starlight at "
       "3.080. A grey vertical line marks the modern value, 2.998.")


@figure("r1-01-maxwell-1865", size=(0.9 * WIDE, 1.8), aspect="auto", alt=ALT)
def maxwell(c):
    f = ph.Frame(c, (2.9, 3.2), (0, 4.6), box=(0, 0, 3.0, 2.0))
    f.axes("v", "", r"10^{8}\ m/s", "", xticks=[2.9, 3.0, 3.1, 3.2], yticks=[], grid=False, over=(0.15, 0.0))
    c.segment(f(C / 1e8, 0), f(C / 1e8, 4.4), color="muted", width=style.VECTOR)
    c.label(f(C / 1e8, 4.4), "c", pos="above", color="mutedtext")
    for i, (name, v, col) in enumerate(ROWS):
        y = 3.8 - 0.95 * i
        c.segment(f(2.9, y), f(3.2, y), color="light", width=style.GRID)
        f.point(v / 1e8, y, color=col, r=2.4)
        c.text(f(2.9, y), name, pos="left", gap=4)
