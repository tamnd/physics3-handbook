"""E2, Chapter 3, fig:dio-junction. A pn junction, not to scale, with no voltage, forward and reverse.

Each panel is a bar of silicon, p-type on the left with holes (open circles) and n-type on the right with free
electrons (dots). The depletion region in the middle has no free carriers; its fixed charges, - on the p side and + on
the n side, make a field that points from n to p. Below the bar, the barrier that an electron of the n side must climb
to reach the p side: its height is about 0.7 eV with no voltage, lower in forward bias and higher in reverse bias. The
widths and the heights are drawn in proportion to nothing but each other.
"""

import math

from phb.figlib import FILL, FULL, figure, style, tint

# per panel: the width of the depletion region and the height of the barrier, in units of the drawing; the thin
# region of forward bias stays wide enough for its - and + to stand apart
CASES = ((0.44, 0.5), (0.30, 0.25), (0.78, 0.8))
X0, X1, Y0, Y1 = 0.0, 2.0, 0.9, 1.6          # the bar
assert CASES[1][0] < CASES[0][0] < CASES[2][0] and CASES[1][1] < CASES[0][1] < CASES[2][1]

ALT = ("Three panels, each a bar of silicon with the p side on the left, filled with small open circles for holes, "
       "and the n side on the right, filled with dots for free electrons. A clear band in the middle, the depletion "
       "region, holds minus signs on its p half and plus signs on its n half. Below each bar a curve steps down from "
       "left to right: the barrier. With no voltage the band is of middle width and an arrow marks the field from "
       "the n side to the p side. In forward bias, with plus on the p end, the band is thin, the step is low and "
       "arrows show carriers crossing. In reverse bias, with minus on the p end, the band is wide and the step is "
       "high.")


def bar(c, w: float, h: float, ends: tuple[str, str] | None, crossing: bool, field: bool):
    m = (X0 + X1) / 2
    a, b = m - w / 2, m + w / 2
    c.path([(X0, Y0), (a, Y0), (a, Y1), (X0, Y1)], color=None, closed=True, fill=tint("muted", 0.82), layer=FILL)
    c.path([(b, Y0), (X1, Y0), (X1, Y1), (b, Y1)], color=None, closed=True, fill=tint("accent", 0.85), layer=FILL)
    c.path([(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)], color="ink", width=0.9, closed=True)
    for x in (a, b):
        c.path([(x, Y0), (x, Y1)], color="muted", width=style.CONSTR, dash="dashed")
    step = 0.16
    for j in range(4):
        y = Y0 + 0.11 + j * step
        k = 0
        while X0 + 0.1 + k * step < a - 0.05:
            c.point((X0 + 0.1 + k * step + (0.05 if j % 2 else 0), y), r=1.4, hollow=True, color="ink")
            k += 1
        k = 0
        while X1 - 0.1 - k * step > b + 0.05:
            c.point((X1 - 0.1 - k * step - (0.05 if j % 2 else 0), y), r=1.1, color="accent")
            k += 1
    # in forward bias the middle row of signs makes way for the crossing arrows
    for j in ((0, 2) if crossing else range(3)):
        y = Y0 + 0.17 + j * 0.18
        c.label(((a + m) / 2, y), "-", pos="center", size="footnotesize", gap=0)
        c.label(((m + b) / 2, y), "+", pos="center", size="footnotesize", gap=0)
    c.text((X0 + 0.2, Y1), "p", pos="above", size="footnotesize")
    c.text((X1 - 0.2, Y1), "n", pos="above", size="footnotesize")
    if ends:
        c.label((X0, (Y0 + Y1) / 2), ends[0], pos="left", size="footnotesize")
        c.label((X1, (Y0 + Y1) / 2), ends[1], pos="right", size="footnotesize")
    if field:
        c.arrow((b - 0.03, Y1 + 0.14), (a + 0.03, Y1 + 0.14), color="ink", width=style.VECTOR)
        c.label((m, Y1 + 0.14), r"\mathbf{E}", pos="above", size="footnotesize")
    if crossing:
        # between the rows of signs: electrons to the left, holes to the right
        c.arrow((m + 0.3, Y0 + 0.30), (m - 0.3, Y0 + 0.30), color="accent", width=style.VECTOR)
        c.arrow((m - 0.3, Y0 + 0.41), (m + 0.3, Y0 + 0.41), color="ink", width=style.VECTOR)
    # the barrier for an electron, a smooth step down from the p side to the n side
    base, s = 0.05, w / 5
    pts = [(x, base + h / (1 + math.exp((x - m) / s))) for x in [X0 + k * (X1 - X0) / 200 for k in range(201)]]
    c.path(pts, color="accent", width=style.CURVE)
    c.path([(X1 - 0.25, base), (X1 - 0.25, base + h)], color="ink", width=style.CTRL, arrow="<->")
    c.path([(m, base + h), (X1 - 0.18, base + h)], color="muted", width=style.CONSTR, dash="dotted")


@figure("e2-03-junction", size=(FULL, 1.95), panels=3, alt=ALT)
def junction(a, b, c):
    bar(a, *CASES[0], None, False, True)
    a.text((X0, 0.05 + CASES[0][1]), "barrier", pos="above right", size="footnotesize", color="accent")
    a.caption = "no voltage"
    bar(b, *CASES[1], ("+", "-"), True, False)
    b.caption = "forward bias"
    bar(c, *CASES[2], ("-", "+"), False, False)
    c.caption = "reverse bias"
