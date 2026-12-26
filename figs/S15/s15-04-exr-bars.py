"""S15, Chapter 4, fig:cen-exr-bars (exr:cen-match-bars). Three energy bar charts, each with a group at the start and
a group at the end, and bars of K, U_g, U_s and E_th (the thermal energy that the process makes), drawn with
stage_bars of _s15_03b.py to one scale and with no numbers. (a) U_g 4 at the start; K 2.5 and E_th 1.5 at the end:
the child on the rough slide. (b) K 3 at the start; E_th 3 at the end: the book that slides to rest. (c) U_s 3 at the
start; K 3 at the end: the cart fired by the spring. The units are arbitrary. Charts (a) and (b) stand in the top
row and chart (c) in the bottom row.
"""

from _s15_03b import stage_bars

from phb.figlib import figure

KEYS = ("K", "Ug", "Us", "Eth")
SC = 0.22                     # units of the drawing for each unit of energy
CHARTS = {
    "(a)": ((0.65, 1.95), [{"Ug": 4.0}, {"K": 2.5, "Eth": 1.5}]),
    "(b)": ((3.25, 4.55), [{"K": 3.0}, {"Eth": 3.0}]),
    "(c)": ((1.95, 3.25), [{"Us": 3.0}, {"K": 3.0}]),
}
ROWS = {"(a)": 1.75, "(b)": 1.75, "(c)": 0.0}
for _xs, (_s0, _s1) in CHARTS.values():
    assert abs(sum(_s0.values()) - sum(_s1.values())) < 1e-12

ALT = ("Three energy bar charts, marked a, b and c, each with four bars K, U g, U s and E th at the start and four at "
       "the end. Chart a: at the start only U g has a bar, 4 units tall; at the end K has a bar 2.5 units tall and "
       "E th a bar 1.5 units tall. Chart b: at the start only K has a bar, 3 units tall; at the end only E th has a "
       "bar, 3 units tall. Chart c: at the start only U s has a bar, 3 units tall; at the end only K has a bar, 3 "
       "units tall.")


@figure("s15-04-exr-bars", size=(5.2, 3.2), alt=ALT)
def bars(c):
    for name, (xs, stages) in CHARTS.items():
        y0 = ROWS[name]
        stage_bars(c, list(xs), y0, stages, keys=KEYS, scale=SC, w=0.2, gap=0.07, heads=("start", "end"),
                   head_y=y0 - 0.3)
        c.text((xs[0] - 0.6, y0 + 0.95), name, pos="right")
