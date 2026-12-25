"""S15, Chapter 4, fig:cen-ex-car (ex:cen-car). The car of ex:kpe-car, 1200 kg, brakes from 50 km/h with locked wheels
on dry concrete, mu_k = 0.70, and skids 14.05 m to rest (CAR_* of _s15_04b.py). (a) A grey dashed line where the
wheels lock, the car partway through the skid with its open velocity arrow v, a dark skid mark on the road behind its
wheels, the kinetic friction of the road on the tyres (the friction colour of ph.FORCES, drawn at the road), a
dashed line where it stops, marked v = 0, and the 14.05 m below the road. (b) The energy bar chart drawn with
bar_chart: K = 115.7 kJ before, E_th = 115.7 kJ after, no bar of work, one unit of the drawing for each 160 kJ.
"""

from _s15_03a import bar_chart, car, open_arrow
from _s15_04b import CAR_D, CAR_ETH

from phb.figlib import figure, style
from phb.figlib import physics as ph

S = 1 / 160e3
D = 2.6                        # the 14.05 m as drawn
XC = 1.7                       # the front of the car, partway through the skid
assert f"{CAR_D:.2f}" == "14.05" and f"{CAR_ETH / 1000:.1f}" == "115.7"

ALT = ("Two parts. (a) A small car skids to the right on a level road. Behind its wheels a thick dark skid mark runs "
       "back along the road to a dashed upright line marked wheels lock. An open arrow v points forward above the "
       "car. A solid arrow at the road under the car points backward, to the left. Ahead, a dashed upright line "
       "marked v = 0 shows where the car stops, and a dimension line below the road marks 14.05 m between the two "
       "dashed lines. (b) An energy bar chart. Before, at 50 km/h, the bar of K rises to 115.7 kJ. After, at rest, "
       "K has no bar and the bar of E_th rises to 115.7 kJ.")


@figure("s15-04-ex-car", size=(5.1, 2.0), panels=2, ratios=(1.55, 1), alt=ALT)
def ex_car(a, b):
    a.caption = "a skid"
    ph.ground(a, -0.45, D + 0.3, 0.0)
    a.path([(0.0, 0.0), (0.0, 0.62)], color="muted", width=style.CTRL, dash="dashed")
    a.text((0.0, 0.66), "wheels lock", pos="above")
    a.path([(0.0, 0.012), (XC - 0.22, 0.012)], color="ink", width=2.4)
    car(a, XC, 0.0)
    open_arrow(a, (XC - 0.45, 0.72), (XC + 0.2, 0.72), w=0.035, head=0.13)
    a.label((XC - 0.12, 0.77), "v", pos="above", gap=2)
    tip = ph.force(a, (XC - 0.8, 0.0), (-0.42, 0.0), kind="friction")
    a.label(tip, r"F_{f,k}", pos="above left", gap=3, color="series2")
    a.path([(D, 0.0), (D, 0.62)], color="muted", width=style.CTRL, dash="dashed")
    a.label((D, 0.62), "v = 0", pos="above", gap=2)
    ph.dimension(a, (D, -0.36), (0.0, -0.36), r"14.05\,\mathrm{m}")
    b.caption = "energy bars"
    vals = {("before", "K"): r"115.7\,\mathrm{kJ}", ("after", "Eth"): r"115.7\,\mathrm{kJ}"}
    bar_chart(b, (0.0, 0.0), {"K": CAR_ETH}, {"Eth": CAR_ETH}, scale=S, w=0.4, gap=0.15, sep=0.8,
              keys=("K", "Eth"), heads=("at 50 km/h", "at rest"), values=vals, head_drop=0.45)
