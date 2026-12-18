"""M1, Chapter 1, fig:ball-up-down-graphs. A ball thrown straight up at 12 m/s: y, v and a against t.

y = 12 t - g t^2 / 2 with g = 9.81 m/s^2: the top is at t = 12/g = 1.22 s and y = 144/(2g) = 7.34 m; the ball is back
at the hand at 2.45 s with v = -12 m/s. The acceleration is -g for the whole flight. A dashed line marks the top.
"""

from _m1_01 import G_MODEL, Frame

from phb.figlib import WIDE, figure, style

V0 = 12.0
TOP, END = V0 / G_MODEL, 2 * V0 / G_MODEL
YTOP = V0 ** 2 / (2 * G_MODEL)
assert abs(TOP - 1.22) < 0.005 and abs(END - 2.45) < 0.005 and abs(YTOP - 7.34) < 0.005

ALT = ("Three graphs on one time axis from 0 to 2.45 seconds. Top: the height, a parabola from 0 up to 7.34 metres "
       "at 1.22 seconds and back to 0. Middle: the velocity, a straight line from 12 down to minus 12 metres per "
       "second that crosses zero at 1.22 seconds. Bottom: the acceleration, a flat line at minus 9.81 metres per "
       "second squared. A dashed vertical line at 1.22 seconds crosses the three graphs.")


@figure("m1-01-ball-up-down-graphs", size=(WIDE, 3.6), alt=ALT)
def updown(c):
    xr = (0, 2.7)
    fy = Frame(c, xr, (0, 8.6), (0, 6.6, 9.0, 9.4))
    fv = Frame(c, xr, (-14, 14), (0, 3.4, 9.0, 5.8))
    fa = Frame(c, xr, (-12, 2.5), (0, 0, 9.0, 2.4))
    ticks = [TOP, END]
    fy.axes(ylabel="y\\,(\\mathrm{m})", xticks=ticks, xticklabels=["", ""], yticks=[YTOP], yticklabels=["7.34"])
    c.curve(fy.fn(lambda t: V0 * t - G_MODEL * t * t / 2, 0, END), color="accent")
    fv.axes(ylabel="v\\,(\\mathrm{m/s})", xticks=ticks, xticklabels=["", ""], yticks=[-12, 12])
    c.curve([fv(0, V0), fv(END, -V0)], color="accent")
    fa.axes(ylabel="a\\,(\\mathrm{m/s^2})", xticks=ticks, xticklabels=["1.22", "2.45"], yticks=[-9.81],
            yticklabels=["-9.81"], xat=0.0)
    c.curve([fa(0, -G_MODEL), fa(END, -G_MODEL)], color="accent")
    c.path([fa(TOP, -12), fy(TOP, 8.6)], color="muted", width=style.CONSTR, dash="dashed")
    for f, y in ((fy, YTOP), (fv, 0.0), (fa, -G_MODEL)):
        c.point(f(TOP, y), color="ink", r=1.6)
