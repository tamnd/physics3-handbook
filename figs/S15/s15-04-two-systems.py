"""S15, Chapter 4, fig:cen-two-systems (sec:cen-friction). The box of ex:wrk-slide, 5.0 kg, slides 2.4 m to rest on a
level floor with mu_k = 0.30 (BOX_* of _s15_04b.py): K = 35.316 J at the start. (a) The system is only the box (a
dashed outline round the box), treated as one body as in Chapter 3: friction, a force from outside, does
W_f = -35.316 J, and the bar chart shows K before, the grey bar of W_f and no K after. (b) The system is the box and
the floor (a dashed outline round both): friction acts inside, and the chart shows K before and E_th = 35.316 J after,
with no bar of work. One unit of the drawing for each 50 J.
"""

from _s15_03a import bar_chart, open_arrow
from _s15_04b import BOX_ETH

from phb.figlib import figure, style
from phb.figlib import physics as ph

S = 1 / 50.0
YG = 1.25                      # the floor of the scene, above the bars
assert f"{BOX_ETH:.1f}" == "35.3"

ALT = ("Two parts. Each shows a box on a level floor above an energy bar chart. A solid arrow at the bottom of the "
       "box points to the left, and an open arrow above it points to the right. (a) A dashed outline surrounds the "
       "box by itself, marked system. In the chart, the bar of K before rises to 35.3 J, a grey bar of W_f goes down "
       "from the base line to minus 35.3 J, and after, at rest, there is no bar of K. (b) A dashed outline surrounds "
       "the box and a piece of the floor, marked system. In the chart, the bar of K before rises to 35.3 J; after, "
       "at rest, K has no bar and the bar of E_th rises to 35.3 J.")


def scene(c, x0, x1, around_floor):
    ph.ground(c, x0, x1, YG)
    ph.block(c, (0.75, YG + 0.17), w=0.44, h=0.34, fill="muted", k=0.7)
    open_arrow(c, (0.55, YG + 0.5), (1.05, YG + 0.5), w=0.03, head=0.11)
    c.label((0.8, YG + 0.55), "v", pos="above", gap=2)
    tip = ph.force(c, (0.65, YG), (-0.42, 0.0), kind="friction")
    c.label(tip, r"F_{f,k}", pos="above", gap=3, color="series2")
    if around_floor:
        c.rounded_rect(x0 + 0.02, YG - 0.2, x1 - 0.02, YG + 0.42, 0.06, color="muted", width=style.CTRL,
                       dash="dashed")
        c.text((x1 - 0.02, YG + 0.42), "system", pos="above left")
    else:
        c.rounded_rect(0.48, YG + 0.02, 1.02, YG + 0.39, 0.05, color="muted", width=style.CTRL, dash="dashed")
        c.text((1.08, YG + 0.2), "system", pos="right")


@figure("s15-04-two-systems", size=(5.2, 2.7), panels=2, alt=ALT)
def two_systems(a, b):
    a.caption = "only the box"
    scene(a, -0.15, 1.9, False)
    tops = bar_chart(a, (0.2, 0.0), {"K": BOX_ETH}, {"K": 0.0}, work=-BOX_ETH, scale=S, w=0.32, gap=0.12, sep=0.6,
                     keys=("K",), heads=("at the start", "at rest"), work_name="W_f",
                     values={("before", "K"): r"35.3\,\mathrm{J}"}, head_drop=0.5)
    a.label(tops[("work", "W")], r"-35.3\,\mathrm{J}", pos="below", gap=14)
    b.caption = "the box and the floor"
    scene(b, -0.15, 1.9, True)
    bar_chart(b, (0.2, 0.0), {"K": BOX_ETH}, {"Eth": BOX_ETH}, scale=S, w=0.32, gap=0.12, sep=0.6,
              keys=("K", "Eth"), heads=("at the start", "at rest"),
              values={("before", "K"): r"35.3\,\mathrm{J}", ("after", "Eth"): r"35.3\,\mathrm{J}"}, head_drop=0.5)
