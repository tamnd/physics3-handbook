"""F2, Chapter 8, fig:cmb-variance-weight. The uncertainty of a x1 + (1 - a) x2 against a (sec:cmb-weighted-mean).

The curve is sqrt(var_comb(a)) of _f2_08 for the phone pendulum, u = U_A, and the classmate's pendulum, u = U_B,
from a = 0 (the classmate's result alone) to a = 1 (the phone's). A dot marks the minimum U_MIN_AB at A_BEST, and a
hollow dot the plain mean, a = 1/2, with U_HALF_AB. The asserts check the printed numbers.
"""

import math

from _f2_08 import A_BEST, U_A, U_B, U_HALF_AB, U_MIN_AB, var_comb

from phb.figlib import figure
from phb.figlib import physics as ph

assert (f"{U_A:.4f}", f"{U_B:.4f}") == ("0.0193", "0.0108")
assert (f"{A_BEST:.3f}", f"{U_MIN_AB:.5f}", f"{U_HALF_AB:.4f}") == ("0.238", "0.00942", "0.0111")
assert U_HALF_AB > U_B > U_MIN_AB and abs(math.sqrt(var_comb(0)) - U_B) < 1e-15
assert abs(math.sqrt(var_comb(1)) - U_A) < 1e-15

ALT = ("A plot of the standard uncertainty u in m/s^2, from 0 to 0.022, against the weight a from 0 to 1. A curve "
       "starts at 0.0108 at a = 0, labelled classmate, falls to a minimum of 0.00942 at a = 0.238, marked with a dot, "
       "and rises to 0.0193 at a = 1, labelled phone. A hollow dot on the curve at a = 0.5, labelled plain mean, "
       "sits at 0.0111, a little above the start of the curve.")


@figure("f2-08-variance-weight", size=(4.6, 2.3), alt=ALT)
def variance_weight(c):
    f = ph.Frame(c, (0, 1), (0, 0.022), box=(0, 0, 3.6, 1.9))
    f.axes("a", "u", "", "m/s^2", xticks=(0, 0.25, 0.5, 0.75, 1), yticks=(0, 0.005, 0.010, 0.015, 0.020),
           yticklabels=["0", "0.005", "0.010", "0.015", "0.020"], grid=False, over=0.12)
    f.curve(lambda a: math.sqrt(var_comb(a)), 0, 1, color="accent")
    f.point(0, U_B, color="ink", r=1.6)
    c.label(f(0, U_B), r"\text{classmate}", pos="above right", gap=7)
    f.point(1, U_A, color="ink", r=1.6)
    c.label(f(1, U_A), r"\text{phone}", pos="right", gap=4)
    f.point(A_BEST, U_MIN_AB, color="accent", r=2.2)
    c.label(f(A_BEST, U_MIN_AB), rf"a = {A_BEST:.3f},\ u = {U_MIN_AB:.5f}", pos="below", gap=5)
    f.point(0.5, U_HALF_AB, color="ink", hollow=True, r=2.2)
    c.label(f(0.5, U_HALF_AB), rf"\text{{plain mean}},\ u = {U_HALF_AB:.4f}", pos="below right", gap=4)
