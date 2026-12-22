"""A1, Chapter 5, fig:spc-mis-line-depth. The sodium D lines in the spectrum of the Sun at the full step of the atlas:
the residual flux F/F_c against the wavelength in air from 588.7 to 589.9 nm.

The data are the window "Na D" of the Kitt Peak flux atlas of the Sun seen as a star (Kurucz 2005,
data/A1/solar-spectrum, windows.csv, steps of 0.0005 nm). The program finds the cores of D2 and D1, the lowest points
near 588.995 and 589.592 nm, and checks them: 0.045 at 588.995 nm and 0.053 at 589.5925 nm. Even at their cores the
lines keep about a twentieth of the light of the continuum. The atlas gives no uncertainty for each point; the curve
is drawn through the points of the file.
"""

import _a1_05 as k
from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

WL, FL = k.window_c("Na D")
D2 = min(((x, y) for x, y in zip(WL, FL) if x < 589.3), key=lambda p: p[1])
D1 = min(((x, y) for x, y in zip(WL, FL) if x > 589.3), key=lambda p: p[1])
assert (round(D2[0], 3), round(D2[1], 3)) == (588.995, 0.045)
assert (round(D1[0], 4), round(D1[1], 3)) == (589.5925, 0.053)
X0, X1 = 588.7, 589.9

ALT = ("A graph of the flux divided by the continuum, from 0 to 1, against the wavelength from 588.7 to 589.9 nm. "
       "The curve stays near 1 except for two deep, narrow dips, the D2 line at 588.995 nm and the D1 line at "
       "589.59 nm, and a few small dips. The bottoms of the two dips are marked: 0.045 and 0.053. Neither dip "
       "reaches zero.")


@figure("a1-05-mis-line-depth", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def mis_line_depth(c):
    ph.plot_frame(c, X0, X1, 0.0, 1.1, x=r"\lambda", xunit="nm", y=r"F/F_\mathrm{c}",
                  xticks=[588.8, 589.0, 589.2, 589.4, 589.6, 589.8],
                  xticklabels=["588.8", "589.0", "589.2", "589.4", "589.6", "589.8"], yticks=[0, 0.25, 0.5, 0.75, 1])
    f = ph.Frame(c, (X0, X1), (0.0, 1.1))
    f.curve((WL, FL), color="accent", width=0.8)
    for (x, y), name in ((D2, "D2"), (D1, "D1")):
        c.point(f(x, y), color="ink", r=1.6)
        c.label(f(x, y), f"{y:.3f}", pos="right", gap=4, size="footnotesize")
        c.text(f(x, 1.0), name, pos="above", gap=3)
