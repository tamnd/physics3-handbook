"""F3, Chapter 5, fig:grd-exr-plate. The isotherms of the heated plate of exr:grd-plate.

T = 40 - 50 x^2 - 100 y^2 in C, x and y in m, on the plate from -0.20 m to 0.20 m along x and -0.15 m to 0.15 m
along y, drawn in units of 0.1 m. Grey bands every 0.5 C (darker is warmer) with the isotherms, the hot point at the
centre, and the point (0.10 m, 0.10 m), at 38.5 C (asserted). No arrow is drawn: the gradient is what the exercise
asks for.
"""

from _f3_05 import level_label, sample, shade

from phb.figlib import HALF, figure, style


def T(x, y):
    return 40 - 50 * x * x - 100 * y * y


def T_drawn(u, v):                                          # the drawing is in units of 0.1 m
    return T(u / 10, v / 10)


assert abs(T(0.10, 0.10) - 38.5) < 1e-12
BOX = (-2.0, 2.0, -1.5, 1.5)
GRID = sample(T_drawn, BOX, 120)
LEVELS = [36 + 0.5 * k for k in range(8)]                   # 36.0 to 39.5 C

ALT = ("A rectangle, 0.4 metres wide and 0.3 metres high, with axes x and y in metres through its centre, ticks every "
       "0.1 metres. It is shaded in grey, darkest at the centre, where a dot marks the hot point. Thin lines of equal "
       "temperature, 0.5 degrees apart, make closed rings round the centre, longer along x than along y; some are "
       "marked 39.5, 38.5 and 37.5. A second dot sits at x = 0.10 and y = 0.10, on the line marked 38.5.")


@figure("f3-05-exr-plate", size=(HALF + 0.6, 2.4), alt=ALT)
def plate(c):
    lines = shade(c, GRID, LEVELS, light=0.95, dark=0.5, width=style.CONSTR)
    x0, x1, y0, y1 = BOX
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.VECTOR, closed=True)
    c.axes(x0, x1, y0, y1, xlabel=r"x\ (\mathrm{m})", ylabel=r"y\ (\mathrm{m})", xticks=[-1, 1], yticks=[-1, 1],
           xticklabels=["-0.1", "0.1"], yticklabels=["-0.1", "0.1"], zero="", over=0.3)
    for lev, near in ((39.5, (0.6, -0.6)), (38.5, (-1.3, -0.4)), (37.5, (-1.6, -1.0))):
        level_label(c, lines[lev], f"{lev}", near)
    c.point((0, 0), color="ink", r=2.0)
    c.point((1, 1), color="accent", r=2.2)
