"""M2, Chapter 6, fig:weq-lab-setup. The set-up of lab:weq-pulse-speed (_m2_06_lab), and three video frames.

(a) A side view, in metres, to scale except for the luggage scale, the broom handle and the phone. A rope runs level
from a luggage scale on a door handle, 0.9 m above the floor, for SPAN = 4.0 m to a broom handle laid across two
chair backs, and hangs down to a bag of water. The level part sags by mu g SPAN^2 / (8 F_T) = 8 cm at the second
load (F_T = 18.7 N), and the drawing shows that sag. Two strips of tape, A and B, mark GAP = 2.00 m on the floor below
the rope. The phone films from the side, on a stack of books. (b) The rope between A and B in three frames of the
video at 240 frames per second, 10 frames apart: at v = 15.5 m/s (the second load) the pulse moves 0.65 m in
10 frames, 41.7 ms.
"""

import numpy as np

from _m2_06 import gauss
from _m2_06_lab import FPS, FT, GAP, MU_WEIGHED, SPAN, V

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

H = 0.9                                     # m, the height of the door handle and the broom handle
X0 = 0.25                                   # m, the end of the luggage scale
XA = 1.15                                   # m, mark A
XB = XA + GAP                               # m, mark B
SAG = MU_WEIGHED * 9.81 * SPAN ** 2 / (8 * FT[1])
STEP = V[1] * 10 / FPS                      # m, the run of the pulse in 10 frames
assert abs(SAG - 0.084) < 5e-3 and abs(STEP - 0.646) < 1e-3

ALT = ("(a) A side view of a room. On the left a rope is tied to a luggage scale that hangs on a door handle. The "
       "rope runs to the right, almost level and sagging a little, for 4 metres, to a broom handle laid across the "
       "back of a chair. It goes over the handle and hangs down to a bag of water. Two strips of tape on the floor, A "
       "and B, are 2 metres apart under the rope. A phone on a stack of books films the rope from the side. (b) "
       "Three frames of the video, one under the other, 10 frames apart. In each a short bump on the level rope has "
       "moved to the right by the same step, from near A in the first frame to past the middle in the third.")


def rope_y(x):
    """The sagging level part: a parabola through (X0, H) and (X0 + SPAN, H) with the sag SAG."""
    u = (x - X0) / SPAN
    return H - 4 * SAG * u * (1 - u)


@figure("m2-06-lab-setup", size=(FULL, 3.0), panels=2, ratios=(1.45, 1.0), share=False, alt=ALT)
def setup(a, b):
    a.view(-0.35, 5.0, -0.2, 2.15)
    a.segment((-0.35, 0), (4.85, 0), color="ink", width=ph.PART)
    # the door with its handle, and the luggage scale
    a.path([(-0.3, 0), (-0.3, 2.05), (-0.05, 2.05), (-0.05, 0)], color="ink", width=style.CTRL, fill=tint("ink", 0.9))
    a.segment((-0.05, H), (0.03, H), color="ink", width=ph.PART)
    a.rounded_rect(0.03, H - 0.06, 0.25, H + 0.06, r=0.03, color="ink", width=style.CTRL, fill="white")
    a.text((0.14, H + 0.06), "luggage scale", pos="above right", size="small", gap=2)
    # the rope, the chair and the broom handle, and the water bag
    xs = np.linspace(X0, X0 + SPAN, 200)
    a.path([(x, rope_y(x)) for x in xs], color="series1", width=1.5)
    xc = X0 + SPAN
    a.segment((xc, 0), (xc, H - 0.04), color="ink", width=ph.PART)
    a.segment((xc - 0.45, 0.45), (xc, 0.45), color="ink", width=ph.PART)
    a.segment((xc - 0.45, 0), (xc - 0.45, 0.45), color="ink", width=ph.PART)
    a.circle((xc, H + 0.03), 0.04, color="ink", width=style.CTRL, fill=tint("ink", 0.7))
    a.text((xc - 0.1, H + 0.1), "broom handle", pos="above", size="small", gap=2)
    a.segment((xc + 0.04, H + 0.03), (xc + 0.04, 0.62), color="series1", width=1.5)
    a.circle((xc + 0.04, 0.48), 0.14, color="muted", width=style.CTRL, fill=tint("muted", 0.7))
    a.text((xc + 0.2, 0.48), "water", pos="right", size="small", gap=2)
    # the marks on the floor, and the phone
    for x, name in ((XA, "A"), (XB, "B")):
        a.segment((x, 0), (x, 0.06), color="ink", width=2.4)
        a.label((x, 0), name, pos="below", gap=2)
    a.segment((XA, 0.5), (XB, 0.5), color="ink", width=style.CTRL, arrow="<->")
    a.label(((XA + XB) / 2, 0.5), "2.00\\ \\mathrm{m}", pos="above", gap=2)
    xp = (XA + XB) / 2
    a.rounded_rect(xp - 0.3, 0.0, xp + 0.3, 0.1, r=0.01, color="ink", width=style.CTRL, fill=tint("ink", 0.85))
    a.rounded_rect(xp - 0.05, 0.1, xp + 0.05, 0.3, r=0.02, color="ink", width=style.CTRL, fill="ink")
    a.text((xp, -0.02), "phone", pos="below", size="small", gap=2)
    a.caption = "the set-up"

    xs = np.linspace(XA - 0.25, XB + 0.25, 400)
    b.view(XA - 0.45, XB + 0.45, -2.15, 0.45)
    for i in range(3):
        y0 = -i * 0.95
        xc = XA + 0.1 + i * STEP
        b.path([(x, y0 + 0.25 * gauss(x - xc, 0.12)) for x in xs], color="series1", width=1.5)
        for x in (XA, XB):
            b.segment((x, y0 - 0.12), (x, y0 + 0.08), color="muted", width=style.CTRL)
        b.label((XA - 0.25, y0), f"{10 * i}", pos="left", gap=2)
    b.label((XA, -1.9 - 0.12), "A", pos="below", gap=2)
    b.label((XB, -1.9 - 0.12), "B", pos="below", gap=2)
    b.text((XA - 0.45, 0.4), "frame", pos="right", size="small", gap=0)
    b.caption = "three frames"
