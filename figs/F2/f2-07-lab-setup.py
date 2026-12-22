"""F2, Chapter 7, fig:cov-lab-setup. The set-up of the coin lab (_f2_07, lab:cov-coin).

(a) A stack of ten coins on the pan of a kitchen scale. (b) A caliper closed across one coin, seen face on, to read
its diameter D. (c) The same caliper closed along the stack, seen side on, to read its height H. In (b) and (c) the
coin and the stack are drawn at one scale from the means of the simulated readings, LAB_DM and LAB_HM. (d) A coin cut
through its middle, not to scale: the raised rim and the relief on the faces stand above the flat field between them.
"""

import math

import numpy as np

from _f2_07 import LAB_D, LAB_DM, LAB_H, LAB_HM

from phb.figlib import figure, style
from phb.figlib import physics as ph

S = 0.05                              # drawing units per mm in (b) and (c)
N = 10                                # coins in the stack
assert len(LAB_D) == len(LAB_H) == 5 and 0.85 < LAB_HM / LAB_DM < 0.95
DD, HH = S * LAB_DM, S * LAB_HM       # the diameter and the height of the stack, drawn
TT = HH / N                           # one coin, edge on

ALT = ("Four panels. (a) A kitchen scale, a low box with a window, labelled scale, and a flat pan on a short post above it, labelled pan; on the pan "
       "stands a stack of ten thin coins, labelled ten coins above it. (b) A caliper: a long horizontal beam with ticks, a fixed "
       "jaw at its left end and a sliding jaw on the beam, both hanging down; a coin seen face on, a circle, sits "
       "between the jaws, which touch it at the ends of a horizontal diameter. A double arrow across the coin is "
       "labelled D. (c) The same caliper turned upright, its beam on the left and its jaws reaching right, closed on "
       "the bottom and the top of a stack of ten coins seen side on; a double arrow beside the stack is labelled H. "
       "(d) The outline of a coin cut through its middle, wide and thin: thicker at both ends, labelled rim at the right, with "
       "small bumps on its upper and lower faces, labelled relief at the left, and flat between them, labelled field.")


def stack(c, x0, y0, w=DD, t=TT):
    for k in range(N):
        y = y0 + k * t
        c.polygon([(x0, y), (x0 + w, y), (x0 + w, y + t), (x0, y + t)], color="ink", width=style.CONSTR, fill="light")


def scale(c):
    c.polygon([(-0.9, 0), (0.9, 0), (0.9, 0.5), (-0.9, 0.5)], color="ink", width=style.VECTOR, fill="muted")
    c.polygon([(-0.4, 0.14), (0.4, 0.14), (0.4, 0.36), (-0.4, 0.36)], color="ink", width=style.CONSTR, fill="white")
    c.polygon([(-0.08, 0.5), (0.08, 0.5), (0.08, 0.62), (-0.08, 0.62)], color="ink", width=style.CONSTR, fill="ink")
    c.polygon([(-0.75, 0.62), (0.75, 0.62), (0.75, 0.69), (-0.75, 0.69)], color="ink", width=style.VECTOR,
              fill="light")
    stack(c, -DD / 2, 0.69)
    c.label((0, 0), r"\text{scale}", pos="below", gap=3)
    c.label((-0.75, 0.655), r"\text{pan}", pos="left", gap=3)
    c.label((0, 0.69 + HH), r"\text{ten coins}", pos="above", gap=3)


def caliper(c, L, o=(0.0, 0.0), turn=0.0):
    """The caliper with the inner faces of its jaws at local x = 0 and x = L, the jaws hanging to local y < top,
    the beam above; o is the global place of the local origin and turn the angle in degrees."""
    a = math.radians(turn)
    R = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
    P = lambda pts: [tuple(np.asarray(o) + R @ np.asarray(p, float)) for p in pts]  # noqa: E731
    top, lo, j, b = 0.75, -0.12, 0.12, 0.16                    # jaw top, jaw tip, jaw width, beam height
    c.polygon(P([(-j, lo), (0, lo), (0, top), (-j, top)]), color="ink", width=style.VECTOR, fill="muted")
    c.polygon(P([(-j - 0.05, top), (L + 0.85, top), (L + 0.85, top + b), (-j - 0.05, top + b)]), color="ink",
              width=style.VECTOR, fill="light")
    for k in range(1, 12):
        x = -j + 0.1 * k
        c.segment(*P([(x, top + b), (x, top + b - (0.07 if k % 5 == 0 else 0.04))]), color="ink",
                  width=style.CONSTR)
    c.polygon(P([(L, lo), (L + j, lo), (L + j, top), (L, top)]), color="ink", width=style.VECTOR, fill="muted")
    c.polygon(P([(L - 0.02, top - 0.06), (L + 0.42, top - 0.06), (L + 0.42, top + b + 0.06),
                 (L - 0.02, top + b + 0.06)]), color="ink", width=style.VECTOR, fill="muted")


def across(c):
    caliper(c, DD, (0, 0))
    c.circle((DD / 2, 0), DD / 2, color="ink", width=style.VECTOR, fill="light")
    c.path([(0, 0), (DD, 0)], color="accent", width=style.CTRL, arrow="<->")
    c.label((DD / 2, 0), "D", pos="below", gap=3)


def along(c):
    caliper(c, HH, (0, 0), turn=90)          # local x goes up, the jaws reach to the right
    x0 = -0.5                                # the jaws reach over the left half of the stack
    stack(c, x0, 0.0, w=DD, t=TT)
    ph.dimension(c, (x0 + DD, 0), (x0 + DD, HH), "H", offset=-0.25, color="accent")


def section(c):
    w, t, rim, hr, bump = 2.6, 0.22, 0.2, 0.09, 0.05
    xs = [0.65, 1.95]                       # bumps of the relief on both faces
    up, dn = [(0, t / 2 + hr), (rim, t / 2 + hr), (rim + 0.06, t / 2)], [(0, -t / 2 - hr), (rim, -t / 2 - hr),
                                                                             (rim + 0.06, -t / 2)]
    for x in xs:
        up += [(x - 0.1, t / 2), (x - 0.05, t / 2 + bump), (x + 0.05, t / 2 + bump), (x + 0.1, t / 2)]
        dn += [(x - 0.1, -t / 2), (x - 0.05, -t / 2 - bump), (x + 0.05, -t / 2 - bump), (x + 0.1, -t / 2)]
    up += [(w - rim - 0.06, t / 2), (w - rim, t / 2 + hr), (w, t / 2 + hr)]
    dn += [(w - rim - 0.06, -t / 2), (w - rim, -t / 2 - hr), (w, -t / 2 - hr)]
    c.polygon(up + dn[::-1], color="ink", width=style.VECTOR, fill="light")
    c.label((w - rim / 2, t / 2 + hr), r"\text{rim}", pos="above", gap=3)
    c.label((xs[0], t / 2 + bump), r"\text{relief}", pos="above", gap=3)
    c.label((w / 2, -t / 2), r"\text{field}", pos="below", gap=4)


@figure("f2-07-lab-setup", size=(5.1, 2.5), panels=4, share=False, ratios=(1.25, 1.1, 1.0, 1.3), alt=ALT)
def lab_setup(a, b, c, d):
    scale(a)
    across(b)
    along(c)
    section(d)
