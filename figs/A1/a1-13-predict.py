"""A1, Chapter 13, fig:exo-predict. The Predict box: a planet of the size of Jupiter crosses a star like the Sun.
How much light does it block?

The star has radius 1 and the planet the radius 0.1028, the ratio of the radii of Jupiter and the Sun
(7.149e7 m / 6.957e8 m), so that the picture is to scale. The light curve on the right has no depth: its floor is a
question mark, as you are asked to guess.
"""

from phb.figlib import WIDE, figure, style, tint

import _a1_13 as s

K = s.R_JUP / s.R_SUN
assert abs(K - 0.1028) < 0.0001, K

ALT = ("Left: a large pale disk, a star like the Sun, with a small black disk, a planet of the size of Jupiter "
       "drawn to scale, crossing it along a dashed line with an arrow. Right: a graph of the light of the star "
       "against time. The line is level, then falls to an unknown floor marked with a question mark, then rises "
       "back to its level.")


@figure("a1-13-predict", size=(WIDE, 1.9), alt=ALT)
def predict(c):
    c.circle((0, 0), 1.0, color="ink", width=style.VECTOR, fill=tint("accent", 0.18))
    c.path([(-1.45, -0.25), (1.45, -0.25)], color="muted", width=style.CONSTR, dash="dashed")
    c.arrow((0.35, -0.25), (0.75, -0.25), color="ink")
    c.circle((0.0, -0.25), K, color="ink", width=style.VECTOR, fill="ink")
    c.text((0, 1.12), "star like the Sun", pos="above")
    c.path([(0.0, -0.25 - K - 0.04), (0.0, -1.12)], color="ink", width=style.CONSTR)
    c.text((0.0, -1.12), "planet like Jupiter", pos="below", size="footnotesize")
    x0, y0, w = 2.0, -0.4, 2.6
    c.path([(x0, y0), (x0 + w + 0.2, y0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(x0, y0), (x0, y0 + 1.5)], color="ink", width=style.AXIS, arrow="->")
    c.text((x0 + w + 0.2, y0), "time", pos="below left", size="footnotesize")
    c.text((x0, y0 + 1.5), "light", pos="right", size="footnotesize")
    hi = y0 + 1.1
    lo = y0 + 0.45
    c.path([(x0 + 0.1, hi), (x0 + 0.9, hi), (x0 + 1.05, lo), (x0 + 1.75, lo), (x0 + 1.9, hi), (x0 + w, hi)],
           color="accent", width=style.CURVE, dash="dashed")
    c.text((x0 + 1.4, lo), "?", pos="below", size="large")
