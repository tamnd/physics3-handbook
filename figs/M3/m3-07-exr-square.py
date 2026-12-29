"""M3, Chapter 7, fig:rgd-exr-square (exr:rgd-square). A carpenter's square: two thin rods of length l = 1 along x and
y, joined at the corner O. The centre of mass is the mean of the centres of the rods, (l/2, 0) and (0, l/2), so it
lies at (l/4, l/4), on the dashed line that halves the right angle."""

from phb.figlib import HALF, figure, style, tint

L, T = 2.0, 0.09
CM = (L / 4, L / 4)
assert CM == ((L / 2 + 0) / 2, (0 + L / 2) / 2)
ALT = ("Two thin bars meet at a right angle at the corner O, one along the x axis and one along the y axis, each "
       "marked l. A dashed line from O halves the right angle. A dot on it, a quarter of the way along each bar, is "
       "the centre of mass, marked l over 4, l over 4.")


@figure("m3-07-exr-square", size=(HALF, 2.3), alt=ALT)
def square(c):
    c.path([(0, 0), (L, 0), (L, T), (T, T), (T, L), (0, L)], color="ink", width=style.CTRL, closed=True,
           fill=tint("ink", 0.7))
    c.arrow((L, 0), (L + 0.45, 0), color="ink", width=style.AXIS)
    c.label((L + 0.45, 0), "x", pos="right", gap=2)
    c.arrow((0, L), (0, L + 0.45), color="ink", width=style.AXIS)
    c.label((0, L + 0.45), "y", pos="above", gap=2)
    c.path([(0, 0), (1.3, 1.3)], color="muted", width=style.CTRL, dash="dashed")
    c.point(CM, r=1.8, color="accent")
    c.label(CM, "(l/4, l/4)", pos="right", gap=4, color="accent")
    c.point((0, 0), r=1.4)
    c.label((0, 0), "O", pos="below left", gap=2)
    c.label((L / 2, 0), "l", pos="below", gap=3)
    c.label((0, L / 2), "l", pos="left", gap=3)
