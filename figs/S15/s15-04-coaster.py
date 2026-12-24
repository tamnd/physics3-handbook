"""S15, Chapter 4, fig:cen-coaster (sec:cen-roller-coaster), the still of the moving figure cen-coaster. Top: the
coaster of _s15_04a.py drawn to scale, S units of the drawing for each metre, above hatched ground (the level of
zero), with the points A (the top of the first hill, 40 m), B (the bottom of the first drop, 0 m), C (the top of the
second hill, 25 m) and D (the top of the third, 18 m), and the cart at rest at A. Bottom: the bars of K, U_g and E_th
at the four points for a cart from rest at A with no friction (U_g = h / 40 m of the total, K the rest, E_th zero),
with no numbers, and the dashed line of the total E.
"""

from _s15_04a import CO_H1, CO_POINTS, stage_bars, total_line, track_points

from phb.figlib import figure, style
from phb.figlib import physics as ph

S = 5.0 / 140.0
Y0 = 1.3          # the ground of the track in the drawing
TOP = 0.85        # the height of the total in the bars

ALT = ("Top: the track of a roller coaster seen from the side above hatched ground marked level of zero, with a "
       "small cart at the top of the highest hill. Four points of the track are marked: A at the top of the first "
       "hill, B at the bottom of the first drop, C at the top of the second hill and D at the top of the lower "
       "third hill. Bottom: four groups of three bars, K, U g and E th, headed A, B, C and D. At A only U g has a "
       "bar. At B only K has a bar, as high as U g at A. At C the U g bar is a little more than half of that "
       "height and the K bar is the rest. At D the U g bar is a little under half and the K bar is a little over "
       "half. E th has no bar at any point. A dashed grey line marked E runs across at the height of the bar at A.")


@figure("s15-04-coaster", size=(5.2, 3.3), alt=ALT)
def coaster(c):
    ph.ground(c, -0.1, 5.1, Y0)
    c.path([(x, Y0 + y) for x, y in track_points(s=S)], color="ink", width=style.CURVE)
    ph.cart(c, (36 * S, Y0 + CO_H1 * S), w=0.3, h=0.1, color="muted", k=0.6)
    c.text((5.1, Y0 - 0.2), "level of zero", pos="left")
    for name, (x, h) in CO_POINTS.items():
        p = (x * S, Y0 + h * S)
        c.point(p, r=2.0)
        c.label(p, rf"\mathrm{{{name}}}", pos="above", gap=4 if name != "A" else 22)
    xs = [0.75, 1.95, 3.15, 4.35]
    stages = [{"K": (CO_H1 - h) / CO_H1, "Ug": h / CO_H1} for _, h in CO_POINTS.values()]
    stage_bars(c, xs, 0.0, stages, scale=TOP, heads=tuple(CO_POINTS), head_y=-0.3)
    total_line(c, xs[0] - 0.5, xs[-1] + 0.5, TOP, text="E")
