"""A1, Chapter 13, fig:exo-transit. A planet crosses the disk of its star, at the four contacts, and the light curve
below it.

The star has radius 1 and the planet k = 0.15 (larger than a real hot Jupiter, to be seen), on a straight path at
the impact parameter b = 0.45. The light curve is for a disk of uniform brightness (transit_flux of _a1_13.py with
u = 0), against the position x of the planet along its path, which is proportional to the time. The contacts lie at
x = -sqrt((1 + k)^2 - b^2), -sqrt((1 - k)^2 - b^2) and their mirror images, and the floor is at 1 - k^2. The flux
axis is stretched: the depth is drawn as 0.9 units of the drawing.

Numbers checked below: the floor of the curve equals 1 - k^2 to 1e-4; the curve is 1 outside the first and fourth
contacts.
"""

import math

import numpy as np
from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

import _a1_13 as s

K, B = 0.15, 0.45
X1, X2 = math.sqrt((1 + K) ** 2 - B ** 2), math.sqrt((1 - K) ** 2 - B ** 2)
XS = np.linspace(-2.6, 2.6, 1041)
FL = s.transit_flux(np.hypot(XS, B), K)
assert abs(FL[520] - (1 - K * K)) < 1e-4 and np.all(FL[np.abs(XS) > X1 + 1e-3] == 1.0)
CONTACTS = [-X1, -X2, X2, X1]

ALT = ("Top: a large disk, a star, with a horizontal dashed path below its centre at the distance b, the impact "
       "parameter. Four small circles on the path, numbered 1 to 4, show the planet at the four contacts: touching "
       "the edge from outside, touching it from inside, touching it from inside on the far side, and touching it "
       "from outside on the far side. Bottom: the light curve against time. It is level at 1, falls between "
       "contacts 1 and 2, stays on a flat floor lower by the depth delta between 2 and 3, and rises between 3 and "
       "4. Dotted lines join each "
       "contact to the curve, and a double arrow marks the duration from contact 1 to contact 4.")


@figure("a1-13-transit", size=(FULL, 3.4), alt=ALT)
def transit(c):
    cy = 2.35
    c.circle((0, cy), 1.0, color="ink", width=style.VECTOR, fill=tint("accent", 0.18))
    c.path([(-2.7, cy - B), (2.7, cy - B)], color="muted", width=style.CONSTR, dash="dashed")
    c.arrow((2.35, cy - B), (2.7, cy - B), color="muted", width=style.CONSTR)
    for n, x in enumerate(CONTACTS, 1):
        c.circle((x, cy - B), K, color="ink", width=style.VECTOR, fill="white" if n in (1, 4) else "ink")
        c.text((x, cy - 1.08), str(n), pos="below", size="footnotesize")   # in a row below the disk
    c.point((0, cy), color="ink", r=1.3)
    c.path([(0, cy), (0, cy - B)], color="ink", width=style.CTRL, arrow="<->")
    c.label((0, cy - B / 2), "b", pos="right")
    f = ph.Frame(c, (-2.7, 2.7), (1 - 1.45 * K * K, 1 + 0.25 * K * K), box=(-2.7, -0.40, 2.7, 0.9))
    f.axes("t", "F", "", "", xticks=(), yticks=[1 - K * K, 1.0], yticklabels=[r"1 - \delta", "1"], grid=False)
    f.curve((XS, FL), color="accent")
    for n, x in enumerate(CONTACTS, 1):
        c.path([f(x, 1 + 0.25 * K * K), (x, cy - 1.30)], color="muted", width=style.CONSTR, dash="dotted")
    c.path([f(-X1, 1 - 1.12 * K * K), f(X1, 1 - 1.12 * K * K)], color="ink", width=style.CTRL, arrow="<->")
    c.label(f(0, 1 - 1.12 * K * K), r"T_{14}", pos="below")
    c.path([f(2.0, 1.0), f(2.0, 1 - K * K)], color="ink", width=style.CTRL, arrow="<->")
    c.label(f(2.0, 1 - K * K / 2), r"\delta", pos="right")
    c.path([f(1.15, 1 - K * K), f(2.1, 1 - K * K)], color="muted", width=style.CONSTR, dash="dotted")
