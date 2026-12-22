"""T1, Chapter 5, fig:htr-conductivity. The thermal conductivity of 15 materials near room temperature, one row each.

The values, in W/(m K), are from Appendix A of Bergman and co-authors (2011): air 0.0263, polystyrene foam 0.027,
glass wool 0.038, cork 0.039, oak across the grain 0.17, plasterboard 0.17, water 0.613, brick 0.72, concrete and glass
1.4, ice 1.88, stainless steel 14.9, plain carbon steel 60.5, aluminium 237, copper 401, diamond 2300. Asserted: copper
over air is 15000, water over air 23.
"""

import math

from phb.figlib import WIDE, figure, style

ROWS = [("air", 0.0263), ("polystyrene foam", 0.027), ("glass wool", 0.038), ("cork", 0.039), ("oak", 0.17),
        ("water", 0.613), ("brick", 0.72), ("glass, concrete", 1.4), ("ice", 1.88), ("stainless steel", 14.9),
        ("carbon steel", 60.5), ("aluminium", 237.0), ("copper", 401.0), ("diamond", 2300.0)]
assert all(p[1] < q[1] for p, q in zip(ROWS, ROWS[1:]))
assert round(401 / 0.0263, -3) == 15000 and round(0.613 / 0.0263) == 23

L0, L1 = -2, 4
SX, DY = 0.45, 0.2
TOP = DY * (len(ROWS) + 0.4)
ALT = ("A chart of the thermal conductivity of fourteen materials on a logarithmic scale from 0.01 to 10000 watts per "
       "metre and kelvin, one row each. From the bottom: air 0.026, polystyrene foam 0.027, glass wool 0.038, cork "
       "0.039, oak 0.17, water 0.61, brick 0.72, glass and concrete 1.4, ice 1.9, stainless steel 15, carbon steel "
       "61, aluminium 237, copper 401 and diamond 2300.")


def x(lg: float) -> float:
    return (lg - L0) * SX


@figure("t1-05-conductivity", size=(WIDE, 3.2), alt=ALT)
def conductivity(c):
    for d in range(L0, L1 + 1):
        c.path([(x(d), 0), (x(d), TOP)], color="light", width=style.GRID)
        c.tick((x(d), 0), (0, 1))
        c.label((x(d), 0), f"10^{{{d}}}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.path([(0, 0), (x(L1) + 0.12, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0, 0), (0, TOP)], color="ink", width=style.AXIS)
    c.label((x(1), -0.2), r"k\ (\mathrm{W}/(\mathrm{m\,K}))", pos="below", gap=3)
    for i, (name, k) in enumerate(ROWS):
        y = DY * (i + 0.7)
        c.path([(0, y), (x(math.log10(k)), y)], color="muted", width=style.CONSTR, dash="dotted")
        c.point((x(math.log10(k)), y), color="accent", r=2.4)
        c.text((0, y), name, pos="left", gap=4, size="footnotesize")
