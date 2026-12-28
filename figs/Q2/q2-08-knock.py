"""Q2, Chapter 8, fig:hyd-knock. An electron of a beam knocks the electron out of an atom: from the side and along the beam.
"""

import math

from phb.figlib import FULL, figure, style

PHI = 40
ALT = ("a: an arrow with the letters p0 comes from the left to a small grey cloud. From there two arrows leave to the right, one up and one down, each at 45 degrees to the dashed "
       "line of the beam. Each one ends at a detector. b: from the centre one arrow goes to the left. Dashed, its line goes on to the right. A second arrow of the same length "
       "leaves the centre at the angle phi above this dashed line. The sum of the two arrows is a short red arrow p that points up and a little to the left.")


def turn(a, r=1.0):
    return r * math.cos(math.radians(a)), r * math.sin(math.radians(a))


def detector(p, at, a, d=0.3):
    """A small box at the end of a path with the direction a."""
    (x, y), (u, v) = at, turn(a)
    w = d * 0.75
    p.path([(x - w * v, y + w * u), (x + w * v, y - w * u), (x + w * v + d * u, y - w * u + d * v), (x - w * v + d * u, y + w * u + d * v)],
           color="ink", width=0.8, closed=True, fill="ink!15")


@figure("q2-08-knock", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def knock(a, b):
    a.view(-2.9, 2.5, -2.05, 2.05)
    a.circle((0, 0), 0.34, color="muted", width=0.5, fill="ink!10", layer=0)
    a.arrow((-2.7, 0), (-0.42, 0), color="ink", width=style.VECTOR)
    a.label((-1.6, 0), r"\mathbf{p}_0", pos="above", gap=3)
    a.segment((0, 0), (2.2, 0), color="muted", width=style.CTRL, dash="dashed")
    for s in (1, -1):
        a.arrow((0, 0), turn(45 * s, 2.0), color="ink", width=style.VECTOR)
        detector(a, turn(45 * s, 2.1), 45 * s)
        a.label(turn(22.5 * s, 1.05), r"45^\circ", pos="center", size="footnotesize")
    a.point((0, 0), color="ink", r=1.8)
    a.caption = "from the side"
    b.view(-2.7, 2.7, -2.05, 2.05)
    r = 1.95
    one, two = (-r, 0.0), turn(PHI, r)
    tot = (one[0] + two[0], one[1] + two[1])
    assert abs(math.hypot(*tot) - 2 * r * math.sin(math.radians(PHI / 2))) < 1e-9
    shift = -0.5
    put = lambda q: (q[0], q[1] + shift)  # noqa: E731
    b.segment(put((0, 0)), put((r * 1.15, 0)), color="muted", width=style.CTRL, dash="dashed")
    for q in (one, two):
        b.segment(put(q), put(tot), color="muted", width=style.CTRL, dash="dashed")
        b.arrow(put((0, 0)), put(q), color="ink", width=style.VECTOR)
    b.arrow(put((0, 0)), put(tot), color="accent", width=1.3)
    b.label(put((tot[0] * 0.55, tot[1] * 0.55)), r"\mathbf{p}", pos="left", color="accent", gap=5)
    b.label(put((one[0] / 2, 0)), r"p_0/2", pos="below", size="footnotesize", gap=3)
    b.label(put(turn(PHI, r * 0.62)), r"p_0/2", pos="below right", size="footnotesize", gap=3)
    b.path([put(turn(t, 0.62)) for t in range(0, PHI + 1, 4)], color="ink", width=style.CTRL)
    b.label(put(turn(PHI / 2, 0.8)), r"\varphi", pos="center", size="footnotesize")
    b.point(put((0, 0)), color="ink", r=1.8)
    b.caption = "along the beam"
