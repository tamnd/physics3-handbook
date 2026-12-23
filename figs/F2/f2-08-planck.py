"""F2, Chapter 8, fig:cmb-planck. The eight values of h of planck-2017 and the means of the two methods (_f2_08).

One row per value, in units of 1e-34 J s, each a dot with a bar of one standard uncertainty: the four Kibble balances
filled at the top, the four silicon spheres (XRCD) open below. A shaded band across the rows of each method is its
weighted mean +- its u, H_MK and H_MS. The solid vertical line is the weighted mean of all eight, H_M, and the dashed
one the value fixed in 2019, H_FIXED; the two lie only 7e-9 apart, so their labels sit on either side. The asserts
check the numbers of the caption and that every bar lies inside the frame.
"""

from _f2_08 import H_FIXED, H_ID, H_M, H_METHOD, H_MK, H_MS, H_U, H_UMK, H_UMS, H_X

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

K = [i for i, m in enumerate(H_METHOD) if m == "Kibble balance"]
S = [i for i, m in enumerate(H_METHOD) if m == "XRCD"]
assert len(K) == len(S) == 4 and len(H_X) == 8
assert (f"{H_MK:.9f}", f"{H_UMK:.9f}") == ("6.626070064", "0.000000049")
assert (f"{H_MS:.9f}", f"{H_UMS:.9f}") == ("6.626070292", "0.000000059")
assert f"{H_M:.9f}" == "6.626070157" and H_FIXED == 6.62607015
assert H_MS - H_UMS > H_MK + H_UMK                       # the spheres lie to the right of the balances
X0, X1 = 6.6260688, 6.6260712
assert X0 < min(x - u for x, u in zip(H_X, H_U)) and max(x + u for x, u in zip(H_X, H_U)) < X1

PITCH, GAP, BASE = 0.42, 0.3, 0.45
Y = {}
y = BASE + PITCH * 7 + GAP
TOP = y + 0.3
for rows in (K, S):
    for i in rows:
        Y[i] = y
        y -= PITCH
    y -= GAP
assert abs(min(Y.values()) - BASE) < 1e-9

ALT = ("A plot of eight rows, one value of the Planck constant in each, labelled at the left by its name, against a "
       "horizontal axis of h in units of 10^-34 J s from 6.626069 to 6.626071. Each row has a dot with a horizontal "
       "error bar. The top four, NIST-15, NRC-17, NIST-17 and LNE-17, are filled dots and are named Kibble balances at "
       "the right; the bottom four, IAC-11, IAC-15, IAC-17 and NMIJ-17, are open dots named silicon spheres. A narrow "
       "shaded band crosses the top four rows near 6.62607006 and another crosses the bottom four near 6.62607029. "
       "A solid vertical line labelled mean of eight and a dashed vertical line labelled fixed in 2019 run through "
       "all the rows almost on top of each other, near 6.62607015.")


@figure("f2-08-planck", size=(FULL, 2.9), alt=ALT)
def planck(c):
    f = ph.Frame(c, (X0, X1), (0, TOP), box=(0, 0, 7.0, TOP))
    for rows, m, u in ((K, H_MK, H_UMK), (S, H_MS, H_UMS)):
        y0, y1 = Y[rows[-1]] - PITCH / 2, Y[rows[0]] + PITCH / 2
        c.region([f(m - u, y0), f(m + u, y0), f(m + u, y1), f(m - u, y1)], color="accent", k=0.65)
    c.segment(f(H_M, 0), f(H_M, TOP), color="ink", width=style.CTRL)
    c.segment(f(H_FIXED, 0), f(H_FIXED, TOP), color="ink", width=style.CTRL, dash="dashed")
    c.text(f(H_M, TOP), "mean of eight", pos="above right", gap=2)
    c.text(f(H_FIXED, TOP), "fixed in 2019", pos="above left", gap=2)
    c.path([f(X0, 0), f(X1, 0)], color="ink", width=style.AXIS)
    for k in range(5):
        t = 6.626069 + 0.0000005 * k
        c.tick(f(t, 0), (0, 1))
        if k % 2 == 0:
            c.label(f(t, 0), f"{t:.6f}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(f((X0 + X1) / 2, 0), ph.quantity("h", r"10^{-34}\,J\,s"), pos="below", gap=14)
    for rows, name, hollow in ((K, "Kibble balances", False), (S, "silicon spheres", True)):
        for i in rows:
            c.text(f(X0, Y[i]), H_ID[i], pos="left", gap=3)
        c.text(f(X1, (Y[rows[0]] + Y[rows[-1]]) / 2), name, pos="right", gap=4, color="muted")
        f.errorbars([H_X[i] for i in rows], [Y[i] for i in rows], xerr=[H_U[i] for i in rows], color="accent",
                    r=1.9, cap=2.6, hollow=hollow)
