"""M2, Chapter 6, fig:weq-whip. A whip is a string whose mass per length falls from the handle to the tip.

A schematic, not to scale. The whip is drawn as a band whose width falls from the handle to the tip, as mu does. The
same loop of the whip is drawn at three times, growing downward. Where mu is smaller the local speed sqrt(F_T/mu) is
larger, so the arrows of the speed grow; the loop also gets narrower and taller as it carries its energy into less
mass. The text takes the tension as about the same along the whip, which is a rough model (sec:weq-linearity).
"""

import numpy as np

from phb.figlib import FULL, figure, tint

ALT = ("A whip drawn three times, one under the other, as a band that is thick at the handle on the left and thin at "
       "the tip on the right. In each copy a bump travels along the whip from left to right. In the top copy the "
       "bump is wide and low near the handle, in the middle copy it is narrower and higher, and in the bottom copy "
       "it is a narrow tall loop near the tip. An arrow at each bump shows its speed, and the arrow is longer each "
       "time.")

L, ROW = 6.0, 0.95
STEPS = ((1.2, 0.55, 0.18), (3.3, 0.35, 0.28), (5.2, 0.18, 0.42))     # (place, half-width, height) of the loop


def thick(x):
    return 0.10 * (1 - 0.85 * x / L)


@figure("m2-06-whip", size=(FULL, 2.6), alt=ALT)
def whip(c):
    xs = np.linspace(0, L, 400)
    for i, (x0, w, h) in enumerate(STEPS):
        y0 = -i * ROW
        mid = y0 + h * np.exp(-((xs - x0) / w) ** 2)
        top = mid + thick(xs) / 2
        bot = mid - thick(xs) / 2
        band = list(zip(xs, top)) + list(zip(xs[::-1], bot[::-1]))
        c.path(band, color="ink", width=0.6, closed=True, fill=tint("ink", 0.8))
        c.path([(-0.5, y0 - 0.05), (-0.5, y0 + 0.05), (0, y0 + 0.07), (0, y0 - 0.07)], color="ink", width=0.8,
               closed=True, fill=tint("ink", 0.5))
        speed = 0.045 / thick(x0)
        c.arrow((x0 - speed / 2, y0 + h + 0.16), (x0 + speed / 2, y0 + h + 0.16), color="accent")
    c.text((-0.25, -2 * ROW - 0.15), "handle", pos="below")
    c.text((L, -2 * ROW - 0.15), "tip", pos="below")
