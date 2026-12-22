"""S14, Chapter 5, fig:tdm-plane. The plane of ex:tdm-plane (PLANE of _s14_05a): 250 km/h relative to the air and a
wind of 60 km/h toward the east. (a) Pointed north: v_PA + v_AG = v_PG, 257.1 km/h, a little east of north. (b) Pointed
a little west, so that the west part of v_PA, 60 km/h, cancels the wind: v_PG points due north at
sqrt(250^2 - 60^2) = 242.7 km/h. Scale: 0.0064 in per km/h.
"""

from _s14_05a import PLANE_NORTH, PLANE_V, WIND_V, north, open_arrow, plane

from phb.figlib import figure

U = 0.0064

ALT = ("Two panels, each with a small plane seen from above and three open arrows. (a) The plane points up, to the "
       "north. An open arrow points up, marked v_PA, 250 km/h. From its head a short open arrow points to the "
       "right, marked v_AG, 60 km/h. A coloured open arrow from the tail of the first to the head of the second, a "
       "little right of up, is marked v_PG, 257 km/h. A north arrow is marked N. (b) The plane points a little to "
       "the left of up. An open arrow in that direction is marked v_PA, 250 km/h. From its head a short open arrow "
       "points to the right, marked v_AG, 60 km/h, and ends straight above the start. A coloured open arrow points "
       "straight up from the start to there, marked v_PG, 243 km/h.")


def triangle(c, pa, lpa, lpg, side):
    o = (0.0, 0.0)
    head = (U * pa[0], U * pa[1])
    end = (head[0] + U * WIND_V, head[1])
    open_arrow(c, o, head, color="ink", w=0.03, head=0.13)
    c.label((head[0] / 2, head[1] / 2), lpa, pos="left", gap=6)
    open_arrow(c, head, end, color="ink", w=0.03, head=0.12)
    c.label(((head[0] + end[0]) / 2, head[1]), r"\mathbf{v}_\text{AG},\ 60\,\mathrm{km/h}", pos="above", gap=5)
    open_arrow(c, o, end, color="accent", w=0.03, head=0.13)
    c.label((end[0] / 2, end[1] / 2), lpg, pos=side, color="accent", gap=6)
    plane(c, (0.0, -0.3), heading=pa)


@figure("s14-05-plane", size=(4.6, 2.6), panels=2, alt=ALT)
def plane_fig(a, b):
    triangle(a, (0.0, PLANE_V), r"\mathbf{v}_\text{PA},\ 250\,\mathrm{km/h}", r"\mathbf{v}_\text{PG},\ 257\,\mathrm{km/h}",
             "right")
    north(a, (0.9, -0.5))
    triangle(b, (-WIND_V, PLANE_NORTH), r"\mathbf{v}_\text{PA},\ 250\,\mathrm{km/h}",
             r"\mathbf{v}_\text{PG},\ 243\,\mathrm{km/h}", "right")
