"""Q1, Chapter 10, fig:stg-filters. Three experiments with Stern-Gerlach filters (Feynman III, chapter 5). Each box is
a magnet with its gradient along z or x; the atoms of the beam + leave to the upper right, those of the beam - to the
lower right, and a bar marks a blocked beam. The atoms that leave the first filter count as 100 percent. By
eq:stg-tilted the fraction that passes a magnet turned by theta from the last filter is cos^2(theta/2): (a) z then z,
theta = 0, gives 100 and 0 percent; (b) z then x, theta = 90 degrees, gives 50 and 50; (c) z, x, z gives 50 percent
after the filter +x and 25 and 25 at the end. The program checks the fractions.
"""

import math

from phb.figlib import FULL, figure, style

ALT = ("Three rows of boxes joined by beams that run from left to right. Each box is labelled z or x and sends out "
       "two beams, one marked plus and one marked minus; a short thick bar blocks the beam that a filter stops. Row a: "
       "a box z passes the plus beam into a second box z, whose plus beam carries 100 percent and whose minus beam "
       "carries 0. Row b: a box z passes the plus beam into a box x, whose two beams carry 50 percent each. Row c: a "
       "box z, then a box x that passes its plus beam of 50 percent, then a box z whose two beams carry 25 percent "
       "each.")


def p_plus(theta_deg):
    return math.cos(math.radians(theta_deg) / 2) ** 2


ROWS = [("(a)", ["z", "z"], [0]), ("(b)", ["z", "x"], [90]), ("(c)", ["z", "x", "z"], [90, 90])]


def fractions(angles):
    out, f = [], 1.0
    for th in angles:
        out.append((f * p_plus(th), f * (1 - p_plus(th))))
        f *= p_plus(th)
    return out


FR = [fractions(a) for _, _, a in ROWS]
assert [[(round(100 * p), round(100 * m)) for p, m in r] for r in FR] == [[(100, 0)], [(50, 50)], [(50, 50), (25, 25)]]

W, H, GAP, DY = 0.9, 0.6, 1.0, 1.25


def pct(x):
    return f"{round(100 * x)}\\,\\%"


@figure("q1-10-filters", size=(FULL, 2.9), alt=ALT)
def filters(c):
    for r, (tag, axes, _) in enumerate(ROWS):
        y = -DY * r
        c.text((-0.55, y), tag, pos="left", size="footnotesize", gap=2)
        c.segment((-0.45, y), (0, y), color="accent", width=style.VECTOR)
        for i, ax in enumerate(axes):
            x0 = i * (W + GAP)
            x1 = x0 + W
            c.polygon([(x0, y - H / 2), (x1, y - H / 2), (x1, y + H / 2), (x0, y + H / 2)], fill="light",
                      color="ink", width=style.CTRL)
            c.label((x0 + W / 2 - 0.08, y), ax, pos="center", size="footnotesize")
            last = i == len(axes) - 1
            up_end = (x1 + 0.75, y + 0.32) if last else (x1 + GAP, y)
            dn_end = (x1 + 0.75, y - 0.32) if last else (x1 + 0.38, y - 0.30)
            c.segment((x1, y + 0.1), up_end, color="accent", width=style.VECTOR)
            c.segment((x1, y - 0.1), dn_end, color="accent", width=style.VECTOR)
            c.label((x1 - 0.12, y + 0.17), "+", pos="center", size="footnotesize")
            c.label((x1 - 0.12, y - 0.17), "-", pos="center", size="footnotesize")
            if last:
                p, m = FR[r][-1]
                c.text(up_end, pct(p), pos="right", size="footnotesize", gap=2)
                c.text(dn_end, pct(m), pos="right", size="footnotesize", gap=2)
            else:
                bx, by = dn_end
                c.segment((bx - 0.09, by - 0.09), (bx + 0.09, by + 0.09), color="ink", width=2.4)
                if i == 1:
                    c.text((x1 + GAP / 2, y + 0.05), pct(FR[r][0][0]), pos="above", size="footnotesize", gap=2)
