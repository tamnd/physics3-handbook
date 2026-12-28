"""M3, Chapter 1, fig:cns-lab-readings. The simulated readings of lab:cns-pulley-block, not a measurement: the
reading of the luggage scale (as a mass) against the number of strands n, lifting (up) and lowering (down), with
their mean and the ideal m/n for m = 1.55 kg. The readings come from @eq:cns-block-pull with eta = 0.95, rounded to
the 10 g of the scale, as the table of the lab gives them."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

M, ETA = 1.55, 0.95
NS = (1, 2, 4)
UP = (1.63, 0.84, 0.44)
DOWN = (1.47, 0.72, 0.34)
for n, u, d in zip(NS, UP, DOWN):
    assert abs(M / sum(ETA ** j for j in range(1, n + 1)) - u) < 0.005
    assert abs(M / sum(ETA ** -j for j in range(1, n + 1)) - d) < 0.005

ALT = ("A graph of the reading of the scale in kilograms, from 0 to 1.8, against the number of strands, from 0 to 5. "
       "A curve m over n falls from 1.55 at one strand to 0.39 at four. At 1, 2 and 4 strands there are three "
       "points each: a filled point up, above the curve, a hollow point down, below it, and a black point, the "
       "mean, on the curve. The gap between up and down shrinks from 0.16 at one strand to 0.10 at four. "
       "A small legend at the upper right names the three kinds of point.")


@figure("m3-01-lab-readings", size=(0.75 * FULL, 2.4), alt=ALT)
def readings(c):
    f = ph.Frame(c, (0, 5), (0, 1.8), box=(0, 0, 3.2, 2.0))
    f.axes("n", "F/g", yunit="kg", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 0.3, 0.6, 0.9, 1.2, 1.5, 1.8])
    f.curve(lambda n: M / n, 0.85, 4.8, color="ink", width=style.VECTOR)
    c.label(f(4.8, M / 4.8), "m/n", pos="above", gap=3)
    for n, u, d in zip(NS, UP, DOWN):
        f.point(n, u, color="accent", r=2.4)
        f.point(n, d, color="accent", r=2.4, hollow=True)
        f.point(n, (u + d) / 2, color="ink", r=1.8)
    # A small legend in the empty upper right, so that no word meets the y axis or its numbers.
    legend = ((1.65, "up", {"color": "accent", "r": 2.4}),
              (1.45, "down", {"color": "accent", "r": 2.4, "hollow": True}),
              (1.25, "mean", {"color": "ink", "r": 1.8}))
    for y, name, kw in legend:
        f.point(3.4, y, **kw)
        c.text(f(3.4, y), name, pos="right", gap=4)
