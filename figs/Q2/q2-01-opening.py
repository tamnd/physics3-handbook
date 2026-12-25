"""Q2, Chapter 1, fig:wfn-opening. One pair of slits and three positions of the mask, a scheme that is not to scale.

The curves are one(t) and both(t) of _q2_01, computed for the slits of Bach and others (2013), each divided by its own
top, as the curves of the paper are. They are not measured data.
"""

import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, "figs/Q2")
from _q2_01 import both, one  # noqa: E402

ALT = ("Three panels side by side, each seen from above. Four short arrows at the bottom are the electron beam. "
       "Above them is a wall with two narrow slits, 1 on the left and 2 on the right, and above it a mask with one "
       "wide opening. In panel a the mask leaves slit 1 open, and the curve at the top is one broad hump. In panel b"
       " the opening leaves both slits free, and the curve has nine narrow peaks with dark places between them, "
       "under the same broad hump. In panel c the mask leaves slit 2 open, and the curve is the broad hump again.")
S, W = 0.36, 0.09                 # half the distance of the slits and half their width, in the drawing
PANELS = [("slit 1 open", -0.78, (-S,), one), ("both slits open", 0.0, (-S, S), lambda t: both(t) / 4),
          ("slit 2 open", 0.78, (S,), one)]


def bar(c, x0, x1, y):
    c.polygon([(x0, y), (x1, y), (x1, y + 0.13), (x0, y + 0.13)], fill="ink", color=None)


@figure("q2-01-opening", size=(FULL, 2.6), panels=3, share=True, alt=ALT)
def opening(*panels):
    for c, (words, shift, free, f) in zip(panels, PANELS):
        for x in (-0.9, -0.3, 0.3, 0.9):
            c.arrow((x, 0), (x, 0.55), color="ink")
        for x0, x1 in ((-1.8, -S - W), (-S + W, S - W), (S + W, 1.8)):
            bar(c, x0, x1, 0.8)
        for x, name in ((-S, "1"), (S, "2")):
            c.label((x - 0.02, 0.8), name, pos="below", size="footnotesize", gap=2)
        for x in free:
            c.region([(x - W, 0.93), (x + W, 0.93), (x + 1.25, 2.75), (x - 1.25, 2.75)], color="muted", k=0.8)
        lo, hi = shift - 0.66, shift + 0.66
        bar(c, -1.8, lo, 1.32)
        bar(c, hi, 1.8, 1.32)
        c.segment((-1.8, 2.75), (1.8, 2.75), color="ink", width=style.AXIS)
        c.curve([(1.75 * k / 300, 2.8 + 1.5 * f(0.86 * k / 300)) for k in range(-300, 301)], color="accent")
        c.caption = words
    a = panels[0]
    a.text((-1.8, 0.25), "beam", pos="right", size="footnotesize", gap=0)
    a.text((1.8, 1.45), "mask", pos="above left", size="footnotesize", gap=2)
