"""M2, Chapter 11, fig:wsp-exr-drum-pattern (an exercise). Three modes of a circular drum head seen from above,
unlabelled, for the reader to name: (a) (4, 1), four nodal diameters; (b) (2, 2), two nodal diameters and one nodal
circle at r = j_21/j_22 R = 0.610 R; (c) (0, 3), two nodal circles at r = j_01/j_03 R = 0.278 R and j_02/j_03 R =
0.638 R. With j_41 = 7.588, j_22 = 8.417, j_03 = 8.654 the frequencies are 3.155, 3.500 and 3.598 times f_01."""

from phb.figlib import FULL, figure

from _m2_11d import ZEROS, disc_mode_top

assert f"{ZEROS[(2, 1)] / ZEROS[(2, 2)]:.3f}" == "0.610"
assert [f"{ZEROS[(0, k)] / ZEROS[(0, 3)]:.3f}" for k in (1, 2)] == ["0.278", "0.638"]

ALT = ("Three discs seen from above, each a mode of a drum head with the parts that move up tinted red and those "
       "that move down grey, and dashed nodal lines. The first has four nodal diameters and no nodal circle inside "
       "the rim. The second has two nodal diameters at right angles and one nodal circle at about six tenths of the "
       "radius. The third has no nodal diameter and two nodal circles inside the rim.")


@figure("m2-11-exr-drum-pattern", size=(FULL * 0.8, 1.6), panels=3, alt=ALT)
def drum_pattern(a, b, c):
    disc_mode_top(a, 4, 1)
    disc_mode_top(b, 2, 2)
    disc_mode_top(c, 0, 3)
