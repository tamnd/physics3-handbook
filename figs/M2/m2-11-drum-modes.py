"""M2, Chapter 11, fig:wsp-drum-modes. The six lowest modes of a circular membrane with a fixed rim, seen from
above: (m, n) has m nodal diameters and n nodal circles, the rim counted. The sign of the displacement at one
instant is tinted, the nodal lines are dashed. Above each disc, f_mn/f_01 = j_mn/j_01 from the table of zeros:
1.000, 1.593, 2.136, 2.295, 2.653, 2.917."""

from phb.figlib import FULL, figure

from _m2_11d import TABLE, ZEROS, disc_mode_top

ORDER = ((0, 1), (1, 1), (2, 1), (0, 2), (3, 1), (1, 2))
RATIOS = [f"{TABLE[k] / TABLE[(0, 1)]:.3f}" for k in ORDER]
assert RATIOS == ["1.000", "1.593", "2.136", "2.295", "2.653", "2.917"]
assert [f"{ZEROS[k] / ZEROS[(0, 1)]:.3f}" for k in ORDER] == RATIOS

ALT = ("Six discs seen from above, the six lowest modes of a drum head, with the parts that move up tinted red and "
       "those that move down grey. Mode (0, 1): the whole disc moves together, frequency 1.000 times the lowest. "
       "Mode (1, 1): one nodal diameter, 1.593. Mode (2, 1): two nodal diameters at right angles, 2.136. Mode (0, 2): "
       "one nodal circle inside the rim, 2.295. Mode (3, 1): three nodal diameters, 2.653. Mode (1, 2): one nodal "
       "diameter and one nodal circle, 2.917.")


@figure("m2-11-drum-modes", size=(FULL, 3.2), panels=6, cols=3, alt=ALT)
def drum_modes(*cs):
    for c, (m, n), r in zip(cs, ORDER, RATIOS, strict=True):
        disc_mode_top(c, m, n, 1.0)
        c.label((0, 1), f"f_{{{m}{n}}} = {r}\\,f_{{01}}", pos="above", gap=3)
        c.caption = f"$({m}, {n})$"
