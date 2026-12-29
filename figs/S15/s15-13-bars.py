"""S15, Chapter 13, fig:flu-bars (sec:flu-bernoulli). Bernoulli's three terms as stacked bars at three places of one
pipe (BARS_* of _s15_13b.py): (1) wide and low, 2.0 m/s; (2) narrow (half the area) and low, 4.0 m/s; (3) wide again
after a climb of 1.0 m, 2.0 m/s. The pressure p - p0 is 20 kPa above the air at (1). Each bar stacks p - p0, 1/2 rho
v^2 and rho g h to scale (22 kPa in all); a dashed line at the total. The pipe is drawn below, not to scale. Colours
as the energy bars of Chapter 3: series5 for the kinetic term, series1 for the potential term; series3 for the
pressure. No numbers on the bars.
"""

from _s15_13b import BARS_KE, BARS_P, BARS_PE, BARS_TOTAL

from phb.figlib import figure, style

assert f"{BARS_TOTAL:.0f}" == "22000"
assert all(abs(p + k + u - BARS_TOTAL) < 1e-9 for p, k, u in zip(BARS_P, BARS_KE, BARS_PE))

XS = (0.55, 2.05, 4.05)       # the three places
BASE = 1.05                   # the foot of the bars
KB = 1.6 / BARS_TOTAL         # units of the drawing for each pascal
BW = 0.22                     # half the width of a bar
COL = ("series3", "series5", "series1")   # p - p0, 1/2 rho v^2, rho g h
NAMES = (r"p - p_0", r"\frac{1}{2}\rho v^2", r"\rho g h")
RW, RN = 0.22, 0.156          # half the widths of the pipe in the drawing (the narrow part has half the area)
CLIMB = 0.45                  # the climb of the pipe in the drawing
assert abs((RN / RW) ** 2 - 0.5) < 0.01

ALT = ("A pipe, drawn below, is wide and level on the left at place 1, narrows at place 2, widens again and then "
       "climbs to a higher level at place 3. Above each place stands a bar made of three parts, p minus p 0, one half "
       "rho v squared and rho g h, as a key on the right shows. A dashed line runs across the tops of the three bars, "
       "which have the same height. At place 1 the bar is mostly p minus p 0, with a thin part of one half rho v "
       "squared. At place 2 the part of one half rho v squared is four times as tall and the pressure part is "
       "shorter. At place 3 the part of one half rho v squared is thin again, a part of rho g h appears, and the "
       "pressure part is the shortest.")


def pipe(c):
    up = [(-0.1, RW), (1.15, RW), (1.45, RN), (2.65, RN), (2.95, RW), (3.25, RW), (3.65, RW + CLIMB),
          (4.6, RW + CLIMB)]
    lo = [(-0.1, -RW), (1.15, -RW), (1.45, -RN), (2.65, -RN), (2.95, -RW), (3.25, -RW),
          (3.65, -RW + CLIMB), (4.6, -RW + CLIMB)]
    c.path(up + lo[::-1], color=None, closed=True, fill="series1!15")
    c.path(up, color="ink", width=style.CURVE)
    c.path(lo, color="ink", width=style.CURVE)


@figure("s15-13-bars", size=(4.6, 2.3), alt=ALT)
def bars_fig(c):
    pipe(c)
    for i, (x, p, k, u) in enumerate(zip(XS, BARS_P, BARS_KE, BARS_PE)):
        y0 = CLIMB if i == 2 else 0.0
        c.point((x, y0), r=1.6)
        c.label((x, y0 - RW), str(i + 1), pos="below", gap=2)
        y = BASE
        for val, col in zip((p, k, u), COL):
            if val > 0:
                h = KB * val
                c.path([(x - BW, y), (x + BW, y), (x + BW, y + h), (x - BW, y + h)], color=col, width=style.CTRL,
                       closed=True, fill=f"{col}!35")
                y += h
    top = BASE + KB * BARS_TOTAL
    c.path([(XS[0] - 0.45, top), (XS[-1] + 0.45, top)], color="muted", width=style.CONSTR, dash="dashed")
    c.path([(XS[0] - 0.45, BASE), (XS[-1] + 0.45, BASE)], color="ink", width=style.AXIS)
    for j, (col, name) in enumerate(zip(COL[::-1], NAMES[::-1])):
        y = top - 0.15 - 0.42 * j
        c.path([(5.0, y - 0.09), (5.25, y - 0.09), (5.25, y + 0.09), (5.0, y + 0.09)], color=col, width=style.CTRL,
               closed=True, fill=f"{col}!35")
        c.label((5.25, y), name, pos="right", gap=3)
    c.view(-0.25, 6.4, -0.5, 2.75)
