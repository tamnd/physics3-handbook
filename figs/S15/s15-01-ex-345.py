"""S15, Chapter 1, fig:fan-ex-345 (ex:fan-345). The ramp of the example as a right triangle to scale: length
L = 5.0 m along the slope, height h = 3.0 m and base d = 4.0 m, with the angle theta at its foot and the right
angle marked.
"""

from _s15_01a import mid, R345

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 0.5                         # units of the drawing for each metre

ALT = ("A right triangle standing on the floor, a ramp that rises to the right. Its slanted side is marked L equals "
       "5.0 m, its upright side on the right h equals 3.0 m, and its bottom side d equals 4.0 m. The angle theta is "
       "marked at the foot of the ramp, and a small square marks the right angle.")


@figure("s15-01-ex-345", size=(3.1, 1.75), alt=ALT)
def ex_345(c):
    h, d, L = (K * x for x in R345)
    A, B, C = (0.0, 0.0), (d, 0.0), (d, h)
    c.path([A, B, C], color="ink", width=style.VECTOR, closed=True, fill="muted!20")
    ph.ground(c, -0.15, d + 0.2, 0.0)
    c.right_angle(B, A, C, s=6)
    c.angle(A, B, C, r"\theta", r=17)
    c.label(mid(A, C), r"L = 5.0\,\mathrm{m}", pos="above left", gap=3)
    c.label(mid(B, C), r"h = 3.0\,\mathrm{m}", pos="right", gap=4)
    c.label(mid(A, B), r"d = 4.0\,\mathrm{m}", pos="below", gap=9)
