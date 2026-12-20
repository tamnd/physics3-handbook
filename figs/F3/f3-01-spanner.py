"""F3, Chapter 1, fig:vec-spanner. A pull of 40 N on the end of a spanner 0.25 m long, at three angles (ex:vec-spanner).

The handle points along +x from the nut; the pull is at theta = 90, 60 and 30 degrees, counterclockwise from the
handle. The torque r F sin(theta) is 10.0, 8.66 and 5.00 N m (asserted), out of the page. The handle is drawn 1.6
units long and the pull 1.0 unit; the thin arrow is the part F sin(theta) at a right angle to the handle.
"""

import math

import numpy as np
from _f3_01 import BODY, out_of_page, pol, slab

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

R, F = 0.25, 40.0
ANGLES = (90, 60, 30)
TAU = {90: "10.0", 60: "8.66", 30: "5.00"}
for th, s in TAU.items():
    assert abs(R * F * math.sin(math.radians(th)) - float(s)) < 0.005
LH, LF = 1.6, 1.0                              # the handle and the pull in units of the drawing

ALT = ("Three drawings of a spanner on a nut, the handle pointing to the right. At the end of the handle an arrow F "
       "pulls at 90 degrees, 60 degrees and 30 degrees to the handle, counterclockwise from it. In the second and "
       "third drawings a thin arrow F sin theta goes straight up from the end of the handle, with a dashed line "
       "across from the tip of F. A curved arrow round the nut shows the turn counterclockwise, and a dot in a circle "
       "on the nut shows the torque out of the page: 10.0, 8.66 and 5.00 newton metres. The first drawing marks the "
       "length of the handle, 0.25 m.")


def nut(c):
    hexagon = [pol(0.2, 30 + 60 * k) for k in range(6)]
    c.polygon(hexagon, fill=BODY)
    out_of_page(c, (0, 0), r=0.08)


@figure("f3-01-spanner", size=(FULL, 1.85), panels=3, share=True, alt=ALT)
def spanner(*cs):
    for c, th in zip(cs, ANGLES, strict=True):
        slab(c, (0.1, 0), (1, 0), LH - 0.1, 0.16)
        nut(c)
        c.arc((0, 0), 0.36, 115, 245, color="ink", width=style.CTRL, arrow="->")
        p = np.array([LH, 0.0])
        tip = p + LF * pol(1, th)
        s = LF * math.sin(math.radians(th))
        if th == 90:
            c.right_angle(p, p + (-1, 0), tip)
        else:
            up = p + (0, s)
            c.helper(tip, up)
            c.arrow(p, up, width=style.CTRL, label="F\\sin\\theta", at=0.55, pos="left")
            c.angle(p, p + (1, 0), tip, label="\\theta", r=16)
        c.arrow(p, tip, color="accent", width=style.CURVE, label="\\mathbf{F}", pos="above" if th == 90 else "right")
        if th == 90:
            ph.dimension(c, (0, 0), p, "0.25\\ \\mathrm{m}", offset=-0.42)
        c.view(-0.5, 2.75, -0.75, 1.2)
        c.caption = f"$\\theta = {th}^\\circ,\\ \\tau = {TAU[th]}\\ \\mathrm{{N\\,m}}$"
