"""F2, Chapter 5, fig:bdg-opening. A phone pendulum and its budget before the pencil, from simulated readings.

(a) A sketch, not to scale: a phone in a zip bag hangs on a thread from a pivot and swings through a small angle
(a faint copy at one end of a dashed arc). The length L runs from the pivot to the centre of mass, marked by a cross
at the middle of the phone, where the guess puts it. (b) The six contributions |u_i(g)| of the budget before the
pencil (CH_B of _f2_05, from the simulated readings with the seed 20261301), as horizontal bars in m/s^2, largest at
the top. The asserts check the printed 0.070 and that the bar of d is about nine times the next one.
"""

import math

import numpy as np

from _f2_05 import CH_B, LABELS

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

ORDER = sorted(CH_B, key=lambda k: -abs(CH_B[k]))
VALS = [abs(CH_B[k]) for k in ORDER]
assert ORDER[0] == "d" and f"{VALS[0]:.3f}" == "0.070"
assert round(VALS[0] / VALS[1]) == 9

ALT = ("Two panels. (a) A sketch of a pivot at the top with a thread hanging down to a phone in a bag; a fainter "
       "copy of the phone at one end of a dashed arc shows the swing. A cross marks the middle of the phone, and "
       "an arrow labelled L runs beside the thread from the pivot to the cross. (b) Six horizontal bars on an axis "
       "from 0 to 0.08 metres per second squared, labelled from the top d, r g squared, ell, C b, theta 0 and T. "
       "The bar of d reaches 0.070; the other five are short, the longest 0.0079.")

SW = math.radians(12)


def bag(c, centre, angle, faint=False):
    u = np.array([math.sin(angle), -math.cos(angle)])
    v = np.array([math.cos(angle), math.sin(angle)])
    col = "muted" if faint else "ink"

    def box(hw, hh):
        return [centre + s * hw * v + t * hh * u for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    c.polygon(box(0.2, 0.36), color=col, width=style.CTRL, fill=tint("muted", 0.95), dash="dashed")
    c.polygon(box(0.15, 0.3), color=col, width=style.VECTOR, fill=tint("muted", 0.8 if not faint else 0.93))


@figure("f2-05-opening", size=(FULL, 2.4), panels=2, share=False, ratios=(0.75, 1.25), alt=ALT)
def opening(a, b):
    piv = np.array([0.0, 2.4])
    ell = 1.5
    a.segment((-0.5, 2.4), (0.5, 2.4), color="ink", width=style.CURVE)
    for x in np.linspace(-0.45, 0.45, 7):
        a.segment((x, 2.4), (x + 0.08, 2.5), color="muted", width=style.CONSTR)
    top = piv + np.array([0, -ell])
    cen = top + np.array([0, -0.36])
    end = piv + (ell + 0.36) * np.array([math.sin(SW), -math.cos(SW)])
    a.segment(piv, piv + ell * np.array([math.sin(SW), -math.cos(SW)]), color="muted", width=style.CONSTR)
    bag(a, end, SW, faint=True)
    a.segment(piv, top, color="ink", width=style.CTRL)
    bag(a, cen, 0.0)
    ts = np.linspace(-SW, SW, 40)
    a.path([piv + (ell + 0.75) * np.array([math.sin(t), -math.cos(t)]) for t in ts], color="muted",
           width=style.CONSTR, dash="dashed")
    for s in (-1, 1):
        a.segment(cen + (-0.06, -0.06 * s), cen + (0.06, 0.06 * s), color="ink", width=style.VECTOR)
    a.arrow(piv + (-0.42, 0), cen + (-0.42, 0), both=True, color="ink", width=style.VECTOR)
    a.segment(cen + (-0.08, 0), cen + (-0.5, 0), color="muted", width=style.CONSTR)
    a.label(piv + (-0.42, -(ell + 0.36) / 2), "L", pos="left", gap=3)
    a.label(piv + (0.5, 0), r"\text{pivot}", pos="right", gap=3)
    a.segment(cen + (0, -0.1), (cen[0], -0.05), color="muted", width=style.CONSTR)
    a.label((cen[0], -0.05), r"\text{guessed centre of mass}", pos="below", gap=2)
    a.caption = "the pendulum"
    f = ph.Frame(b, (0, 0.08), (0, 6), box=(0, 0, 2.8, 2.1))
    f.axes("u_i(g)", "", "m/s^2", "", xticks=[0, 0.02, 0.04, 0.06, 0.08], yticks=[], grid=False, over=0.15)
    for j, (k, v) in enumerate(zip(ORDER, VALS)):
        y = 5.5 - j
        col = "accent" if k == "d" else "muted"
        b.polygon([f(0, y - 0.32), f(v, y - 0.32), f(v, y + 0.32), f(0, y + 0.32)], color=col,
                  width=style.CTRL, fill=tint(col, 0.55))
        b.label(f(0, y), LABELS[k], pos="left", gap=4)
        b.label(f(v, y), f"{v:.3f}" if k == "d" else f"{v:.4f}", pos="right", gap=3, size="footnotesize", tick=True)
    b.caption = "the budget before the pencil"
