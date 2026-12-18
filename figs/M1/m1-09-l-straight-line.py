"""M1, Chapter 9, fig:l-straight-line. A puck on a straight line at the distance d from O sweeps triangles of equal
area in equal times, so its angular momentum L = d p about O is constant. The program checks the equal areas."""

from phb.figlib import FULL, figure, style

D = 1.2
XS = [-2.4, -1.2, 0.0, 1.2, 2.4]


def area(p, q):
    return abs(p[0] * q[1] - p[1] * q[0]) / 2


assert max(area((a, D), (b, D)) for a, b in zip(XS, XS[1:])) - min(area((a, D), (b, D)) for a, b in
                                                                 zip(XS, XS[1:])) < 1e-12

ALT = ("A point O below a horizontal straight line, at the distance d from it. A puck moves to the right along the "
       "line; five dots mark its positions at equal steps of time, equally spaced. Lines from O to the dots cut "
       "four triangles, shaded in turn, with the same base and the same height d. An arrow p at the last dot "
       "points along the line.")


@figure("m1-09-l-straight-line", size=(FULL, 1.9), alt=ALT)
def line(c):
    o = (0.3, 0.0)
    pts = [(x, D) for x in XS]
    for k, (p, q) in enumerate(zip(pts, pts[1:])):
        c.region([o, p, q], color="accent", k=0.6 if k % 2 == 0 else 0.82)
    c.segment((-3.2, D), (3.6, D), color="muted", width=style.CONSTR)
    for p in pts:
        c.segment(o, p, color="ink", width=style.CTRL)
        c.point(p, r=2.2)
    for k, p in enumerate(pts):
        c.label(p, f"t_{k}", pos="above")
    c.arrow(pts[-1], (pts[-1][0] + 1.0, D), color="accent", width=style.CURVE, label=r"\mathbf{p}", pos="above")
    c.helper(o, (o[0], D))
    c.right_angle((o[0], D), o, (o[0] + 1, D))
    c.label((o[0], D / 2), "d", pos="right")
    c.point(o, "O", pos="below")
    c.label((4.4, 0.35), r"L = d\,p", pos="center")
