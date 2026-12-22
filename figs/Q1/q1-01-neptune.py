"""Q1, Chapter 1, fig:cri-neptune. The discovery of Neptune (1846), a sketch not to scale."""

import math

from phb.figlib import WIDE, figure, style

R_U, R_N = 1.0, 1.6          # not to scale (the real ratio of the orbits is 1.57)
AU, AN = math.radians(70), math.radians(55)

ALT = ("The Sun at the centre with two circular orbits, not to scale. Uranus is on the inner orbit and Neptune "
       "on the outer orbit. An arrow from Uranus towards Neptune marks the pull of Neptune. A dashed arc beside "
       "the orbit of Uranus marks the path computed without Neptune, and the solid orbit is the observed one.")


@figure("q1-01-neptune", size=(WIDE, 2.5), alt=ALT)
def neptune(c):
    c.circle((0, 0), 0.13, color="series2", fill="series2")
    c.text((0, -0.15), "Sun", pos="below", size="footnotesize")
    c.circle((0, 0), R_U, color="ink", width=style.VECTOR)
    c.circle((0, 0), R_N, color="muted", width=style.CTRL)
    u = (R_U * math.cos(AU), R_U * math.sin(AU))
    n = (R_N * math.cos(AN), R_N * math.sin(AN))
    c.circle(u, 0.08, color="series1", fill="series1")
    c.circle(n, 0.09, color="series3", fill="series3")
    c.text((u[0] - 0.1, u[1] + 0.1), "Uranus", pos="above left", size="footnotesize")
    c.text((n[0] + 0.12, n[1]), "Neptune", pos="right", size="footnotesize")
    d = ((n[0] - u[0]), (n[1] - u[1]))
    ln = math.hypot(*d)
    c.arrow(u, (u[0] + 0.45 * d[0] / ln, u[1] + 0.45 * d[1] / ln), color="ink", width=style.VECTOR)
    m = (u[0] + 0.25 * d[0] / ln, u[1] + 0.25 * d[1] / ln)
    c.text((m[0] + 0.05, m[1] - 0.05), "pull", pos="below right", size="footnotesize")
    c.arc((0, 0), 0.88 * R_U, math.degrees(AU) - 40, math.degrees(AU) + 40, color="series5", width=style.CTRL,
          dash="dashed")
    c.text((0.05, 0.58), "computed path", pos="below", size="footnotesize",
           color="series5")
    c.text((0, -R_U - 0.05), "observed orbit of Uranus", pos="below", size="footnotesize")
