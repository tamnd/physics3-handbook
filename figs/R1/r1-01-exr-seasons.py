"""R1, Chapter 1, fig:gal-exr-seasons, for exr:gal-seasons. The orbit of the Earth seen from above (north up out of
the page, so the Earth goes round counterclockwise), not to scale. The Sun moves through the ether at 20 km/s to the
right. At A, at the bottom of the orbit, the orbital velocity of 29.8 km/s points to the right, with the motion of
the Sun; half a year later, at B at the top, it points to the left. The answers: 49.8 and 9.8 km/s.
"""

from phb.figlib import WIDE, figure, style

R = 0.85
assert round(20 + 29.8, 1) == 49.8 and round(29.8 - 20, 1) == 9.8

ALT = ("The orbit of the Earth as a circle seen from above, with the Sun at its centre. An arrow from the Sun "
       "points to the right, labelled 20 kilometres per second: the motion of the Sun through the ether. The Earth "
       "is drawn at A, at the bottom of the circle, where its velocity of 29.8 kilometres per second points to the "
       "right, and at B, at the top, where it points to the left.")


@figure("r1-01-exr-seasons", size=(WIDE, 2.3), alt=ALT)
def seasons(c):
    c.circle((0, 0), R, color="ink", width=style.CTRL)
    c.point((0, 0), color="accent", r=4.0)
    c.text((0, 0), "Sun", pos="below left", gap=5)
    c.arrow((0.12, 0), (0.75, 0), color="accent", width=style.VECTOR)
    c.label((0.45, 0), r"20\ \mathrm{km/s}", pos="above", color="accent")
    for name, y, d, pos in (("A", -R, 1, "below"), ("B", R, -1, "above")):
        c.point((0, y), color="ink", r=2.6)
        c.label((0, y), name, pos=pos, gap=4)
        c.arrow((0, y), (d * 0.75, y), color="ink", width=style.VECTOR)
        c.label((d * 0.75, y), r"29.8\ \mathrm{km/s}", pos="right" if d > 0 else "left", gap=3)
    c.arc((0, 0), R + 0.12, 300, 330, color="ink", width=style.CTRL, arrow="->")
