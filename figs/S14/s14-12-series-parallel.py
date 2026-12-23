"""S14, Chapter 12, fig:spr-series-parallel (02-spr-two-springs, ex:spr-two), the still of the moving figure
spr-series-parallel. Springs of 200 N/m (TW_K of _s14_12a.py), each of natural length 0.10 m (a drawing choice), under
the same load of 10 N, drawn to scale (S inches for each metre). (a) One spring: extension 0.050 m. (b) Two in series:
0.100 m. (c) Two in parallel, joined by a light bar: 0.025 m. A dashed line marks the bottom of each set with no load,
and a dimension arrow gives each extension.
"""

from _s14_12a import PAR_X, SER_X, SER_X1, TW_F, TW_K

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (TW_K, TW_F) == (200.0, 10.0)

ALT = ("Three panels, each with springs that hang from a beam and a block marked 10 N under them. A dashed line marks "
       "the bottom of the springs with no load, and a dimension arrow from it down to the new bottom gives the "
       "extension. (a) One spring, extension 0.050 m. (b) Two springs, one hanging below the other; the extension "
       "is 0.100 m, the longest. (c) Two springs side by side, joined at the bottom by a bar with the block under its "
       "middle; the extension is 0.025 m, the shortest.")

S = 6.0                  # inches of drawing for each metre
N0 = 0.10                # m, the natural length of each spring in the drawing
TOP = 2.15


def load(c, p, w=0.34, h=0.2):
    """The load of 10 N: a short cord from p down to a block. Gives back nothing."""
    x, y = p
    c.path([(x, y), (x, y - 0.08)], color="ink", width=style.CTRL)
    ph.block(c, (x, y - 0.08 - h / 2), w, h)
    c.label((x, y - 0.08 - h / 2), r"10\,\mathrm{N}", pos="center")


def ext(c, x, y0, y1, text):
    """The dashed line of the bottom with no load at y0, and the dimension arrow down to y1 at x."""
    c.path([(x - 0.12, y0), (x + 0.2, y0)], color="muted", dash="dashed")
    ph.dimension(c, (x, y1), (x, y0), label=None)
    c.label((x + 0.05, 0.5 * (y0 + y1)), text, pos="right", gap=3)


@figure("s14-12-series-parallel", size=(5.25, 2.6), panels=3, share=True, alt=ALT)
def series_parallel(a, b, cc):
    a.caption = "one spring"
    ph.ceiling(a, -0.3, 0.3, TOP)
    bot = TOP - (N0 + TW_F / TW_K) * S
    ph.spring(a, (0.0, TOP), (0.0, bot), coils=7, width=0.15, lead=0.05)
    load(a, (0.0, bot))
    ext(a, 0.32, TOP - N0 * S, bot, r"0.050\,\mathrm{m}")
    a.view(-0.5, 1.2, 0.0, 2.3)

    b.caption = "in series"
    ph.ceiling(b, -0.3, 0.3, TOP)
    mid = TOP - (N0 + SER_X1) * S
    bot = TOP - (2 * N0 + SER_X) * S
    ph.spring(b, (0.0, TOP), (0.0, mid), coils=7, width=0.15, lead=0.05)
    b.point((0.0, mid), r=1.4)
    ph.spring(b, (0.0, mid), (0.0, bot), coils=7, width=0.15, lead=0.05)
    load(b, (0.0, bot))
    ext(b, 0.32, TOP - 2 * N0 * S, bot, r"0.100\,\mathrm{m}")
    b.view(-0.5, 1.2, 0.0, 2.3)

    cc.caption = "in parallel"
    ph.ceiling(cc, -0.4, 0.4, TOP)
    bot = TOP - (N0 + PAR_X) * S
    for x in (-0.2, 0.2):
        ph.spring(cc, (x, TOP), (x, bot), coils=7, width=0.15, lead=0.05)
    cc.path([(-0.3, bot), (0.3, bot), (0.3, bot - 0.04), (-0.3, bot - 0.04)], color="ink", width=style.CTRL,
            closed=True, fill="muted!50")
    load(cc, (0.0, bot - 0.04))
    ext(cc, 0.42, TOP - N0 * S, bot, r"0.025\,\mathrm{m}")
    cc.view(-0.5, 1.2, 0.0, 2.3)
