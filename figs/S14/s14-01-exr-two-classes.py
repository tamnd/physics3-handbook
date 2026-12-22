"""S14, Chapter 1, fig:msr-exr-two-classes. Dot plots of the hand times of one fall by two classes (made-up readings).

Class A: mean 2.456 s, range 0.10 s, all about 0.15 s too long. Class B: mean 2.307 s, range 0.31 s. The dashed line
is the acoustic time, 2.31 s (exr:msr-two-classes).
"""

from _s14_01 import stack_dots

from phb.figlib import figure, style

A = [2.41, 2.43, 2.44, 2.45, 2.45, 2.46, 2.46, 2.47, 2.48, 2.51]
B = [2.14, 2.20, 2.24, 2.28, 2.30, 2.32, 2.35, 2.38, 2.41, 2.45]
ACOUSTIC = 2.31
assert abs(sum(A) - 24.56) < 1e-9 and abs(sum(B) - 23.07) < 1e-9
LO, HI, U, STEP = 2.10, 2.55, 10.0, 0.14

ALT = ("Two dot plots one above the other on time axes from 2.10 to 2.55 seconds. Row A: ten dots close together "
       "from 2.41 to 2.51 seconds. Row B: ten dots spread from 2.14 to 2.45 seconds. A dashed vertical line through "
       "both rows at 2.31 seconds is marked acoustic.")


def X(t):
    return (t - LO) * U


@figure("s14-01-exr-two-classes", size=(4.8, 2.0), alt=ALT)
def classes(c):
    for y0, name, data in ((0.9, "A", A), (0.0, "B", B)):
        c.path([(X(LO) - 0.1, y0), (X(HI) + 0.2, y0)], color="ink", width=style.AXIS, arrow="->")
        for k in range(46):
            t = LO + k * 0.01
            major = k % 5 == 0
            c.tick((X(t), y0), (0, 1), length=4.0 if major else 2.0)
            if major:
                c.label((X(t), y0), f"{t:.2f}", pos="below", size="footnotesize", gap=3, tick=True)
        c.label((X(LO) - 0.15, y0 + 0.15), name, pos="left")
        stack_dots(c, data, X, y0, STEP, r=2.2)
    c.label((X(HI) + 0.25, 0.0), r"t\;(\mathrm{s})", pos="right", gap=3)
    c.path([(X(ACOUSTIC), -0.05), (X(ACOUSTIC), 1.45)], color="muted", width=style.VECTOR, dash="dashed")
    c.text((X(ACOUSTIC), 1.45), "acoustic", pos="above")
