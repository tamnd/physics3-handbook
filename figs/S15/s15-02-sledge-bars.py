"""S15, Chapter 2, fig:wrk-sledge-bars (ex:wrk-sledge, ex:wrk-net-sledge). The works of the four forces on the sledge
over 50 m as bars, and their sum: tension +5196.15 J, friction -926.25 J, weight 0, normal force 0, net work
+4269.90 J (SL_W and SL_WSUM of _s15_02a.py). One centimetre of the drawing is 1000 J.
"""

from _s15_02a import SL_W, SL_WSUM

from phb.figlib import figure
from phb.figlib import physics as ph


VALS = (SL_W["tension"], SL_W["friction"], SL_W["weight"], SL_W["normal"], SL_WSUM)
TEXT = (r"+5196\,\mathrm{J}", r"-926\,\mathrm{J}", r"0", r"0", r"+4270\,\mathrm{J}")
NAMES = ("tension", "friction", "weight", "normal force", "net work")
assert [f"{v:+.0f}" for v in VALS] == ["+5196", "-926", "+0", "+0", "+4270"]
assert abs(sum(VALS[:4]) - VALS[4]) < 1e-9

ALT = ("A bar chart of five works in joules along a level base line. The bar of the tension rises to +5196 J. The bar "
       "of friction hangs below the line to -926 J. The weight and the normal force have no bar, and each is marked 0. "
       "The last bar, the net work, rises to +4270 J, in a second colour.")

S, W, GAP = 0.001, 1.1, 1.0


@figure("s15-02-sledge-bars", size=(4.6, 2.8), alt=ALT)
def sledge_bars(c):
    cols = ["series1"] * 4 + ["series2"]
    ph.energy_bars(c, (0, 0), VALS, colors=cols, scale=S, w=W, gap=GAP)
    for i, (v, t, n) in enumerate(zip(VALS, TEXT, NAMES, strict=True)):
        x = i * (W + GAP) + W / 2
        if v > 1e-9:
            c.label((x, S * v), t, pos="above", gap=2)
        elif v < -1e-9:
            c.label((x, S * v), t, pos="below", gap=2)
        else:
            c.label((x, 0), t, pos="above", gap=2)
        c.text((x, -1.65 - 0.6 * (i % 2)), n, pos="below")
