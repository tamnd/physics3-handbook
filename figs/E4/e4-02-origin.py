"""E4, Chapter 2, fig:mpl-origin. The same charges seen from two origins.

(a) A neutral pair, +delta and -delta at the distance b = 1: its moment p = delta (r+ - r-) is the same from O and
from O', since the total charge is zero (eq:mpl-shift-p). (b) A charge q at distance a = 1.6 from O: about O its
moment is q a; about an origin on the charge it is zero. (c) The line of fig:mpl-terms, q, q and -2q at z = d, 0
and -d (d = 1): about the middle charge Q_zz = 2 sum q z^2 = -2qd^2; about z = -d/6 (accent) the axial quadrupole
Q_zz - 4pa with p = 3qd and a = -d/6 is zero. Asserted: the shifts of p in (a) and of Q_zz in (c).
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

# (a) the pair
PLUS, MINUS = (0.5, 1.0), (-0.3, 1.6)
O1, O2 = (0.0, 0.0), (1.6, 0.2)
p_a = [PLUS[i] - MINUS[i] for i in (0, 1)]
for o in (O1, O2):
    rp = [PLUS[i] - o[i] for i in (0, 1)]
    rm = [MINUS[i] - o[i] for i in (0, 1)]
    assert all(abs(rp[i] - rm[i] - p_a[i]) < 1e-12 for i in (0, 1))

# (c) the line about z = a
LINE = [(1, 1.0), (1, 0.0), (-2, -1.0)]


def qzz(a):
    return sum(2 * q * (z - a) ** 2 for q, z in LINE)


assert abs(qzz(0.0) + 2) < 1e-12 and abs(qzz(-1 / 6)) < 1e-12
assert abs(qzz(0.0) - 4 * 3 * (-1 / 6) - 0) < 1e-12

ALT = ("Three small drawings. (a) A plus and a minus charge a distance b apart, and two origins O and O' below "
       "them; thin arrows from each origin to the two charges, and the same arrow p from the minus to the plus "
       "charge. (b) A charge q and an origin O at the distance a from it: an arrow a from O to the charge, marked "
       "p = q a about O; and beside the charge, p = 0 about q. (c) A vertical line of charges q, q and -2q with "
       "the middle charge "
       "marked as one origin, where Q_zz = -2 q d^2, and an accent dot a sixth of the way down to -2q marked "
       "Q_zz = 0.")


@figure("e4-02-origin", size=(FULL, 2.0), panels=3, ratios=(1.15, 1.0, 0.9), share=True, alt=ALT)
def origin(a, b, c):
    for o, name in ((O1, "O"), (O2, "O'")):
        a.point(o, name, pos="below", r=1.5)
        for x in (PLUS, MINUS):
            a.segment(o, x, color="muted", width=style.CONSTR)
    ph.charge(a, PLUS, 1, r=0.13)
    ph.charge(a, MINUS, -1, r=0.13)
    a.label((PLUS[0] + 0.1, PLUS[1] + 0.1), "+\\delta", pos="above right", size="footnotesize")
    a.label((MINUS[0] - 0.15, MINUS[1]), "-\\delta", pos="left", size="footnotesize")
    a.arrow((MINUS[0] + 0.128, MINUS[1] - 0.096), (PLUS[0] - 0.128, PLUS[1] + 0.096), color="ink",
            width=style.CURVE, label="\\mathbf{p}", at=0.5, pos="above right")
    a.caption = "neutral pair"

    q = (1.6, 1.2)
    o = (0.0, 0.0)
    b.point(o, "O", pos="below", r=1.5)
    b.arrow(o, (q[0] * 0.92, q[1] * 0.92), color="ink", width=style.VECTOR, label="\\mathbf{a}", at=0.5,
            pos="above left")
    ph.charge(b, q, 1, r=0.13)
    b.label((q[0], q[1] + 0.14), "q", pos="above", size="footnotesize")
    b.label((0.8, -0.1), "\\mathbf{p} = q\\mathbf{a}\\ \\text{about}\\ O", pos="below right", size="footnotesize")
    b.label((q[0] + 0.15, q[1]), "\\mathbf{p} = 0\\ \\text{about}\\ q", pos="right", size="footnotesize")
    b.caption = "one charge"

    c.segment((0, -1.6), (0, 1.7), color="muted", width=style.CONSTR, arrow="->")
    c.label((0, 1.7), "z", pos="above", size="footnotesize")
    for qq, z in LINE:
        ph.charge(c, (0, z), qq, r=0.1)
    c.label((-0.12, 1.0), "q", pos="left", size="footnotesize")
    c.label((-0.12, -1.0), "-2q", pos="left", size="footnotesize")
    c.label((0.15, 0.05), "Q_{zz} = -2qd^2", pos="above right", size="footnotesize")
    c.point((0, -1 / 6), color="accent", r=2.0)
    c.label((0.15, -0.2), "Q_{zz} = 0", pos="below right", color="accent", size="footnotesize")
    c.label((-0.12, 0.0), "q", pos="left", size="footnotesize")
    c.caption = "line of three"
