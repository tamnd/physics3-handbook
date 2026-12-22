"""Q1, Chapter 3, fig:bbr-reststrahlen. The method of residual rays of Rubens and Kurlbaum (1900), as a scheme: the
light of a black body is reflected four times from plates of rock salt and then falls on a thermopile. Rock salt
reflects well only near 51.2 micrometres, so after four reflections almost only that band is left.

The program checks the zigzag: each reflection keeps the angle, so the ray goes from plate to plate between two
parallel rows of plates.
"""

from phb.figlib import FULL, figure, style

Y_LO, Y_HI = 0.0, 1.4
XS = [1.6, 3.2, 4.8, 6.4]                  # the points of reflection, alternately on the lower and the upper row
YS = [Y_LO, Y_HI, Y_LO, Y_HI]
STEP = [round(XS[i + 1] - XS[i], 9) for i in range(3)]
assert len(set(STEP)) == 1

ALT = ("A scheme from left to right. On the left a box is labelled black body at T. A ray leaves "
       "the box and zigzags between two rows of plates, two plates below and two above, labelled rock salt, with "
       "four reflections. Beyond the last plate the ray reaches a small block labelled thermopile at 20 degrees "
       "Celsius. A label under the plates says: after four reflections only light near 51.2 micrometres "
       "is left.")


@figure("q1-03-reststrahlen", size=(FULL, 1.6), alt=ALT)
def reststrahlen(c):
    c.region([(-0.6, -0.1), (0.4, -0.1), (0.4, 1.0), (-0.6, 1.0)], color="accent", k=0.7, edge="ink")
    c.text((-0.1, -0.15), r"black body at $T$", pos="below", size="footnotesize")
    start = (0.4, 0.45)
    pts = [start] + [(x, y + (0.08 if y == Y_LO else -0.08)) for x, y in zip(XS, YS)] + [(8.0, 0.7)]
    for i in range(len(pts) - 1):
        c.arrow(pts[i], pts[i + 1], color="accent", width=style.VECTOR)
    for x, y in zip(XS, YS):
        y0, y1 = (y - 0.12, y + 0.08) if y == Y_LO else (y - 0.08, y + 0.12)
        c.region([(x - 0.5, y0), (x + 0.5, y0), (x + 0.5, y1), (x - 0.5, y1)], color="muted", k=0.5, edge="ink")
    c.text((4.0, Y_HI + 0.2), "rock salt", pos="above", size="footnotesize")
    c.text((4.0, Y_LO - 0.2), r"after four reflections only light near $51.2\ \mu\mathrm{m}$ is left",
           pos="below", size="footnotesize")
    c.region([(8.0, 0.45), (8.4, 0.45), (8.4, 0.95), (8.0, 0.95)], color="ink", k=0.3, edge="ink")
    c.text((8.2, 1.0), "thermopile", pos="above", size="footnotesize")
    c.text((8.2, 0.4), r"at $20\ ^\circ\mathrm{C}$", pos="below", size="footnotesize")
