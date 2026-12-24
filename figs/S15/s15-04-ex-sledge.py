"""S15, Chapter 4, fig:cen-ex-sledge (ex:cen-sledge). The sledge and the child of ex:wrk-sledge, 25 kg, reach level
snow at the foot of a hill at 6.0 m/s and slide 18.349 m to rest with mu_k = 0.10 (SL_* of _s15_04b.py). (a) The foot
of the hill on the left, the sledge with the child on the level snow, the open arrow of its velocity, the kinetic
friction of the snow on it (the friction colour of ph.FORCES), a dashed line where it stops, marked v = 0, and the
18.3 m below the snow. (b) The bars of K and E_th at the foot of the hill, halfway (9.17 m) and at the stop, drawn
with stage_bars of _s15_03b.py: 450 and 0 J, 225 and 225 J, 0 and 450 J; a dashed grey line marks the total, 450 J.
"""

from _s15_01a import sitter, sledge
from _s15_03a import open_arrow
from _s15_03b import stage_bars
from _s15_04b import SL_D, SL_K, SL_STAGES

from phb.figlib import figure, style
from phb.figlib import physics as ph

D = 2.1                        # the 18.3 m as drawn
SW = 0.62                      # the length of the sledge
S = 1 / 450.0                  # one unit of the drawing for 450 J
assert f"{SL_D:.1f}" == "18.3" and SL_K == 450.0

ALT = ("Two parts. (a) On the left a snowy hill curves down to level snow. A child sits on a sledge on the level "
       "snow, facing right. An open arrow above the sledge is marked 6.0 m/s. A solid arrow F_f,k at the runner "
       "points backward, to the left. Ahead, a dashed upright line marked v = 0 shows where the sledge stops, and a "
       "dimension line below the snow marks 18.3 m from the front of the sledge to that line. (b) Three groups of "
       "two bars, K and E_th, headed foot of hill, halfway and stop. At the foot K is 450 J and E_th has no bar. "
       "Halfway each bar is 225 J. At the stop K has no bar and E_th is 450 J. A dashed grey line marked 450 J runs "
       "across at the top of the full bars.")


@figure("s15-04-ex-sledge", size=(5.2, 2.0), panels=2, ratios=(1.1, 1.2), alt=ALT)
def ex_sledge(a, b):
    a.caption = "sliding to rest"
    hill = [(-0.75, 0.0), (-0.75, 0.7)] + [(-0.75 + 0.06 * i, 0.7 * (1 - i / 12) ** 2) for i in range(1, 13)]
    a.path(hill, color="ink", width=style.VECTOR, closed=True, fill="muted!20")
    ph.ground(a, -0.75, D + 0.35 + 0.64, 0.0)
    x0 = 0.45
    sledge(a, x0, 0.0, w=SW, h=0.08)
    sitter(a, x0 + 0.22, 0.15, s=0.5)
    xf = x0 + SW
    open_arrow(a, (x0 + 0.25, 0.62), (x0 + 0.95, 0.62), w=0.035, head=0.13)
    a.label((x0 + 0.6, 0.67), r"6.0\,\mathrm{m/s}", pos="above", gap=3)
    tip = ph.force(a, (x0 + 0.3, 0.0), (-0.42, 0.0), kind="friction")
    a.label(tip, r"F_{f,k}", pos="above left", gap=1, color="series2")
    xs = xf + D
    a.path([(xs, 0.0), (xs, 0.6)], color="muted", width=style.CTRL, dash="dashed")
    a.label((xs, 0.6), "v = 0", pos="above", gap=2)
    ph.dimension(a, (xs, -0.32), (xf, -0.32), r"18.3\,\mathrm{m}")
    b.caption = "energy bars"
    xs3 = [0.0, 1.5, 3.0]
    vals = [{"K": r"450\,\mathrm{J}"}, {"K": r"225\,\mathrm{J}", "Eth": r"225\,\mathrm{J}"}, {"Eth": r"450\,\mathrm{J}"}]
    stage_bars(b, xs3, 0.0, list(SL_STAGES), keys=("K", "Eth"), scale=S, w=0.3, gap=0.38, values=vals,
               heads=("foot of hill", "halfway", "stop"), head_y=-0.36)
    b.path([(xs3[0] - 0.4, 1.0), (xs3[-1] + 0.6, 1.0)], color="muted", width=style.CONSTR, dash="dashed")
    b.label((xs3[-1] + 0.6, 1.0), r"450\,\mathrm{J}", pos="right", color="muted")
