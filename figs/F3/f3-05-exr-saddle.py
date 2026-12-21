"""F3, Chapter 5, fig:grd-exr-saddle. The pass of exr:grd-saddle, h = h0 + c (x^2 - y^2).

h0 = 500 m and c = 2.0e-4 1/m on the square of 300 m round the middle, as grey bands (darker is higher) with contour
lines every 1 m at 500.5 m, 501.5 m, ... and 499.5 m, 498.5 m, ... The contour line h = 500 m itself (the pair of lines
y = +x and y = -x) and the fall lines are left out: the exercise asks for them. The point (100 m, 1 m) is a dot in the
accent. Words show the way to the two tops along x and into the two valleys along y.
"""

from _f3_05 import sample, shade

from phb.figlib import HALF, figure, style

H0, C = 500.0, 2.0e-4


def h(x, y):
    return H0 + C * (x * x - y * y)


BOX = (-150.0, 150.0, -150.0, 150.0)
GRID = sample(h, BOX, 120)
LEVELS = [H0 + k + 0.5 for k in range(-5, 5)]                # 495.5 m to 504.5 m, every 1 m, none at h0
assert abs(h(150, 0) - 504.5) < 1e-9 and abs(h(0, 150) - 495.5) < 1e-9

ALT = ("A square map, 300 metres on a side, of a pass between two tops, with axes x and y in metres through its "
       "middle. It is shaded in grey: darker to the left and to the right, along x, toward the two tops, and lighter "
       "up and down, along y, into the two valleys. Thin contour lines, 1 metre apart in height, are curves that bend "
       "away from the middle: those on the left and on the right open toward the tops, those above and below open "
       "toward the valleys. A coloured dot sits at x = 100 metres, a little above the x axis.")


@figure("f3-05-exr-saddle", size=(HALF + 0.4, 2.7), alt=ALT)
def saddle(c):
    shade(c, GRID, LEVELS, light=0.95, dark=0.55, width=style.CONSTR)
    x0, x1, y0, y1 = BOX
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.VECTOR, closed=True)
    c.axes(x0, x1, y0, y1, xlabel=r"x\ (\mathrm{m})", ylabel=r"y\ (\mathrm{m})", xticks=[-100, 100],
           yticks=[-100, 100], zero="", over=25)
    for x, pos in ((x0, "right"), (x1, "left")):
        c.text((x, 40), "to a top", pos=pos, size="footnotesize", halo=True)
    for y, pos in ((y0, "above"), (y1, "below")):
        c.text((45, y), "valley", pos=pos, size="footnotesize", halo=True)
    c.point((100, 1), color="accent", r=2.2)
