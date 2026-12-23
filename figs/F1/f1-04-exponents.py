"""F1, Chapter 4, fig:dan-exponents. The exponents of the pendulum as a linear system. The columns hold the exponents
of L, M and T of L, m and g, with the unknown powers x, y and z over them, and the column of T is the right side.
Each row is one equation, written to its right in the accent, and the solution and the law are under the table.
"""

from phb.figlib import FULL, figure, style, tint

COLS = [("L^{x}", (1, 0, 0)), ("m^{y}", (0, 1, 0)), ("g^{z}", (1, 0, -2))]
RHS = (0, 0, 1)
EQS = ["x + z = 0", "y = 0", "-2z = 1"]
BASE = [r"\mathsf{L}", r"\mathsf{M}", r"\mathsf{T}"]
XS = [1.0, 1.55, 2.1]
X_RHS = 2.85
YS = [1.35, 1.0, 0.65]

# the solution of the three rows
z = RHS[2] / -2
x = -z
y = 0
assert (x + z, y, -2 * z) == RHS and (x, y, z) == (0.5, 0, -0.5)

ALT = ("A table of numbers with three rows marked L, M and T in sans-serif letters on the left. Over the first three "
       "columns are L to the x, m to the y and g to the z. The column of L holds 1, 0, 0; the column of m holds 0, 1, "
       "0; the column of g holds 1, 0, minus 2. A vertical line separates a fourth column under T, which holds 0, 0, "
       "1 and is shaded. To the right of the rows, in the accent, are the equations x plus z equals 0, y equals 0 and "
       "minus 2 z equals 1. Under the table: x equals 1/2, y equals 0, z equals minus 1/2, and T equals C times the "
       "square root of L over g.")


@figure("f1-04-exponents", size=(FULL, 2.2), alt=ALT)
def exponents(c):
    c.rounded_rect(X_RHS - 0.25, 0.45, X_RHS + 0.25, 1.55, 0.05, color="accent", width=0.5,
                   fill=tint("accent", 0.88))
    for xx, (name, _) in zip(XS, COLS):
        c.label((xx, 1.75), name, pos="center")
    c.label((X_RHS, 1.75), "T", pos="center")
    for yy, b in zip(YS, BASE):
        c.label((0.5, yy), b, pos="center", color="mutedtext")
    for xx, (_, col) in zip(XS, COLS):
        for yy, e in zip(YS, col):
            c.label((xx, yy), str(e), pos="center")
    for yy, e in zip(YS, RHS):
        c.label((X_RHS, yy), str(e), pos="center")
    c.path([(X_RHS - 0.38, 0.45), (X_RHS - 0.38, 1.55)], color="ink", width=style.AXIS)
    c.path([(0.75, 1.55), (3.2, 1.55)], color="muted", width=style.GRID)
    for yy, eq in zip(YS, EQS):
        c.label((3.6, yy), eq, pos="right", color="accent", gap=0)
    c.path([(0.3, 0.32), (5.1, 0.32)], color="muted", width=style.GRID)
    c.label((0.3, 0.05), r"x = 1/2,\quad y = 0,\quad z = -1/2", pos="right", gap=0)
    c.label((3.35, 0.05), r"T = C\sqrt{L/g}", pos="right", gap=0, color="accent")
