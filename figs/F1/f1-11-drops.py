"""F1, Chapter 11, fig:phe-drops. Four drops of water on wax with the contact angle 105 degrees and the half widths
0.5, 2, 5 and 20 mm, from the equation of Young and Laplace (_f1_11.DROPS). Each drop is scaled to the same width,
so only the shape changes. Above each drop is its half width, and under it the Bond number of the half width.
"""

from phb.figlib import FULL, figure, style, tint

from _f1_11 import DROP_A, DROPS, bond, half_width, height

XS = (0.75, 2.05, 3.35, 4.65)
Y0 = 0.45                                                   # the surface of the wax
W = 0.5                                                     # the drawn half width of each drop
BO = [bond(a) for a in DROP_A]
assert [f"{b:.2g}" for b in BO] == ["0.034", "0.54", "3.4", "54"]
BO_TXT = ("0.03", "0.54", "3.4", "54")


def outline(pts, x0):
    """The closed outline of the drop: the right side from the top down, then the left side up."""
    s = W / half_width(pts)
    h = height(pts)
    right = [(x0 + x * s, Y0 + (h - z) * s) for x, z in pts]
    left = [(x0 - x * s, Y0 + (h - z) * s) for x, z in reversed(pts)]
    return right + left


ALT = ("Four drops in light blue sit on a grey strip of wax, each drawn the same width. Above them are their half "
       "widths, 0.5 mm, 2 mm, 5 mm and 20 mm, and under them their Bond numbers, 0.03, 0.54, 3.4 and 54. The first "
       "drop is a round bead, nearly a full ball that touches the wax at its foot. The second is a little flat at the "
       "top. The third is a low dome with a flat top. The fourth is a thin flat puddle with curved edges.")


@figure("f1-11-drops", size=(FULL, 1.75), alt=ALT)
def drops(c):
    c.polygon([(0.1, Y0 - 0.1), (5.3, Y0 - 0.1), (5.3, Y0), (0.1, Y0)], fill=tint("ink", 0.85), color=None)
    c.path([(0.1, Y0), (5.3, Y0)], color="muted", width=style.CTRL)
    for x0, pts, a, bo in zip(XS, DROPS, DROP_A, BO_TXT):
        c.polygon(outline(pts, x0), fill=tint("series1", 0.7), color="series1", width=1.0)
        top = Y0 + height(pts) * W / half_width(pts)
        c.label((x0, max(top, Y0 + 0.62)), rf"a = {a * 1e3:g}\ \mathrm{{mm}}", pos="above", gap=4)
        c.label((x0, Y0 - 0.12), rf"\mathrm{{Bo}} = {bo}", pos="below", gap=3)
