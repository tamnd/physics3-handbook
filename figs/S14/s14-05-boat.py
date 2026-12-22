"""S14, Chapter 5, fig:tdm-boat (moving figure tdm-river). The boat of ex:tdm-boat (BOAT of _s14_05a): 3.0 m/s
straight across relative to the water, a current of 2.0 m/s, a river 60 m wide. (a) The river from above, to scale
(0.0283 in per metre): the boat points straight across (dashed), moves along the straight line over the ground and
lands 40 m down the river after 20 s. (b) The velocities, head to tail, 0.4 in per m/s: v_BR + v_RG = v_BG, 3.61 m/s.
"""

from _s14_05a import BOAT_DRIFT, BOAT_V, RIVER_V, RIVER_W, boat, open_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 1.7 / RIVER_W        # in per metre
U = 0.4                  # in per m/s
X0 = 0.3

ALT = ("Two panels. (a) A river seen from above, between two straight banks, with the water flowing to the right. "
       "A dimension line across the river is marked 60 m. A small boat on the lower bank points straight across, "
       "and a dashed line goes straight across from it. A coloured line goes from the boat up and to the right to a "
       "point on the upper bank. A dimension line along the upper bank from the dashed line to this point is "
       "marked 40 m. An open arrow in the water points to the right, marked current 2.0 m/s. (b) An open arrow "
       "points up, marked v_BR, 3.0 m/s. From its head an open arrow points to the right, marked v_RG, 2.0 m/s. A "
       "coloured open arrow from the tail of the first to the head of the second is marked v_BG, 3.61 m/s.")


@figure("s14-05-boat", size=(5.2, 2.6), panels=2, alt=ALT)
def boat_fig(a, b):
    w = K * RIVER_W
    a.region([(-0.3, 0.0), (2.4, 0.0), (2.4, w), (-0.3, w)], color="muted", k=0.85)
    for y in (0.0, w):
        a.path([(-0.3, y), (2.4, y)], color="ink", width=style.VECTOR)
    ph.dimension(a, (-0.15, 0.0), (-0.15, w), r"60\,\mathrm{m}")
    a.path([(X0, 0.12), (X0, w)], color="muted", width=style.CONSTR, dash="dashed")
    land = (X0 + K * BOAT_DRIFT, w)
    a.path([(X0, 0.0), land], color="accent", width=style.CURVE)
    a.circle(land, 0.035, color="accent", width=style.CTRL, fill="accent")
    boat(a, (X0, 0.1))
    ph.dimension(a, (X0, w + 0.15), (land[0], w + 0.15), r"40\,\mathrm{m}")
    open_arrow(a, (1.6, 0.55), (1.6 + 0.25 * RIVER_V, 0.55), color="ink", w=0.03, head=0.12)
    a.text((1.85, 0.62), "current", pos="above")
    a.label((1.85, 0.48), r"2.0\,\mathrm{m/s}", pos="below", gap=2)
    o = (0.0, 0.0)
    top = (0.0, U * BOAT_V)
    end = (U * RIVER_V, U * BOAT_V)
    open_arrow(b, o, top, color="ink", w=0.03, head=0.13)
    b.label((0.0, top[1] / 2), r"\mathbf{v}_\text{BR},\ 3.0\,\mathrm{m/s}", pos="left", gap=5)
    open_arrow(b, top, end, color="ink", w=0.03, head=0.13)
    b.label((end[0] / 2, top[1]), r"\mathbf{v}_\text{RG},\ 2.0\,\mathrm{m/s}", pos="above", gap=5)
    open_arrow(b, o, end, color="accent", w=0.03, head=0.13)
    b.label((end[0] / 2, end[1] / 2), r"\mathbf{v}_\text{BG},\ 3.61\,\mathrm{m/s}", pos="right", color="accent",
            gap=6)
    b.right_angle(top, o, end)
