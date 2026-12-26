"""F4, Chapter 10, fig:bsl-lab-expect. The spectrum an ideal head predicts for the three strikes of the lab.

Each mode of the first ten is a stem at f/f_01 = j_{n,k}/j_{0,1} with the height E/E_01 of eq:bsl-strike (energy() of
_f4_10b), over the energy of (0, 1) for the same strike. (a) At C (r0 = 0): only (0, 1), (0, 2) and (0, 3), at 1, 2.33
and 3.66. (b) At H (r0 = 1/2): 1, 2.50, 2.16, 0.15, 1.57, 0.24, 1.04, 1.55, 1.03, 0.64 (asserted to two digits).
(c) At H with a fingertip at C: the same stems for n >= 1, and open circles on the axis where the modes with n = 0
were. The heights stay over E_01 of (b).
"""

from _f4_10 import zero
from _f4_10b import energy

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TEN = [(0, 1), (1, 1), (2, 1), (0, 2), (3, 1), (1, 2), (4, 1), (2, 2), (0, 3), (5, 1)]
X = [zero(n, k) / zero(0, 1) for n, k in TEN]
C = [energy(n, k, 0.0) / energy(0, 1, 0.0) for n, k in TEN]
H = [energy(n, k, 0.5) / energy(0, 1, 0.5) for n, k in TEN]
assert [round(v, 2) for v in C] == [1.0, 0, 0, 2.33, 0, 0, 0, 0, 3.66, 0]
assert [round(v, 2) for v in H] == [1.0, 2.5, 2.16, 0.15, 1.57, 0.24, 1.04, 1.55, 1.03, 0.64]
assert [round(x, 3) for x in X] == [1.0, 1.593, 2.136, 2.295, 2.653, 2.917, 3.155, 3.5, 3.598, 3.647]

ALT = ("Three spectra of a drum head, each a set of vertical stems against the frequency over that of the lowest "
       "mode, from 1 to about 3.7. (a) A strike at the centre: three stems, of heights 1, 2.33 and 3.66, at 1, "
       "2.30 and 3.60. (b) A strike halfway out: ten stems, the tallest 2.50 at 1.59, and a short one of 0.15 at "
       "2.30. (c) The same strike with a fingertip at the centre: the stems at 1, 2.30 and 3.60 are gone, and open "
       "circles on the axis mark where they were.")


def chart(c, vals, gone=False):
    f = ph.Frame(c, (0.6, 4.0), (0, 4.0), box=(0, 0, 1.45, 1.5))
    f.axes("f/f_{01}", "E/E_{01}", "", "", xticks=[1, 2, 3, 4], yticks=[0, 1, 2, 3, 4], grid=True)
    for (n, _), x, v in zip(TEN, X, vals, strict=True):
        if gone and n == 0:
            f.point(x, 0.0, color="ink", hollow=True, r=1.8)
        elif v > 0.005:
            c.path([f(x, 0), f(x, v)], color="accent", width=style.VECTOR)
            f.point(x, v, color="accent", r=1.6)
    return f


@figure("f4-10-lab-expect", size=(FULL, 2.0), panels=3, share=False, alt=ALT)
def lab_expect(a, b, d):
    f = chart(a, C)
    for i in (0, 3, 8):
        a.label(f(X[i], C[i]), f"{C[i]:.2f}", pos="left" if i == 8 else "above", size="small", gap=2)
    a.caption = "at C"
    chart(b, H)
    b.caption = "at H"
    chart(d, H, gone=True)
    d.caption = "at H, finger at C"
