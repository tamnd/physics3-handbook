"""F2, Chapter 8, fig:cmb-g-methods. The sixteen values of G grouped by method (_f2_08, data/F2/codata-g).

One row per value, each a dot with a bar of one standard uncertainty, in units of 1e-11 m^3 kg^-1 s^-2. The rows come
in seven groups, from the top: fibre torsion balances in the dynamic mode (6) and with dynamic compensation (2), strip
torsion balances (3), a cryogenic torsion balance (1), suspended bodies (2), a stationary body (1) and atom
interferometry (1). The solid vertical line is the weighted mean with the correlations, G_M; the grey band is the CODATA
value 6.67430 +- 0.00015. The asserts check the numbers of the caption and that every bar lies inside the frame.
"""

from _f2_08 import G_CODATA, G_ID, G_M, G_METHOD, G_N, G_RB, G_U, G_U_CODATA, G_X

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

# (name in the figure, the test on the method of the data set), from the top
GROUPS = (("fibre, dynamic mode", lambda m: m.startswith("Fiber") and m.endswith("dynamic mode")),
          ("fibre, compensation", lambda m: m.startswith("Fiber") and m.endswith("dynamic compensation")),
          ("strip", lambda m: m.startswith("Strip torsion balance")),
          ("cryogenic", lambda m: m.startswith("Cryogenic torsion balance")),
          ("suspended body", lambda m: m.startswith("Suspended body")),
          ("stationary body", lambda m: m.startswith("Stationary body")),
          ("atom interferometry", lambda m: "atom interferometer" in m))
ROWS = [[i for i in range(G_N) if test(G_METHOD[i])] for _, test in GROUPS]
assert [len(r) for r in ROWS] == [6, 2, 3, 1, 2, 1, 1] and sorted(i for r in ROWS for i in r) == list(range(G_N))
assert f"{G_M:.6f}" == "6.674300" and (G_CODATA, G_U_CODATA) == (6.67430, 0.00015) and f"{G_RB:.2f}" == "3.61"
HI = sorted(range(G_N), key=lambda i: -G_X[i])[:2]
assert {G_ID[i] for i in HI} == {"BIPM-01", "BIPM-14"}
X0, X1 = 6.6705, 6.6765
assert X0 < min(x - u for x, u in zip(G_X, G_U)) and max(x + u for x, u in zip(G_X, G_U)) < X1
TEX = {"TR&D-96": r"TR\&D-96", "HUST_T-18": r"HUST\_T-18", "HUST_A-18": r"HUST\_A-18"}

PITCH, GAP, BASE = 0.36, 0.24, 0.5           # the rows, the gap between groups and the space above the axis
Y = {}
y = BASE + PITCH * (G_N - 1) + GAP * (len(GROUPS) - 1)
TOP = y + 0.3
for rows in ROWS:
    for i in rows:
        Y[i] = y
        y -= PITCH
    y -= GAP
assert abs(min(Y.values()) - BASE) < 1e-9

ALT = ("A plot of sixteen rows, one value of G in each, labelled at the left by its name, against a horizontal axis "
       "of G in units of 10^-11 m^3 kg^-1 s^-2 from 6.671 to 6.676. Each row has a dot with a horizontal error bar. "
       "The rows come in seven groups, named at the right: fibre, dynamic mode (NIST-82, TR&D-96, LANL-97, HUST-05, "
       "HUST-09, HUST_T-18); fibre, compensation (UWash-00, HUST_A-18); strip (BIPM-01, MSL-03, BIPM-14); cryogenic "
       "(UCI-14); suspended body (UWup-02, JILA-18); stationary body (UZur-06); and atom interferometry (LENS-14). A "
       "solid vertical line, labelled weighted mean, stands at 6.6743, inside a narrow grey band labelled CODATA. "
       "BIPM-01 and BIPM-14 lie farthest to the right, near 6.6755; LENS-14, HUST-05, NIST-82 and JILA-18 lie "
       "farthest to the left, between 6.6719 and 6.6726.")


@figure("f2-08-g-methods", size=(FULL, 3.4), alt=ALT)
def g_methods(c):
    f = ph.Frame(c, (X0, X1), (0, TOP), box=(0, 0, 7.0, TOP))
    lo, hi = G_CODATA - G_U_CODATA, G_CODATA + G_U_CODATA
    c.region([f(lo, 0), f(hi, 0), f(hi, TOP), f(lo, TOP)], color="muted", k=0.6)
    c.segment(f(G_M, 0), f(G_M, TOP), color="ink", width=style.CTRL)
    c.label(f(G_M, TOP), r"\text{weighted mean}", pos="above", gap=2)
    c.label(f(hi, BASE), r"\text{CODATA}", pos="right", gap=3, color="muted")
    c.path([f(X0, 0), f(X1, 0)], color="ink", width=style.AXIS)
    for t in (6.671, 6.672, 6.673, 6.674, 6.675, 6.676):
        c.tick(f(t, 0), (0, 1))
        c.label(f(t, 0), f"{t:.3f}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(f((X0 + X1) / 2, 0), ph.quantity("G", r"10^{-11}\,m^3\,kg^{-1}\,s^{-2}"), pos="below", gap=14)
    for (name, _), rows in zip(GROUPS, ROWS, strict=True):
        for i in rows:
            c.text(f(X0, Y[i]), TEX.get(G_ID[i], G_ID[i]), pos="left", gap=3)
        c.text(f(X1, (Y[rows[0]] + Y[rows[-1]]) / 2), name, pos="right", gap=4, color="muted")
    ys = [Y[i] for i in range(G_N)]
    f.errorbars(G_X, ys, xerr=G_U, color="accent", r=1.7, cap=2.6)
