"""Q1, Chapter 6, fig:rth-opening. The apparatus of Geiger and Marsden (1913), a vertical cut redrawn as a scheme
after their Fig. 1: the box B on the platform A, closed by the plate P; the tube T through the joint C, fixed to the
stand L, with the source R, the slit D and the foil F; the microscope M with the screen S, which turn with the box.
The source is 2.5 cm from the foil and the screen 1.6 cm from it, to scale; the rest is not."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A scheme of an apparatus in a vertical cut. A round box labelled B stands on a flat platform labelled A, and "
       "a plate labelled P closes its top. A tube labelled T comes up through the middle of the platform, through a "
       "joint labelled C, and holds a thin foil labelled F at its top. Left of the foil a small source labelled R "
       "sits in a holder with a slit labelled D, and a thin beam goes from R through D to F. A distance of 2.5 cm is "
       "marked from R to F. A microscope labelled M goes through the right wall of the box, and a screen labelled S "
       "is fixed to its inner end. A dashed circle of radius 1.6 cm around F passes through S. A curved arrow under "
       "the platform shows that the platform and the box turn. Below the platform, the tube goes down to a stand "
       "labelled L.")

RF, FS = 2.5, 1.6        # cm, the source to the foil and the foil to the screen
assert (RF, FS) == (2.5, 1.6)


@figure("q1-06-opening", size=(FULL, 3.4), alt=ALT)
def opening(c):
    w = style.VECTOR
    # the box B and its top plate P
    c.rounded_rect(-3.1, -1.8, 3.0, 1.9, 0.12, color="ink", width=w)
    c.region([(-3.2, 1.9), (3.1, 1.9), (3.1, 2.05), (-3.2, 2.05)], color="ink", k=0.6)
    c.text((-2.7, 2.05), "P", pos="above", gap=2)
    c.text((-2.75, 1.55), "B", pos="center")
    # the platform A and the joint C
    c.region([(-3.7, -2.0), (3.6, -2.0), (3.6, -1.8), (-3.7, -1.8)], color="ink", k=0.55)
    c.text((-3.7, -1.9), "A", pos="left", gap=3)
    c.polygon([(-0.42, -2.25), (0.42, -2.25), (0.42, -1.55), (-0.42, -1.55)], color="ink", width=style.CTRL,
              fill="white")
    c.text((0.42, -2.15), "C", pos="right", gap=3)
    # the tube T down to the stand L
    for s in (-1, 1):
        c.segment((0.12 * s, -0.25), (0.12 * s, -3.15), color="ink", width=w)
    c.text((0.12, -1.2), "T", pos="right", gap=3)
    c.region([(-1.0, -3.4), (1.0, -3.4), (0.7, -3.15), (-0.7, -3.15)], color="ink", k=0.55, edge="ink")
    c.text((1.0, -3.3), "L", pos="right", gap=3)
    # the turning of the platform and the box
    ph.ellipse(c, (0, -2.65), 1.05, 0.16, color="ink", width=style.CTRL)
    c.arrow((0.5, -2.808), (0.85, -2.745), color="ink", width=style.CTRL)
    # the foil F on top of the tube
    c.segment((-0.12, -0.25), (0.12, -0.25), color="ink", width=w)
    c.segment((0, -0.25), (0, 0.28), color="accent", width=1.6)
    c.text((0, 0.28), "F", pos="above", gap=2)
    # the source R in its holder with the slit D, on an arm from the tube
    c.polygon([(-2.85, -0.2), (-1.15, -0.2), (-1.15, 0.2), (-2.85, 0.2)], color="ink", width=w)
    c.point((-RF, 0), color="accent", r=2.2)
    c.text((-RF, -0.2), "R", pos="below", gap=3)
    for s in (-1, 1):
        c.segment((-1.15, 0.04 * s), (-1.15, 0.2 * s), color="ink", width=1.6)
    c.text((-1.15, 0.2), "D", pos="above", gap=2)
    c.path([(-2.0, -0.2), (-2.0, -0.6), (-0.12, -0.6)], color="ink", width=w)
    c.segment((-RF, 0), (0, 0), color="accent", width=style.CTRL)
    ph.dimension(c, (-RF, 0.75), (0, 0.75), r"2.5\ \mathrm{cm}")
    # the screen S and the microscope M through the right wall
    c.circle((0, 0), FS, color="muted", width=style.CTRL, dash="dashed")
    c.segment((FS, -0.25), (FS, 0.25), color="accent", width=1.6)
    c.text((FS, 0.25), "S", pos="above left", gap=2)
    c.polygon([(FS + 0.05, -0.18), (4.1, -0.18), (4.1, 0.18), (FS + 0.05, 0.18)], color="ink", width=w,
              fill="white")
    c.polygon([(4.1, -0.25), (4.5, -0.25), (4.5, 0.25), (4.1, 0.25)], color="ink", width=w, fill="white")
    c.text((4.3, 0.25), "M", pos="above", gap=2)
    ph.dimension(c, (0, -0.75), (FS, -0.75), r"1.6\ \mathrm{cm}", offset=0.0)
