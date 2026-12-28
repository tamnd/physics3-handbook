"""Q2, Chapter 8, fig:hyd-two-particles. The two places of the electron and the proton, and the same places by C and r.
"""

from phb.figlib import FULL, figure

O, P, E = (0.0, 0.0), (4.4, 0.9), (2.3, 3.3)
C = tuple(p + 0.2 * (e - p) for p, e in zip(P, E))
ALT = ("Two pictures with the same three points: an origin O at the lower left, a proton at the right and an electron at the top. a: one "
       "arrow from O to the electron, one from O to the proton. b: one arrow from O to the point C, which lies on the line between the two and "
       "close to the proton. A red arrow r goes from the proton to the electron.")


@figure("q2-08-two-particles", size=(FULL, 2.0), panels=2, alt=ALT)
def particles(a, b):
    for c in (a, b):
        c.view(-0.6, 6.0, -0.5, 4.0)
        c.point(O)
        c.text(O, "O", pos="below left")
        c.point(E, r=2.4)
        c.point(P, color="accent", r=4.0)
        c.text(E, "electron", pos="above", size="footnotesize", gap=5)
        c.text(P, "proton", pos="below", size="footnotesize", gap=7)
    a.arrow(O, tuple(0.96 * q for q in E))
    a.arrow(O, tuple(0.965 * q for q in P))
    a.label((1.15, 1.65), r"\mathbf{r}_1", pos="above left")
    a.label((2.2, 0.45), r"\mathbf{r}_2", pos="below")
    b.arrow(O, tuple(0.985 * q for q in C))
    b.point(C, r=1.7)
    b.text(C, "C", pos="above right", gap=3)
    b.label((2.0, 0.63), r"\mathbf{R}", pos="below")
    b.arrow(P, tuple(e + 0.04 * (p - e) for p, e in zip(P, E)), color="accent", width=1.2)
    b.label((3.1, 2.4), r"\mathbf{r}", pos="above right", color="accent", gap=3)
    a.caption, b.caption = "two places", "one place and one arrow"
