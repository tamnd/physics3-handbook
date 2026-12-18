"""E1, Chapter 1, fig:chg-bead. The free-body diagram of the floating bead of @ex:chg-bead.

A ball with Q = 50 nC fixed on an insulating stand; a bead with q = 2.0 nC at rest 5.0 cm above it. The Coulomb force
k q Q / r^2 = 3.6e-4 N points up and the weight mg points down; the two arrows have the same length. m = 37 mg.
"""

from _e1_01 import K, charge, sphere

from phb.figlib import figure, style

FORCE = "series3"   # the force arrows: a series colour, since the charges use series colours too

Q, q, r, g = 50e-9, 2.0e-9, 0.050, 9.8
F = K * q * Q / r ** 2
assert round(F, 5) == 3.6e-4 and round(F / g * 1e6) == 37      # F in N, m in mg

D = 2.6          # the drawing distance of 5.0 cm
L_ARROW = 0.95   # both arrows, F and mg, have this length: they balance

ALT = ("A small fixed ball with charge Q at the bottom and a bead with charge q 5 cm above it. On the bead, the "
       "Coulomb force F points up and the weight mg points down, with equal lengths.")


@figure("e1-01-bead", size=(2.6, 2.8), alt=ALT)
def bead(c):
    sphere(c, (0, 0), 0.32, stand=0.8)
    charge(c, (0, 0), 0.32, 1)
    c.label((0.32, 0), "Q", pos="right")
    charge(c, (0, D), 0.14, 1)
    c.label((0.16, D), "q", pos="right")
    c.arrow((0, D + 0.14), (0, D + 0.14 + L_ARROW), color=FORCE, width=style.CURVE, label="\\mathbf{F}", pos="right")
    c.arrow((0, D - 0.14), (0, D - 0.14 - L_ARROW), color=FORCE, width=style.CURVE, label="m\\mathbf{g}",
            pos="right")
    x = -0.85
    c.segment((x, 0), (x, D), color="ink", width=style.CTRL)
    c.tick((x, 0), (1, 0), length=4)
    c.tick((x, D), (1, 0), length=4)
    c.helper((x, 0), (-0.34, 0))
    c.helper((x, D), (-0.16, D))
    c.label((x, D / 2), "5.0\\ \\mathrm{cm}", pos="left", size="footnotesize")
