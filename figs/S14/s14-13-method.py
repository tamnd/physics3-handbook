"""S14, Chapter 13, fig:nla-method (01-nla-method), the still of the moving figure nla-method. The seven steps of the
method of sec:nla-method as a flow chart in two rows, for the bucket of ex:nla-bucket (BUCKET_* of _s14_13a.py):
5.0 kg on a light rope over a light smooth pulley, pulled with 60 N. Under each step, what it gives for the bucket:
(1) the bucket picked out by a dashed ring; (2) its free-body diagram, F_T up and mg down, to one scale; (3) an axis
up, marked +; (4) F_T - mg = ma; (5) F_T = F = 60 N; (6) a = (F_T - mg)/m = 2.19 m/s^2; (7) the units and two
limiting cases.
"""

from _s14_03a import acc_arrow
from _s14_12a import bucket
from _s14_13a import BUCKET_A, BUCKET_T, BUCKET_W, dashed_ring, fbd_dot

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert round(BUCKET_A, 2) == 2.19 and BUCKET_T == 60.0

ALT = ("A flow chart of seven boxes in two rows, joined by arrows. Row one: 1 the bodies, 2 the diagrams, 3 the axes, "
       "4 the second law. Row two: 5 the link, 6 solve, 7 check. Under each box, what the step gives for a bucket on "
       "a rope. Under 1, a bucket hangs from a rope over a pulley, with a dashed circle round the bucket. Under 2, a "
       "dot with an arrow up marked F T and a shorter arrow down marked m g. Under 3, an arrow up marked plus, "
       "beside a thin arrow up marked a. Under 4, the equation F T minus m g equals m a. Under 5, F T equals F equals "
       "60 N. Under 6, a equals F T minus m g, over m, equals 2.19 metres per second squared. Under 7, the units "
       "N per kg equal metres per second squared, and two limiting cases: F T equals m g gives a equals 0, and F T "
       "equals 0 gives a equals minus g.")

XS = (0.6, 1.9, 3.2, 4.5)       # the middles of the four columns
BW, BH = 1.2, 0.26              # a box
R1, R2 = 2.45, 1.05             # the heights of the two rows of boxes
K = 0.006                       # inches for each newton in step 2


def box(c, x, y, name, w=BW):
    c.rounded_rect(x - w / 2, y - BH / 2, x + w / 2, y + BH / 2, 0.06, color="ink", width=style.CTRL,
                   fill="muted!15")
    c.text((x, y), name, pos="center")


def link(c, p, q):
    c.arrow(p, q, color="ink", width=style.CTRL)


@figure("s14-13-method", size=(5.3, 2.75), alt=ALT)
def method(c):
    names = ("1 the bodies", "2 the diagrams", "3 the axes", "4 the second law")
    for x, n in zip(XS, names, strict=True):
        box(c, x, R1, n)
    for x0, x1 in zip(XS[:-1], XS[1:]):
        link(c, (x0 + BW / 2, R1), (x1 - BW / 2, R1))
    W7 = XS[3] - XS[2] + BW
    X7 = (XS[2] + XS[3]) / 2
    box(c, XS[0], R2, "5 the link")
    box(c, XS[1], R2, "6 solve")
    box(c, X7, R2, "7 check", w=W7)
    link(c, (XS[0] + BW / 2, R2), (XS[1] - BW / 2, R2))
    link(c, (XS[1] + BW / 2, R2), (X7 - W7 / 2, R2))
    # from the end of row one to the start of row two
    yb = R2 + BH / 2 + 0.17
    c.path([(XS[3] + BW / 2, R1), (XS[3] + BW / 2 + 0.1, R1), (XS[3] + BW / 2 + 0.1, yb), (XS[0] - BW / 2 - 0.08, yb),
            (XS[0] - BW / 2 - 0.08, R2)], color="ink", width=style.CTRL)
    link(c, (XS[0] - BW / 2 - 0.08, R2), (XS[0] - BW / 2, R2))

    top = R1 - BH / 2 - 0.12         # the top of the drawings of row one
    # 1: the bucket on its rope, picked out
    x = XS[0]
    pul = ph.pulley(c, (x, top - 0.08), r=0.09)
    hook = (x - 0.09, top - 0.4)
    ph.rope_over(c, pul, hook, (x + 0.09, top - 0.36))
    mid, _ = bucket(c, hook, w=0.2, h=0.15)
    dashed_ring(c, mid + (0.0, 0.03), 0.17)

    # 2: the free-body diagram
    m = (XS[1], top - 0.45)
    ph.force(c, m, (0.0, K * BUCKET_T), kind="tension")
    ph.force(c, m, (0.0, -K * BUCKET_W), kind="weight")
    fbd_dot(c, m)
    c.label((m[0], m[1] + K * BUCKET_T), "F_T", pos="right", gap=3, color="series4")
    c.label((m[0], m[1] - K * BUCKET_W), "mg", pos="right", gap=3, color="series1")

    # 3: the axis up
    x = XS[2]
    c.path([(x - 0.15, top - 0.75), (x - 0.15, top - 0.08)], color="ink", width=style.AXIS, arrow="->")
    c.label((x - 0.15, top - 0.08), "+", pos="left", gap=3)
    acc_arrow(c, (x + 0.15, top - 0.6), (x + 0.15, top - 0.25))
    c.label((x + 0.15, top - 0.25), "a", pos="right", gap=3)

    # 4: the second law
    c.label((XS[3], top - 0.4), r"F_T - mg = ma", pos="center")

    top2 = R2 - BH / 2 - 0.12
    # 5: the link
    c.label((XS[0], top2 - 0.25), r"F_T = F = 60\,\mathrm{N}", pos="center")
    # 6: solve
    c.label((XS[1], top2 - 0.17), r"a = \frac{F_T - mg}{m}", pos="center")
    c.label((XS[1], top2 - 0.55), r"= 2.19\,\mathrm{m/s^2}", pos="center")
    # 7: check
    c.text((XS[2] - 0.35, top2 - 0.17), "units", pos="center")
    c.label((XS[2] - 0.35, top2 - 0.45), r"\mathrm{N/kg} = \mathrm{m/s^2}", pos="center")
    c.text((XS[3] + 0.05, top2 - 0.17), "limiting cases", pos="center")
    c.label((XS[3] + 0.05, top2 - 0.45), r"F_T = mg{:}\ a = 0", pos="center")
    c.label((XS[3] + 0.05, top2 - 0.73), r"F_T = 0{:}\ a = -g", pos="center")

    c.view(-0.12, 5.25, 0.05, R1 + BH / 2 + 0.03)
