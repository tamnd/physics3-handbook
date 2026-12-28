"""F4, Chapter 12, fig:tns-table. The test of a tensor for the wind of fig:tns-axes, entries in pascals.

(a) The momentum flux rho v_i v_j: in east and north ((0, 0), (0, 120)); by the rule eq:tns-tensor-rule with phi = 60
degrees, in the runway axes ((90.0, 52.0), (52.0, 30.0)), which is also rho v'_i v'_j (asserted). (b) The recipe
"squares on the diagonal, zeros off it": the same table in east and north, but ((90.0, 0), (0, 30.0)) in the runway
axes; its zeros off the diagonal, in the accent, disagree with the 52.0 of the rule.
"""

import numpy as np

from _f4_12 import PIF, PIP, RHO, VP

from phb.figlib import FULL, figure, style

assert np.allclose(PIP, RHO * np.outer(VP, VP))
assert [round(x, 1) for x in (PIP[0, 0], PIP[0, 1], PIP[1, 1])] == [90.0, 52.0, 30.0] and PIF[1, 1] == 120

ALT = ("(a) Two tables of two by two numbers, one above the other, joined by a downward arrow marked by the rule. The "
       "upper one, for east and north, has 120 in the lower right corner and zeros elsewhere. The lower one, for the "
       "runway axes, has 90.0 and 30.0 on the diagonal and 52.0 off it. (b) The same upper table, joined by an arrow "
       "marked by the recipe to a lower table with 90.0 and 30.0 on the diagonal and highlighted zeros off it, where "
       "the rule demands 52.0.")

BOX = (2.0, 0.9)


def mat(e, hl=False):
    off = "\\color{accent}0" if hl else e[1]
    return f"\\begin{{pmatrix}} {e[0]} & {off} \\\\ {off} & {e[2]} \\end{{pmatrix}}"


def column(c, lower, word, hl=False):
    c.label((0, 1.0), mat(("0", "0", "120")), pos="center", box=BOX)
    c.label((0, -1.0), mat(lower, hl), pos="center", box=BOX)
    c.arrow((0, 0.5), (0, -0.5), color="ink", width=style.VECTOR)
    c.text((0.12, 0), word, pos="right", size="small")
    c.text((0, 1.65), "east and north", pos="center", size="small")
    c.text((0, -1.65), "runway axes", pos="center", size="small")


@figure("f4-12-table", size=(FULL, 2.3), panels=2, alt=ALT)
def table(a, b):
    column(a, ("90.0", "52.0", "30.0"), "by the rule")
    a.caption = "a tensor"
    column(b, ("90.0", "0", "30.0"), "by the recipe", hl=True)
    b.caption = "not a tensor"
