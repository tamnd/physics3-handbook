"""E1, Chapter 1, fig:chg-atom-rub. Rubbing moves electrons: one electron goes from a hair atom to a rubber atom.

Each model atom has a nucleus of charge +3e and, when neutral, three electrons. (a) Before contact both atoms are
neutral. (b) After contact one electron has moved from the hair atom to the rubber atom: the hair atom has net charge
+e and the rubber atom -e. The total stays zero. Not to scale.
"""

import math

from _e1_01 import NEG, POS, sign

from phb.figlib import FULL, figure, style, tint

Z = 3
R = 0.85          # the radius of the electron orbit in the drawing
# the angles of the electrons on the hair atom and on the rubber atom
BEFORE = ([30, 150, 270], [30, 150, 270])
AFTER = ([30, 150], [30, 150, 270, 205])
assert sum(map(len, BEFORE)) == sum(map(len, AFTER))                      # charge is conserved
assert (Z - len(AFTER[0]), Z - len(AFTER[1])) == (1, -1)                 # +e and -e

ALT = ("Two panels. In the first, a hair atom and a balloon atom are each drawn as a nucleus with plus signs and "
       "electrons around it, both neutral. In the second, after contact, one electron has moved from the hair atom to "
       "the balloon atom. The hair atom now has a net charge of plus one and the balloon atom minus one.")


def electron(c, p):
    c.circle(p, 0.13, color=NEG, width=style.CTRL, fill=tint(NEG, 0.7))
    sign(c, p, -1, "scriptsize")


def atom(c, p, angles, name, net):
    c.circle(p, R, color="muted", width=style.CONSTR, dash="dashed")
    c.circle(p, 0.33, color=POS, width=style.CTRL, fill=tint(POS, 0.7))
    for k in range(Z):
        a = math.radians(90 + 120 * k)
        sign(c, (p[0] + 0.15 * math.cos(a), p[1] + 0.15 * math.sin(a)), +1, "small")
    for d in angles:
        a = math.radians(d)
        electron(c, (p[0] + R * math.cos(a), p[1] + R * math.sin(a)))
    c.text((p[0], p[1] + R + 0.2), name, pos="above", size="footnotesize")
    c.label((p[0], p[1] - R - 0.2), net, pos="below", size="footnotesize")


def panel(c, counts, moved):
    left, right = (-1.15, 0), (1.15, 0)
    c.segment((0, -1.25), (0, R + 0.1), color="muted", width=style.CONSTR)
    atom(c, left, counts[0], "hair atom", "\\text{net } 0" if len(counts[0]) == Z else "\\text{net } {+e}")
    atom(c, right, counts[1], "rubber atom", "\\text{net } 0" if len(counts[1]) == Z else "\\text{net } {-e}")
    if moved:
        p = (left[0], left[1] - R)
        c.circle(p, 0.13, color=NEG, width=style.CONSTR, dash="dashed")
        a = math.radians(205)
        q = (right[0] + R * math.cos(a), right[1] + R * math.sin(a))
        c.path([(p[0] + 0.15, p[1] - 0.03), (0, -0.85), (q[0] - 0.1, q[1] - 0.12)], color="series3",
               width=style.VECTOR, arrow="->", smooth=True)


@figure("e1-01-atom-rub", size=(FULL, 1.75), panels=2, alt=ALT)
def rub(a, b):
    panel(a, BEFORE, False)
    a.caption = "before contact"
    panel(b, AFTER, True)
    b.caption = "after contact"
