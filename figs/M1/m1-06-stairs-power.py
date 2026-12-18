"""M1, Chapter 6, fig:stairs-power. (a) A person runs up a stair of 15 steps of 0.17 m, a height h = 2.55 m, in
ex:stairs-power. (b) The free-body diagram of the person as a point: the weight F_g and the force F_N of the step."""

from _m1_06 import dot, force

from phb.figlib import FULL, figure, style, tint

N, RISE = 15, 0.17
H = N * RISE
assert abs(H - 2.55) < 1e-12

ALT = ("(a) The side view of a stair of 15 steps that rises to the right, with a brace on the right that gives its "
       "height, h = 2.55 m. A stick figure runs up the lower steps. (b) A dot for the person with two arrows: the "
       "weight F_g down and the force F_N of the step up, of about the same length.")


def person(c, x, y, s=1.0):
    """A running stick figure with its foot at (x, y), s metres tall in the drawing."""
    hip = (x + 0.05 * s, y + 0.5 * s)
    neck = (x + 0.15 * s, y + 0.85 * s)
    c.circle((neck[0] + 0.04 * s, neck[1] + 0.1 * s), 0.08 * s, color="ink", width=style.VECTOR)
    c.path([hip, neck], color="ink", width=style.CURVE)
    c.path([(x, y), (x + 0.02 * s, y + 0.25 * s), hip], color="ink", width=style.CURVE)
    c.path([hip, (x + 0.28 * s, y + 0.38 * s), (x + 0.3 * s, y + 0.2 * s)], color="ink", width=style.CURVE)
    c.path([(neck[0] - 0.02 * s, neck[1] - 0.08 * s), (x - 0.1 * s, y + 0.55 * s), (x - 0.05 * s, y + 0.4 * s)],
           color="ink", width=style.CURVE)
    c.path([(neck[0] - 0.02 * s, neck[1] - 0.08 * s), (x + 0.3 * s, y + 0.72 * s), (x + 0.38 * s, y + 0.85 * s)],
           color="ink", width=style.CURVE)


@figure("m1-06-stairs-power", size=(FULL, 2.6), alt=ALT)
def stairs(c):
    run = 0.28
    pts = [(0.0, 0.0)]
    for i in range(N):
        x, y = i * run, i * RISE
        pts += [(x + run, y), (x + run, y + RISE)]
    pts += [(N * run + 0.4, H), (N * run + 0.4, 0.0)]
    c.polygon(pts, fill=tint("muted", 0.8), color="ink", width=style.VECTOR)
    c.segment((-0.3, 0.0), (N * run + 0.6, 0.0), color="ink", width=style.VECTOR)
    person(c, 3 * run + 0.1, 3 * RISE, s=1.6)
    c.brace((N * run + 0.6, H), (N * run + 0.6, 0.0), label=r"h = 2.55\ \mathrm{m}")
    c.text((-0.3, 3.4), "(a)", pos="right")
    p = (7.2, 1.3)
    dot(c, p)
    force(c, p, (0, -1.1), r"\mathbf{F}_g", pos="right")
    force(c, p, (0, 1.1), r"\mathbf{F}_N", pos="right")
    c.text((6.4, 3.4), "(b)", pos="right")
