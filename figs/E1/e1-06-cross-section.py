"""E1, Chapter 6, fig:cur-cross-section. The current through a surface.

(a) A piece of wire and one cross section S. The current is the charge that crosses S in a time dt, divided by dt.
(b) Positive carriers that move right and negative carriers that move left both carry charge to the right: both
give a current I to the right. In a metal the carriers are electrons, so the electrons move against I.
"""

import numpy as np

from _e1_06 import electron

from phb.figlib import FULL, figure, style, tint

ALT = ("Two panels. The first shows a piece of wire as a long tube with one cross section S drawn as an ellipse "
       "across it. Small charges cross the section from left to right, and an arrow marks the current I. The "
       "second panel shows two tubes. In the upper tube, positive charges move to the right; in the lower tube, "
       "negative charges move to the left. Both tubes have an arrow of the current I that points to the right.")


def tube(c, x0, x1, y, h):
    c.path([(x0, y + h), (x1, y + h)], color="ink", width=style.VECTOR)
    c.path([(x0, y - h), (x1, y - h)], color="ink", width=style.VECTOR)
    c.region([(x0, y - h), (x1, y - h), (x1, y + h), (x0, y + h)], color="muted", k=0.92)


def plus(c, p, r=0.07, color="accent"):
    c.circle(p, r, color=color, width=style.CTRL, fill="white")
    c.path([(p[0] - 0.6 * r, p[1]), (p[0] + 0.6 * r, p[1])], color=color, width=style.CTRL)
    c.path([(p[0], p[1] - 0.6 * r), (p[0], p[1] + 0.6 * r)], color=color, width=style.CTRL)


@figure("e1-06-cross-section", size=(FULL, 1.8), panels=2, share=False, alt=ALT)
def cross(a, b):
    tube(a, 0, 2.6, 0, 0.35)
    t = np.linspace(0, 2 * np.pi, 80)
    a.path(np.stack([1.3 + 0.1 * np.cos(t), 0.35 * np.sin(t)], axis=1), color="accent", width=style.VECTOR)
    a.label((1.3, 0.35), "S", pos="above")
    rng = np.random.default_rng(3)
    for x in (0.35, 0.75, 1.05, 1.65, 2.0, 2.35):
        plus(a, (x, rng.uniform(-0.2, 0.2)))
    a.arrow((0.9, -0.6), (1.7, -0.6), color="accent", width=style.VECTOR, label="I", pos="below", at=0.5)
    a.label((0.4, 0.35), r"\mathrm{d}q \text{ in } \mathrm{d}t", pos="above")
    a.caption = "the charge through a surface"

    for y, sign in ((0.45, 1), (-0.45, -1)):
        tube(b, 0, 2.6, y, 0.25)
        for x in (0.4, 0.9, 1.4, 1.9):
            if sign > 0:
                plus(b, (x, y))
            else:
                b.circle((x, y), 0.07, color="ink", width=style.CTRL, fill="white")
                b.path([(x - 0.042, y), (x + 0.042, y)], color="ink", width=style.CTRL)
            b.arrow((x + 0.1 * sign, y), (x + 0.3 * sign, y), color="muted", width=style.CTRL)
        b.arrow((2.75, y), (3.35, y), color="accent", width=style.VECTOR, label="I", pos="above", at=0.5)
    b.text((1.3, 0.75), "+ carriers move right", pos="above", size="footnotesize")
    b.text((1.3, -0.75), "− carriers move left", pos="below", size="footnotesize")
    b.caption = "two kinds of carriers, one current"
