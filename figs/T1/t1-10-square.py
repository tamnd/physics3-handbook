"""T1, Chapter 10, fig:fre-square. The square of the four potentials.

Corners: V and T above, S and p below. Edges: F between V and T, G between T and p, H between S and p, U between S and
V. Diagonals: arrows from S to T and from p to V. The rule: the factor of the change of a variable is the corner across,
with plus along the arrow and minus against it. Asserted: the rule gives the four changes of the table in the text.
"""

from _t1_10 import PALE

from phb.figlib import figure, style

CORNER = {"V": (0, 1), "T": (1, 1), "S": (0, 0), "p": (1, 0)}
EDGE = {"F": ("V", "T"), "G": ("T", "p"), "H": ("S", "p"), "U": ("V", "S")}
ARROWS = {"S": "T", "p": "V"}
BACK = {v: k for k, v in ARROWS.items()}


def change(e):
    return {x: ("+" + ARROWS[x] if x in ARROWS else "-" + BACK[x]) for x in EDGE[e]}


assert change("U") == {"S": "+T", "V": "-p"} and change("H") == {"S": "+T", "p": "+V"}
assert change("F") == {"T": "-S", "V": "-p"} and change("G") == {"T": "-S", "p": "+V"}

ALT = ("A square. Its corners are marked V at the top left, T at the top right, S at the bottom left and p at the "
       "bottom right. In the middle of the edges stand the potentials: F at the top, G on the right, H at the bottom "
       "and U on the left. Two arrows run along the diagonals, one from S up to T and one from p up to V. G and its "
       "two corners are marked with a pale colour.")

A = 1.5


@figure("t1-10-square", size=(2.9, 2.35), alt=ALT)
def square(c):
    p = {k: (A * x, A * y) for k, (x, y) in CORNER.items()}
    c.polygon([p["S"], p["p"], p["T"], p["V"]], fill=None, color="ink", width=style.VECTOR)
    for k, e in ARROWS.items():
        (x0, y0), (x1, y1) = p[k], p[e]
        d = 0.13
        c.arrow((x0 + d * (x1 - x0), y0 + d * (y1 - y0)), (x1 - d * (x1 - x0), y1 - d * (y1 - y0)), color="accent",
                width=style.CURVE)
    for k, (x, y) in p.items():
        c.circle((x, y), 0.15, fill=PALE if k in EDGE["G"] else "white", color="ink", width=style.CTRL)
        c.label((x, y), k, pos="center")
    for e, (i, j) in EDGE.items():
        x, y = (p[i][0] + p[j][0]) / 2, (p[i][1] + p[j][1]) / 2
        ox, oy = 0.2 * (x > A * 0.9) - 0.2 * (x < 0.1), 0.2 * (y > A * 0.9) - 0.2 * (y < 0.1)
        if e == "G":
            c.circle((x + ox, y + oy), 0.15, fill=PALE, color=None)
        c.label((x + ox, y + oy), e, pos="center", size="large", color="accent")
