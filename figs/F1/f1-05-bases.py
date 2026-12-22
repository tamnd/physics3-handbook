"""F1, Chapter 5, fig:bpi-bases. The groups of the drag on a sphere (F, rho, v, D, eta) as points of a plane: a group
is fixed by the exponent a of F and the exponent b of eta, because the exponents of rho, v and D then follow from the
dimensions. The integer points are the groups with integer exponents. Two bases of the plane are drawn as arrows from
the origin: C_D and Re in the accent, and C_D Re^2 and Re in black, dashed.
"""

from phb.figlib import WIDE, figure, style

from _f1_01 import Frame

AR, BR = (-1.5, 2.5), (-3.5, 1.5)
GROUPS = {(1, 0): r"C_\mathrm{D}", (0, -1): r"\mathrm{Re}", (1, -1): r"C_\mathrm{D}\mathrm{Re}",
          (1, -2): r"C_\mathrm{D}\mathrm{Re}^{2}"}
POS = {(1, 0): "above right", (0, -1): "left", (1, -1): "right", (1, -2): "right"}


def exps(a, b):
    """The exponents (F, rho, v, D, eta) of the group F^a eta^b rho^x v^y D^z: M, L and T give x, y and z."""
    x = -a - b
    y = -2 * a - b
    z = 3 * x - y - a + b
    return a, x, y, z, b


assert exps(1, 0)[1:4] == (-1, -2, -2) and exps(0, -1)[1:4] == (1, 1, 1)
for a, b in GROUPS:
    F, x, y, z, e = exps(a, b)
    assert F + x + e == 0 and F - 3 * x + y + z - e == 0 and -2 * F - y - e == 0

ALT = ("A square grid of grey dots, with a horizontal axis marked a and a vertical axis marked b that cross at the "
       "origin. Two arrows in the accent go from the origin: one to the right by one step, marked C D, and one down "
       "by one step, marked Re. A black dashed arrow goes from the origin one step right and two steps down, marked "
       "C D Re squared. The point one step right and one step down is marked C D Re.")


@figure("f1-05-bases", size=(WIDE, 2.7), alt=ALT)
def bases(c):
    f = Frame(c, AR, BR, (0, 0, 2.4, 2.4))
    c.path([f(AR[0], 0), f(AR[1], 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([f(0, BR[0]), f(0, BR[1])], color="ink", width=style.AXIS, arrow="->")
    c.label(f(AR[1], 0), "a", pos="above left", gap=3)
    c.label(f(0, BR[1]), "b", pos="right", gap=4)
    for a in range(-1, 3):
        for b in range(-3, 2):
            f.mark(a, b, color="muted", r=1.2)
    c.arrow(f(0, 0), f(1, 0), color="accent", width=1.2)
    c.arrow(f(0, 0), f(0, -1), color="accent", width=1.2)
    c.path([f(0, 0), f(1, -2)], color="ink", width=1.0, dash="dashed", arrow="->")
    f.mark(1, -1, color="ink", r=2.0)
    for p, name in GROUPS.items():
        c.label(f(*p), name, pos=POS[p], gap=4, color="accent" if p in ((1, 0), (0, -1)) else "ink")
