"""E1, Chapter 10, fig:far-eddy-plate. Eddy currents in a copper plate that moves through a field; top view, not
to scale.

The field fills the square under the pole face (dashed outline), into the page (crosses). The plate is wider than
the field and moves to the right at v, so its material goes into the field at the left edge of the square and comes
out at the right edge. (a) At the left edge the flux into the page through the plate grows: by Lenz's rule the
induced field points out of the page and the loop of current goes counterclockwise. At the right edge the flux falls
and the loop goes clockwise. Inside the field both loops carry their current up the page, so they add there, and the
force I l x B on that current, with l up and B into the page, points to the left, against v. (b) Slots across the
plate (perpendicular to v, from the upper edge to near the lower edge) cut the big loops: only small loops inside each
strip are left, and the force is much smaller.
"""

import math

import numpy as np
from _e1_10 import into_page

from phb.figlib import FULL, figure, style, tint

PX, PY = 2.1, 1.3                  # the half sizes of the plate
FX, FY = 1.0, 0.9                  # the half sizes of the field region
AX, AY = 0.6, 0.72                 # (a) the half axes of the two loops, centred on the edges x = -FX and x = +FX
SLOTS = (-1.25, -0.75, -0.25, 0.25, 0.75, 1.25)
SW = 0.035                         # half the width of a slot
BRIDGE = -1.0                      # the slots end here, above the lower edge -PY

# Lenz: in the left loop the flux into the page grows, so the induced field is out of the page (+z), so the current
# goes counterclockwise; seen from the reader its right side (inside the field) goes up the page.
B = np.array([0.0, 0.0, -1.0])
up = np.array([0.0, 1.0, 0.0])
F = np.cross(up, B)                # the force on a current up the page
assert F[0] < 0 and abs(F[1]) < 1e-12              # it points to the left, against v (to the right)
assert FX - AX > 0.3 and FX + AX < PX              # the two loops stay apart and inside the plate
assert all(abs(abs(s) - FX) > 0.2 for s in SLOTS)  # no slot on an edge of the field: a strip straddles each edge

ALT = ("Two panels, top views of a copper plate moving to the right with velocity v through a square region of "
       "field into the page. (a) A solid plate carries two loops of current, counterclockwise where it enters the "
       "field and clockwise where it leaves it. Between them both currents point up, and the force F points left. "
       "(b) A plate with slots across it carries only small loops in its strips, and a short force arrow.")


def loop(c, center, ax, ay, sense, label=None):
    """An elliptic loop of current with arrows on its two vertical sides; sense +1 counterclockwise."""
    cx, cy = center
    t = np.linspace(0, 2 * math.pi, 121)
    c.path(np.stack([cx + ax * np.cos(t), cy + ay * np.sin(t)], axis=1), color="ink", width=style.CURVE)
    d = 0.18 * ay
    for side in (-1, 1):                         # side +1 is the right side, where a counterclockwise loop goes up
        x = cx + side * ax
        y0, y1 = cy - sense * side * d, cy + sense * side * d
        c.arrow((x, y0), (x, y1), color="ink", width=style.CURVE,
                label=label if side == -sense else None, pos="left" if side < 0 else "right")


def field(c, skip):
    c.path([(-FX, -FY), (FX, -FY), (FX, FY), (-FX, FY)], color="accent", width=style.CTRL, dash="dashed",
           closed=True)
    for x in np.arange(-0.8, 0.81, 0.4):
        for y in np.arange(-0.6, 0.61, 0.4):
            if not skip(x, y):
                into_page(c, (x, y), r=0.07)
    c.label((0, FY), r"\mathbf{B}", pos="above", color="accent", gap=3)


def plate(c):
    c.polygon([(-PX, -PY), (PX, -PY), (PX, PY), (-PX, PY)], fill=tint("muted", 0.75), color="ink",
              width=style.CURVE)
    c.arrow((PX + 0.08, 0), (PX + 0.65, 0), color="ink", label=r"\mathbf{v}", pos="above")


@figure("e1-10-eddy-plate", size=(FULL, 1.75), panels=2, alt=ALT)
def eddy_plate(a, b):
    plate(a)

    def near_loops(x, y):
        e = min(abs(((x - s * FX) / AX) ** 2 + (y / AY) ** 2 - 1) for s in (-1, 1))
        return e < 0.45 or (abs(y) < 0.3 and abs(x) < 0.45)

    field(a, near_loops)
    loop(a, (-FX, 0), AX, AY, +1, label="I")
    loop(a, (FX, 0), AX, AY, -1)
    a.arrow((0.3, 0), (-0.3, 0), color="ink", width=style.CURVE, label=r"\mathbf{F}", pos="above", at=0.5)
    a.caption = "a solid plate"

    plate(b)
    for s in SLOTS:
        b.polygon([(s - SW, BRIDGE), (s + SW, BRIDGE), (s + SW, PY), (s - SW, PY)], fill="white", color="ink",
                  width=style.CONSTR)

    def near_small(x, y):
        return abs(abs(x) - FX) < 0.2 or (abs(y) < 0.3 and abs(x) < 0.25) or any(abs(x - s) < 0.08 for s in SLOTS)

    field(b, near_small)
    loop(b, (-FX, 0), 0.12, 0.55, +1)
    loop(b, (FX, 0), 0.12, 0.55, -1)
    b.arrow((0.1, 0), (-0.1, 0), color="ink", width=style.CURVE, label=r"\mathbf{F}", pos="above", at=0.5)
    b.caption = "a plate with slots"
