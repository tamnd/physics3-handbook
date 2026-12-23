"""T1, Chapter 10, fig:fre-halves. The two halves of a cell, the wire and the wet sheet. A sketch, not to scale."""

from _t1_10 import PALE, SOFT, rect

from phb.figlib import figure, style, tint

ALT = ("A box cut open. On the left is zinc, on the right manganese dioxide, and a thin wet sheet stands between "
       "them. A wire leaves the zinc at the top, runs to a lamp and comes down to the manganese dioxide. Arrows "
       "along the wire show electrons that go from the zinc through the lamp to the manganese dioxide. An arrow "
       "through the sheet shows ions that go from the right to the left.")


@figure("t1-10-halves", size=(4.2, 2.5), alt=ALT)
def halves(c):
    w, h, m, d = 3.6, 1.05, 1.8, 0.07
    rect(c, 0, 0, m - d, h, SOFT, color=None)
    rect(c, m + d, 0, w, h, tint("ink", 0.55), color=None)
    rect(c, m - d, 0, m + d, h, tint("muted", 0.85), color=None)
    rect(c, 0, 0, w, h, None, width=style.CURVE)
    top, x0, x1 = 1.85, 0.6, 3.0
    c.path([(x0, h), (x0, top), (m - 0.17, top)], color="ink", width=style.VECTOR)
    c.path([(m + 0.17, top), (x1, top), (x1, h)], color="ink", width=style.VECTOR)
    c.circle((m, top), 0.17, color="ink", width=style.CURVE, fill=PALE)
    k = 0.17 * 0.7071
    for s in (1, -1):
        c.path([(m - k, top - s * k), (m + k, top + s * k)], color="ink", width=style.VECTOR)
    c.arrow((x0 + 0.15, top + 0.1), (x0 + 0.65, top + 0.1), color="accent", width=style.VECTOR)
    c.arrow((x1 - 0.65, top + 0.1), (x1 - 0.15, top + 0.1), color="accent", width=style.VECTOR)
    c.text((x0 + 0.4, top + 0.12), "electrons", pos="above", gap=3, size="footnotesize")
    c.text((x1 - 0.4, top + 0.12), "electrons", pos="above", gap=3, size="footnotesize")
    c.arrow((m + 0.55, 0.28), (m - 0.55, 0.28), color="ink", width=style.VECTOR)
    c.text((m - 0.62, 0.28), "ions", pos="left", gap=2, size="footnotesize")
    c.text(((m - d) / 2, 0.72), "zinc", pos="center")
    c.text((m + d + (w - m - d) / 2, 0.72), "manganese dioxide", pos="center")
    c.path([(m, 0), (m, -0.12)], color="ink", width=style.CONSTR)
    c.text((m, -0.12), "wet sheet", pos="below", gap=2, size="footnotesize")
    c.label((x0 - 0.05, h + 0.13), "-", pos="left", gap=3)
    c.label((x1 + 0.05, h + 0.13), "+", pos="right", gap=3)
