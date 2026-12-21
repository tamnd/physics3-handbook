"""E1, Chapter 7, fig:mag-velocity-selector. Crossed E and B pass the charges with v = E/B.

E = -E y (to the bottom), B = -B z (into the page). On a positive charge moving with v x: qE = -qE y and
q v x B = +q v B y. The paths are computed with the Boris method in units with q/m = 1, E = 1, B = 1, so the speed
1 goes straight; the speeds 1.35 and 0.7 bend up and down and hit the plates.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph
from _e1_07 import boris, charge, crosses

L, H = 4.0, 0.9
E = np.array([0.0, -1.0, 0.0])
B = np.array([0.0, 0.0, -1.0])


def path(v):
    xs, _ = boris(1.0, E, B, np.array([0.0, 0, 0]), np.array([v, 0, 0]), dt=0.005, n=4000)
    keep = (xs[:, 0] <= L + 0.8) & (np.abs(xs[:, 1]) <= H)
    k = np.argmin(keep) if not keep.all() else len(xs)
    return xs[:k, :2]


STRAIGHT = path(1.0)
assert np.max(np.abs(STRAIGHT[:, 1])) < 1e-9

ALT = ("Two horizontal plates, the upper one positive and the lower one negative, so the field E points down. "
       "Crosses between them show a field B into the page. Positive charges enter from the left. One moves "
       "straight through to a slit in a screen on the right: for it the electric force down and the magnetic force "
       "up are equal. A faster charge bends up into the upper plate, and a slower one bends down into the lower "
       "plate.")


@figure("e1-07-velocity-selector", size=(FULL * 0.85, 2.1), alt=ALT)
def selector(c):
    for y, s in ((H + 0.06, "+"), (-H - 0.06, "-")):
        c.polygon([(0, y - 0.05), (L, y - 0.05), (L, y + 0.05), (0, y + 0.05)], fill="white", color="ink",
                  width=style.VECTOR)
        for x in np.arange(0.3, L, 0.6):
            c.label((x, y + 0.08 * np.sign(y)), s, pos="above" if y > 0 else "below", size="footnotesize",
                    gap=1, tick=True)
    # the field over the whole length of the plates, with no cross on a path or under a label
    bent = np.vstack([path(1.35), path(0.7)])
    on_path = lambda x, y: float(np.min(np.hypot(bent[:, 0] - x, bent[:, 1] - y))) < 0.12
    crosses(c, 0.65, L - 0.3, -0.7, 0.7, step=0.35, size=0.04,
            skip=lambda x, y: abs(y) < 0.2 or (abs(x - 1.2) < 0.9 and abs(y) < 0.6)
            or (abs(x - 3.0) < 0.45 and abs(y) < 0.5) or on_path(x, y))
    for x in (0.2,):
        c.arrow((x, 0.75), (x, 0.25), color="ink", width=style.VECTOR)
    c.label((0.2, 0.5), r"\mathbf{E}", pos="right")
    c.label((3.75, 0.72), r"\mathbf{B}", pos="right", color="accent")
    # the screen with a slit
    c.path([(L + 0.6, 0.12), (L + 0.6, H + 0.1)], color="ink", width=2.0)
    c.path([(L + 0.6, -0.12), (L + 0.6, -H - 0.1)], color="ink", width=2.0)
    for v, dash in ((1.0, "solid"), (1.35, "dashed"), (0.7, "dashed")):
        p = path(v)
        p = np.vstack([[[-0.6, 0.0]], p])
        if v == 1.0:
            p = np.vstack([p, [[L + 1.2, 0.0]]])
        c.curve(p, color="ink", width=style.VECTOR, dash=dash)
    c.text((3.0, 0.36), "faster", pos="center", size="small")
    c.text((3.0, -0.3), "slower", pos="center", size="small")
    charge(c, (1.2, 0), 1, r=0.1)
    ph.force(c, (1.2, -0.1), (0, -0.45), r"q\mathbf{E}", pos="right")
    ph.force(c, (1.2, 0.1), (0, 0.45), r"q\mathbf{v}\times\mathbf{B}", pos="right")
    c.arrow((-0.6, 0.0), (-0.1, 0.0), color="ink", width=style.VECTOR, label=r"\mathbf{v}", pos="above")
