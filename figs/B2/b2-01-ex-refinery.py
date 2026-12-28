"""B2, Chapter 1, fig:enu-ex-refinery, exr:enu-refinery-node. The node of the oil refineries of Vietnam in 2023, to
scale, in TJ as the balance gives it (data/B2/vietnam-balance): 668 057 TJ of crude oil in, 620 729 TJ of oil products
out, 47 328 TJ rejected. The exercise asks for the values in TWh and the efficiency, so the figure gives only TJ."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_01 import BAL, COLOR  # noqa: E402
from _b2_sankey import Bands  # noqa: E402

from phb.figlib import figure  # noqa: E402

REF = BAL["Oil refineries"]
CRUDE, PROD = -int(REF["crude_oil"]), int(REF["oil_products"])
assert (CRUDE, PROD, CRUDE - PROD) == (668057, 620729, 47328)
K = 1.5e-6                                   # drawing units per TJ
X0, XN, X1, Y0, TOP = 0.0, 1.2, 2.7, 1.2, 1.75


def tj(v):
    return f"{v // 1000} {v % 1000:03d} TJ"


ALT = ("A Sankey diagram of one node, drawn to scale. A band labelled crude oil 668 057 TJ enters at the left and "
       "meets a black bar labelled refineries. A band labelled oil products 620 729 TJ leaves at the right. A thin "
       "grey band labelled rejected 47 328 TJ turns up out of the node.")


@figure("b2-01-ex-refinery", size=(3.2, 2.0), aspect="equal", alt=ALT)
def ex_refinery(c):
    b = Bands(c, K)
    b.ribbon(X0, Y0, XN, Y0, CRUDE, COLOR["oil"])
    b.node(XN, Y0, CRUDE)
    c.text((XN / 2, Y0 - CRUDE * K / 2 + 0.1), "crude oil", pos="center")
    c.text((XN / 2, Y0 - CRUDE * K / 2 - 0.1), tj(CRUDE), pos="center")
    c.text((XN + b.nw / 2, Y0 + 0.03), "refineries", pos="above left")
    xr = b.turn_up(XN + b.nw, Y0, CRUDE - PROD, TOP)
    c.text((xr, TOP + 0.02), f"rejected {tj(CRUDE - PROD)}", pos="above")
    yp = Y0 - (CRUDE - PROD) * K
    b.ribbon(XN + b.nw, yp, X1, yp, PROD, COLOR["oil"])
    xm = (XN + b.nw + X1) / 2
    c.text((xm, yp - PROD * K / 2 + 0.1), "oil products", pos="center")
    c.text((xm, yp - PROD * K / 2 - 0.1), tj(PROD), pos="center")
