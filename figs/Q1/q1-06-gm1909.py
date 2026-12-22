"""Q1, Chapter 6, fig:rth-gm1909. The apparatus of Geiger and Marsden (1909), a scheme after their text: the conical
tube AB of emanation with the mica window B, the reflector RR about 1 cm from the window, the lead plate P that
shields the zinc sulphide screen S from the direct rays, and the low power microscope M. Not to scale."""

from phb.figlib import WIDE, figure, style

ALT = ("A scheme of an apparatus in a plane. On the left a narrow cone labelled A B, the source tube, points down to "
       "the right, and its end B is closed by a thin line. Below it a long horizontal plate labelled R R, the "
       "reflector, lies on the floor. A thick vertical block labelled P, lead, stands above the plate with a gap "
       "under it, between the tube and a small screen labelled S on the right. A microscope labelled M looks at S "
       "from the right. Two arrows go from B down to the reflector, and from there one arrow goes up to the right, "
       "under the lead block, to the screen.")

A, B = (-2.7, 2.3), (-1.55, 0.95)


@figure("q1-06-gm1909", size=(WIDE, 2.4), alt=ALT)
def gm1909(c):
    w = style.VECTOR
    # the tube AB, narrowing towards B, closed by the window
    ux, uy = B[0] - A[0], B[1] - A[1]
    ln = (ux * ux + uy * uy) ** 0.5
    nx, ny = -uy / ln, ux / ln
    pa = [(A[0] + s * 0.22 * nx, A[1] + s * 0.22 * ny) for s in (-1, 1)]
    pb = [(B[0] + s * 0.09 * nx, B[1] + s * 0.09 * ny) for s in (-1, 1)]
    c.region([pa[0], pb[0], pb[1], pa[1]], color="accent", k=0.85)
    c.segment(pa[0], pb[0], color="ink", width=w)
    c.segment(pa[1], pb[1], color="ink", width=w)
    c.segment(pa[0], pa[1], color="ink", width=w)
    c.segment(pb[0], pb[1], color="ink", width=1.4)
    c.text(A, "A", pos="above left", gap=3)
    c.text(B, "B", pos="below left", gap=4)
    # the reflector RR on the floor
    c.region([(-2.4, -0.14), (1.4, -0.14), (1.4, 0.0), (-2.4, 0.0)], color="ink", k=0.55, edge="ink")
    c.text((-2.4, -0.07), "R", pos="left", gap=3)
    c.text((1.4, -0.07), "R", pos="right", gap=3)
    # the lead plate P, with a gap under it
    c.region([(0.0, 0.55), (0.4, 0.55), (0.4, 2.5), (0.0, 2.5)], color="ink", k=0.6, edge="ink")
    c.text((0.2, 2.5), "P", pos="above", gap=2)
    # the screen S and the microscope M
    s0, s1 = (1.75, 0.75), (1.95, 1.25)
    c.segment(s0, s1, color="accent", width=1.8)
    c.text(s1, "S", pos="above left", gap=3)
    c.polygon([(2.0, 0.83), (3.3, 0.83), (3.3, 1.17), (2.0, 1.17)], color="ink", width=w, fill="white")
    c.polygon([(3.3, 0.75), (3.6, 0.75), (3.6, 1.25), (3.3, 1.25)], color="ink", width=w, fill="white")
    c.text((3.45, 1.25), "M", pos="above", gap=2)
    # the paths: two down to the reflector, one up under the lead to the screen
    c.arrow(B, (-1.0, 0.0), color="accent", width=style.VECTOR)
    c.arrow(B, (-0.25, 0.0), color="accent", width=style.VECTOR)
    c.arrow((-0.25, 0.0), (1.8, 0.95), color="accent", width=style.VECTOR)
