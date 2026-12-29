"""Q2, Chapter 10, fig:idp-ex-charge. The charge that an electron feels in three atoms, for the exercise idp-read-charge.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_10 import near  # noqa: E402
from _q2_10m import R, atom, shells  # noqa: E402

ATOMS = {"A": (5, 0.60, "muted"), "B": (10, 0.35, "ink"), "C": (18, 0.29, "accent")}
CONF = shells()
CURVES = {}
for _k, (_z, _half, _c) in ATOMS.items():
    CURVES[_k] = atom(_z, CONF[_z])[0]
    _r = R[next(i for i in range(len(R)) if CURVES[_k][i] < _z / 2)]
    assert near(_r, _half, 0.02), (_k, _r)
assert near(CURVES["C"][min(range(len(R)), key=lambda i: abs(R[i] - 0.5))], 6.35, 0.1)
ALT = ("Three curves of the charge against the distance from 0 to 3 Bohr radii. A starts at 5 and passes 2.5 at 0.6. B starts at 10 "
       "and passes 5 at 0.35. C starts at 18, passes 9 at 0.3 and is a little above 6 at 0.5. All three come down to 1 at the right.")


@figure("q2-10-ex-charge", size=(0.9 * FULL, 3.0), alt=ALT)
def charge(c):
    g = ph.Frame(c, (0, 3), (0, 18), box=(0, 0, 7.4, 4.2))
    g.axes("r/a_0", "Z(r)", "", "", xticks=[0.2 * k for k in range(16)], yticks=range(0, 19, 2), over=(0.15, 0.35),
           xticklabels=["0" if k == 0 else f"{0.2 * k:.1f}" if k % 5 else str(k // 5) for k in range(16)])
    for (name, (z, _, color)), x in zip(ATOMS.items(), (0.16, 0.13, 0.08)):
        f = CURVES[name]
        c.path([g(0, z)] + [g(r, v) for r, v in zip(R, f) if 0.004 < r <= 3.02], color=color, width=style.CURVE)
        i = next(i for i in range(len(R)) if R[i] > x)
        c.text(g(R[i], f[i]), name, pos="above right", color=color, gap=4)
