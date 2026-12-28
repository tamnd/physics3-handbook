"""Q1, Chapter 10, fig:stg-current-loop. An electron on a circular orbit seen from slightly above: the circle of
radius 2 drawn as an ellipse with the semi-axes 2 and 0.6. The electron moves counterclockwise as seen from above, so
its angular momentum L = m r x v points up; the current I runs the other way, and the moment mu = -(e/2m_e) L points
down (eq:stg-orbital-moment). The arrows of L and mu have the same length, a sketch, not to scale.
"""

import math

from phb.figlib import figure, style

ALT = ("An ellipse drawn in perspective, a circular orbit seen from slightly above, with a small dark dot on it "
       "labelled electron and an arrow along the orbit labelled v. An arrow labelled I runs along the orbit the other "
       "way. From the centre a long arrow labelled L points up and a long arrow labelled mu points down. A dashed line "
       "from the centre to the electron is labelled r.")

RA, RB = 2.0, 0.6


def on(t):
    return (RA * math.cos(t), RB * math.sin(t))


def along(c, t0, t1, **kw):
    n = 24
    c.path([on(t0 + (t1 - t0) * i / n) for i in range(n + 1)], arrow="->", **kw)


@figure("q1-10-current-loop", size=(3.6, 2.9), alt=ALT)
def current_loop(c):
    c.path([on(2 * math.pi * i / 180) for i in range(180)], closed=True, color="muted", width=style.CURVE)
    te = math.radians(-60)
    e = on(te)
    c.segment((0, 0), e, color="muted", width=style.CTRL, dash="dashed")
    c.label((e[0] / 2, e[1] / 2), "r", pos="above right", size="footnotesize", gap=2)
    along(c, te + 0.05, te + 0.75, color="ink", width=style.VECTOR)
    c.label(on(te + 0.75), r"\mathbf{v}", pos="right", gap=3)
    c.point(e, color="ink", r=2.6)
    c.text(e, "electron", pos="below", size="footnotesize", gap=5)
    ti = math.radians(160)
    along(c, ti, ti - 0.7, color="accent", width=style.VECTOR)
    c.label(on(ti - 0.7), "I", pos="below left", color="accent", gap=3)
    c.arrow((0, 0), (0, 1.7), color="ink", width=style.CURVE, label=r"\mathbf{L}", pos="right")
    c.arrow((0, 0), (0, -1.7), color="accent", width=style.CURVE, label=r"\boldsymbol{\mu}", pos="right")
    c.point((0, 0), color="ink", r=1.4)
