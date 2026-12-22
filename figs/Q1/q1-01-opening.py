"""Q1, Chapter 1, fig:cri-opening. A poker at three temperatures, and the light of a black body at the same three.

The right panel draws the Planck law per unit wavelength (Chapter 3) for 900 K, 1300 K and 1700 K, scaled so that the
peak of the 1700 K curve is 1. The program checks the peaks of Wien's law, the order of the curves at every
wavelength, and that the part of each curve between 380 nm and 750 nm is small (under 1 percent) and largest for
the hottest curve, as the alt text says.
"""

import numpy as np

from _q1_01 import planck_lambda, wl_rgb

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TEMPS = (900.0, 1300.0, 1700.0)
TIPS = ("#9A1B0B", "#E8641A", "#FBE7A1")          # dull red, orange, yellow-white
LAM = np.linspace(300e-9, 4000e-9, 741)
PEAK = max(planck_lambda(x, TEMPS[-1]) for x in LAM)

for t in TEMPS:
    ys = [planck_lambda(x, t) for x in LAM]
    lam_max = LAM[int(np.argmax(ys))]
    assert 300e-9 < lam_max < 4000e-9 and abs(lam_max * t - 2.898e-3) < 0.01e-3
for x in LAM:
    a, b, c = (planck_lambda(x, t) for t in TEMPS)
    assert a < b < c


def part_visible(t: float) -> float:
    xs = np.linspace(100e-9, 100e-6, 400001)
    ys = np.array([planck_lambda(x, t) for x in xs])
    vis = (xs >= 380e-9) & (xs <= 750e-9)
    return float(ys[vis].sum() / ys.sum())


VIS = [part_visible(t) for t in TEMPS]
assert VIS[0] < VIS[1] < VIS[2] < 0.01

ALT = ("Left: an iron poker drawn three times, its tip glowing dull red at 900 K, orange at 1300 K and yellow-"
       "white at 1700 K. Right: three curves of the light that a hot body sends out per unit wavelength, against"
       " the wavelength from 300 to 4000 nm, for the same three temperatures. The visible band from 380 to 750 "
       "nm is coloured by wavelength. Each curve rises to a peak in the infrared and falls again. The hotter "
       "curves are higher everywhere and peak at shorter wavelengths. Only a small part of each curve lies in "
       "the visible band, and that part is largest for the hottest curve.")


@figure("q1-01-opening", size=(FULL, 2.3), panels=2, ratios=(1, 2), share=False, alt=ALT)
def opening(a, b):
    for i, (t, tip) in enumerate(zip(TEMPS, TIPS)):
        y = 1.6 - 0.75 * i
        a.polygon([(0, y - 0.07), (1.6, y - 0.07), (1.6, y + 0.07), (0, y + 0.07)], fill="#6B7280", color="ink",
                  width=style.CTRL)
        a.polygon([(1.6, y - 0.07), (2.2, y - 0.07), (2.35, y), (2.2, y + 0.07), (1.6, y + 0.07)], fill=tip,
                  color="ink", width=style.CTRL)
        a.circle((-0.12, y), 0.12, color="ink", width=style.CTRL)
        a.label((1.2, y - 0.07), rf"{t:.0f}\ \mathrm{{K}}", pos="below", size="footnotesize")

    f = ph.Frame(b, (300, 4000), (0, 1.1), box=(0, 0, 4.2, 2.0))
    for lo in range(380, 750, 5):
        b.polygon([f(lo, 0), f(lo + 5, 0), f(lo + 5, 1.1), f(lo, 1.1)], fill=wl_rgb(lo + 2.5), color=wl_rgb(lo + 2.5), width=0.1)
    f.axes(r"\lambda", r"\text{radiance}", "nm", "", xticks=[300, 1000, 2000, 3000, 4000], yticks=[0, 0.5, 1])
    for t, col in zip(TEMPS, ("series5", "series2", "series1")):
        f.curve((list(LAM * 1e9), [planck_lambda(x, t) / PEAK for x in LAM]), color=col, label=rf"{t:.0f}\ \mathrm{{K}}",
                at=0.62, pos="above right")
    b.text(f(760, 1.03), "visible", pos="right", size="footnotesize")
