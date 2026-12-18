"""E1, Chapter 2, fig:efl-opening. The field-line map of the charges +2q and -q, computed: 24 lines leave +2q, and
12 of them end on -q; the other 12 go out to large distances, as the lines of a charge +q seen from far away. The
field is zero at x = (sqrt 2 + 1)/(sqrt 2 - 1) = 5.83 on the axis, to the right of -q. The separatrix through that
point, dashed and grey, divides the lines that end on -q from the lines that go away."""

import math

from _e1_02 import charge, draw_lines, field, lines, thin, trace

from phb.figlib import FULL, figure

CHARGES = [(2.0, (-1.0, 0.0)), (-1.0, (1.0, 0.0))]
BOX = (-4.2, 7.2, -3.05, 3.05)
X0 = (math.sqrt(2) + 1) / (math.sqrt(2) - 1)
assert abs(field(CHARGES, (X0, 0.0))[0]) < 1e-12 and abs(X0 - 5.83) < 0.005
ALT = ("The field lines of a charge +2q on the left and a charge -q on the right, two units apart. Twenty-four lines "
       "leave +2q. Twelve of them curve round and end on -q; the other twelve go out of the picture. On the axis to "
       "the right of -q a point marks where the field is zero. A dashed grey curve through this point comes from +2q "
       "above and below and divides the lines that end on -q from those that go away.")


@figure("e1-02-opening", size=(FULL, 2.9), alt=ALT)
def opening(c):
    paths = lines(CHARGES, per_unit=12, box=(-12, 14, -12, 12), r0=0.13, h=0.015, offset=0.0)
    ends = sum(1 for p in paths if abs(p[-1][0] - 1.0) < 0.2 and abs(p[-1][1]) < 0.2)
    assert len(paths) == 24 and ends == 12, (len(paths), ends)
    c.view(*BOX)
    draw_lines(c, paths, heads=(0.4,), clip=BOX)
    # the separatrix: from the zero of the field back to +2q (up and down), and along the axis both ways
    for sy in (1, -1):
        pts, end = trace(CHARGES, (X0, sy * 0.002), -1.0, (-12, 14, -12, 12), 0.01, 20000, stop=0.13)
        assert end == 0, end
        for piece in thin(pts, BOX):
            c.path(piece, color="muted", width=0.6, dash="dashed")
    c.path([(1.15, 0.0), (BOX[1], 0.0)], color="muted", width=0.6, dash="dashed")
    charge(c, (-1.0, 0.0), 2, r=0.17, label="+2q", pos="above left")
    charge(c, (1.0, 0.0), -1, r=0.17, label="-q", pos="above right")
    c.point((X0, 0.0), color="ink", hollow=True, r=2.2)
    c.label((X0, 0.0), r"\mathbf{E} = 0", pos="below right", gap=5, halo=True)
