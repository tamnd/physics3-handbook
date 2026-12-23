"""S14, Chapter 12, fig:spr-exr-slackline (exr:spr-slackline). (a) A slackline between two trees, with a walker
standing still at its middle. (b) The left half of the line as a right triangle: its length L = 5.00 m, its sag
h = 0.50 m and its run (SL_L, SL_H of _s14_12c.py). The sag is drawn larger than to scale, in both panels.
"""

from _s14_12c import SL_H, SL_L

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (SL_L, SL_H) == (5.00, 0.50)

ALT = ("Two panels. (a) Two tree trunks stand on the ground. A line is tied to both trunks at the same height and "
       "sags to a low point in the middle, where a stick person stands with the arms out. (b) A right triangle for "
       "the left half of the line: the sloping side is marked L equals 5.00 m, the short upright side at the low "
       "point is marked h equals 0.50 m, and the level side at the top is marked run.")

RUN = 4.975              # m, the run of each half, as drawn
SAG = 1.0                # m, the sag as drawn (twice the 0.50 m of the text)
TOP = 1.9                # m, the height of the knots


def tree(c, x):
    """A tree trunk 0.3 m thick from the ground to the top of the drawing, at x."""
    c.path([(x - 0.15, 0.0), (x - 0.15, 3.2), (x + 0.15, 3.2), (x + 0.15, 0.0)], color="ink", width=style.CURVE,
           closed=True, fill="muted!25")


@figure("s14-12-exr-slackline", size=(5.25, 1.9), panels=2, ratios=(1.8, 1.0), share=False, alt=ALT)
def slackline(a, b):
    a.caption = "the line and the walker"
    x0, x1 = 0.15, 0.15 + 2 * RUN
    xm = 0.5 * (x0 + x1)
    ph.ground(a, -0.6, x1 + 0.75, 0.0)
    tree(a, 0.0)
    tree(a, x1 + 0.15)
    ph.rope(a, [(x0, TOP), (xm, TOP - SAG), (x1, TOP)])
    ph.person(a, (xm, TOP - SAG), h=1.7, arm=20.0)
    a.view(-0.6, x1 + 0.75, -0.2, 3.3)

    b.caption = "the left half"
    w, hgt = 2.0, 0.6
    b.path([(0.0, hgt), (w, 0.0)], color="ink", width=style.CURVE)
    b.path([(w, 0.0), (w, hgt), (0.0, hgt)], color="muted", width=style.CTRL, dash="dashed")
    b.label((0.5 * w, 0.5 * hgt), r"L = 5.00\,\mathrm{m}", pos="below left", gap=8)
    b.label((w, 0.5 * hgt), r"h = 0.50\,\mathrm{m}", pos="right", gap=3)
    b.text((0.5 * w, hgt), "run", pos="above", gap=3)
    b.view(-0.3, 3.2, -0.3, 1.0)
