"""M1, Chapter 5, fig:tsiolkovsky-1903. A sketch of a rocket of the kind that Tsiolkovsky described in 1903:
our drawing from his description."""

from phb.figlib import WIDE, figure, style, tint

ALT = ("A sketch of a rocket lying on its side, nose to the right. Two tanks, of liquid hydrogen and of liquid "
       "oxygen, feed a small chamber at the back, and the hot gas leaves to the left through a long tube that "
       "widens toward its open end.")


@figure("m1-05-tsiolkovsky-1903", size=(WIDE, 1.8), alt=ALT)
def sketch(c):
    # the hull; the tanks are wide enough for their labels
    c.path([(0.0, -0.8), (5.2, -0.8), (6.6, 0.0), (5.2, 0.8), (0.0, 0.8)], color="ink", closed=True,
           fill=tint("muted", 0.9))
    c.rounded_rect(2.9, -0.6, 5.35, 0.6, 0.15, color="series2", fill=tint("series2", 0.65))
    c.text((4.125, 0.0), "liquid hydrogen")
    c.rounded_rect(0.7, -0.6, 2.75, 0.6, 0.15, color="series1", fill=tint("series1", 0.65))
    c.text((1.725, 0.0), "liquid oxygen")
    # the pipes and the chamber
    c.path([(2.9, -0.4), (0.6, -0.4), (0.4, -0.15)], color="ink", width=style.CTRL)
    c.path([(0.7, 0.4), (0.6, 0.4), (0.4, 0.15)], color="ink", width=style.CTRL)
    c.circle((0.25, 0.0), 0.22, color="ink", fill=tint("series3", 0.4))
    # the long tube that widens toward the back
    c.polygon([(0.05, -0.1), (-2.6, -0.55), (-2.6, 0.55), (0.05, 0.1)], color="ink", fill=tint("muted", 0.7))
    c.arrow((-2.8, 0.0), (-3.9, 0.0), color="series3", width=1.2)
    c.text((-3.4, 0.25), "gas", pos="above")
