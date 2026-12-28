"""M3, Chapter 6, fig:sml-fork. The fork of the turning hoop. (a) omega^2/Omega_c^2 of each balance against
Omega/Omega_c: the bottom 1 - x^2, the tilted balances x^2 - 1/x^2 (only above 1), the top -(1 + x^2); solid where
stable, dashed where unstable. At x = 1 the slopes are -2 and 4. The dots mark ex:sml-hoop-runaway at x = 1.5: -1.25,
1.806 and -3.25. (b) The period of swings at Omega = Omega_c on a hoop of 0.12 m against the amplitude A from 0.1 to
1.0 rad: the full motion (11.61 s at 0.1 rad, 5.82 s at 0.2 rad, 1.28 s at 1.0 rad) and eq:sml-quartic
10.49/(A Omega_c) (dashed, 11.60, 5.80 and 1.16 s), far above the 0.695 s of a hoop at rest."""

import numpy as np

import _m3_06b as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

AS = np.geomspace(0.1, 1.0, 31)
TS = np.array([k.fork_period(x) for x in AS])
assert round(TS[0], 2) == 11.61 and round(TS[-1], 2) == 1.28
X = 1.5
DOTS = (1 - X * X, X * X - 1 / X**2, -(1 + X * X))
assert (round(DOTS[0], 2), round(DOTS[1], 3), round(DOTS[2], 2)) == (-1.25, 1.806, -3.25)
ALT = ("Two graphs. (a) The square of the angular frequency over Omega c squared against Omega over Omega c, from 0 "
       "to 2. The curve of the bottom starts at 1, falls to 0 at 1, solid, and goes on falling, dashed. The curve "
       "of the tilted balances starts at 0 at 1 and rises twice as steeply, solid. The curve of the top runs from "
       "minus 1 down to minus 5, dashed. Dots mark the three curves at 1.5. (b) The period in seconds against the "
       "amplitude in radians from 0.1 to 1. A solid curve falls from about 11.6 seconds to 1.3 seconds, with a "
       "dashed curve one over the amplitude just under it, far above a flat dotted line at 0.695 seconds.")


@figure("m3-06-fork", size=(FULL, 2.4), panels=2, share=False, ratios=(1.0, 1.0), alt=ALT)
def fork(a, b):
    f = ph.Frame(a, (0, 2.1), (-5.3, 4.2), box=(0, 0, 2.6, 2.1))
    f.axes(r"\Omega/\Omega_\mathrm{c}", r"\omega^2/\Omega_\mathrm{c}^2", xticks=[0, 0.5, 1, 1.5, 2],
           yticks=[-4, -2, 0, 2, 4], xat=-5.3)
    f.curve(lambda x: 0 * x, 0, 2.1, color="muted", width=style.CTRL)
    f.curve(lambda x: 1 - x * x, 0, 1, color="series1", width=style.CURVE)
    f.curve(lambda x: 1 - x * x, 1, 2, color="series1", width=style.CURVE, dash="dashed")
    f.curve(lambda x: x * x - 1 / (x * x), 1, 2, color="series2", width=style.CURVE)
    f.curve(lambda x: -(1 + x * x), 0, 2, color="ink", width=style.CURVE, dash="dashed")
    for y, col in zip(DOTS, ("series1", "series2", "ink")):
        f.point(X, y, color=col, r=2.2)
    a.text(f(0.3, 1.0), "bottom", pos="above", color="series1", gap=3)
    a.text(f(2.0, 4 - 0.25), "tilted", pos="left", color="series2", gap=5)
    a.text(f(0.4, -1.16), "top", pos="below", color="ink", gap=3)
    a.caption = "the values of the frequency squared"
    g = ph.Frame(b, (0, 1.05), (0, 12.5), box=(0, 0, 2.6, 2.1))
    g.axes("A", "T", "rad", "s", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[0, 4, 8, 12])
    g.curve((AS, TS), color="series1", width=style.CURVE)
    g.curve(lambda x: k.QUARTIC / (x * k.WC), 0.1, 1.0, color="series2", width=style.CURVE, dash="dashed")
    t0 = 2 * np.pi / k.WC
    g.curve(lambda x: t0 + 0 * x, 0, 1.0, color="muted", width=style.CTRL, dash="dotted")
    b.label(g(0.03, t0), rf"{t0:.3f}\,\mathrm{{s}}", pos="above right", gap=2)
    b.label(g(0.3, k.QUARTIC / (0.3 * k.WC)), r"10.49/(A\Omega_\mathrm{c})", pos="above right",
            color="series2", gap=4)
    b.caption = "the period at the fork"
