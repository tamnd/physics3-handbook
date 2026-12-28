"""Q1, Chapter 11, fig:dbw-nickel-rows. (a) The {111} face of nickel from above, to scale (1 unit = 0.1 nm): atoms on
a triangular net with the nearest neighbours s = 0.248 nm apart (the X-ray spacing of nickel), so that the rows
across the azimuth of the 54 V beam lie d = s sqrt(3)/2 = 0.215 nm apart. (b) A side view, not to scale, of four
rows d apart, the incoming wave along the normal and the waves that leave at the angle theta; the extra path between
neighbouring rows is d sin theta, drawn for theta = 50 degrees. The program checks d.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. Panel a: a top view of a triangular pattern of circles, the atoms of the nickel surface, with "
       "parallel horizontal lines through the rows of atoms. A dimension line between two neighbouring atoms in a row "
       "is marked 0.248 nm, and one between two rows is marked d equals 0.215 nm. Panel b: a side view of four dots "
       "spaced d apart along a horizontal line, with vertical arrows coming down onto them from above and parallel "
       "rays leaving upwards at the angle theta from the vertical. A short thick segment on the ray from the left "
       "dot, ending in a right angle with a line from the next dot, is marked d sine theta.")

S = 2.48
D = S * math.sqrt(3) / 2
assert round(D / 10, 3) == 0.215
TH = math.radians(50)


@figure("q1-11-nickel-rows", size=(FULL, 2.4), panels=2, share=False, ratios=(1.1, 1), alt=ALT)
def nickel_rows(a, b):
    for j in range(-2, 3):
        y = j * D
        a.segment((-6.2, y), (6.2, y), color="muted", width=style.CONSTR)
        for i in range(-3, 4):
            x = i * S + (S / 2 if j % 2 else 0)
            if abs(x) <= 6.0:
                a.circle((x, y), 0.55, fill="light", color="ink", width=style.CTRL)
    ph.dimension(a, (0, -2 * D - 1.6), (S, -2 * D - 1.6), r"0.248\ \mathrm{nm}")
    ph.dimension(a, (6.9, 0), (6.9, D), r"d = 0.215\ \mathrm{nm}")
    a.caption = "the face, from above"
    u = (math.sin(TH), math.cos(TH))
    for i in range(4):
        x = i * 1.0
        b.point((x, 0), color="ink", r=2.6)
        b.arrow((x, 1.6), (x, 0.08), color="ink", width=style.CTRL)
        b.arrow((x, 0), (x + 1.7 * u[0], 1.7 * u[1]), color="accent", width=style.CTRL)
    b.segment((-0.4, 0), (3.4, 0), color="muted", width=style.CONSTR)
    t = math.sin(TH)
    foot = (t * u[0], t * u[1])
    b.segment((0, 0), foot, color="accent", width=2.2)
    b.segment((1, 0), foot, color="ink", width=style.CONSTR, dash="dashed")
    b.right_angle(foot, (0, 0), (1, 0))
    b.label((-0.05, foot[1] / 2), r"d\sin\theta", pos="left", size="footnotesize", gap=3)
    b.angle((3, 0), (3 + u[0], u[1]), (3, 1), label=r"\theta", r=16)
    ph.dimension(b, (0, -0.35), (1, -0.35), "d")
    b.caption = "waves from two rows"
