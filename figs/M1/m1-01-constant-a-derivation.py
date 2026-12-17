"""M1, Chapter 1, fig:constant-a-derivation. The area under a straight v-t graph: rectangle v0 t plus triangle a t^2 / 2.

Drawn with v0 = 2 and a = 1 in units of the drawing up to t = 4, so the rectangle has area 8 and the triangle 8; the
labels are symbolic, the numbers only fix the shape.
"""

from _m1_01 import Frame

from phb.figlib import WIDE, figure

V0, A, T = 2.0, 1.0, 4.0
assert V0 * T == 8 and A * T * T / 2 == 8

ALT = ("A velocity graph with a straight line rising from v nought at time zero to v nought plus a t at time t. The "
       "area under it is split into a lower rectangle of height v nought, marked v nought t, and an upper triangle "
       "of height a t, marked one half a t squared. A brace on the right marks the height a t.")


@figure("m1-01-constant-a-derivation", size=(WIDE, 2.5), alt=ALT)
def deriv(c):
    f = Frame(c, (0, 5.0), (0, 7.0), (0, 0, 7.0, 4.4))
    f.axes(ylabel="v", xlabel="t", xticks=[T], xticklabels=["t"], yticks=[V0, V0 + A * T],
           yticklabels=["v_0", "v_0 + at"], grid=False)
    c.region([f(0, 0), f(T, 0), f(T, V0), f(0, V0)], color="series1", k=0.85)
    c.region([f(0, V0), f(T, V0), f(T, V0 + A * T)], color="series2", k=0.75)
    c.helper(f(0, V0), f(T, V0))
    c.helper(f(T, 0), f(T, V0 + A * T))
    c.helper(f(0, V0 + A * T), f(T, V0 + A * T))
    c.curve([f(0, V0), f(T, V0 + A * T)], color="series1")
    c.label(f(T / 2, V0 / 2), "v_0 t", pos="center")
    c.label(f(T * 0.68, V0 + A * T * 0.33), "\\tfrac12 a t^2", pos="center")
    c.brace(f(T + 0.12, V0 + A * T), f(T + 0.12, V0), "at")
