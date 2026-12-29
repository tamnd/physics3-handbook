"""E2, Chapter 7, fig:nse-nyquist. Nyquist's argument [nyquist1928]. (a) Two resistors of the same R at the same T
joined at both ends: each sends the noise power k_B T Delta f into the other. (b) The noise source of the left
resistor, of mean square 4 k_B T R Delta f, drives the current v/(2R) through both, and puts v^2/(4R) = k_B T
Delta f into the right one.
"""

from _e2_07 import noise_source

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two circuits. In the first, two resistors, each marked R and T, stand side by side and are joined by a wire "
       "at the top and a wire at the bottom. Two arrows along the top wire point opposite ways, each marked k B T "
       "delta f. In the second, the left resistor is drawn as a source of noise v in series with a resistor R, "
       "joined in a loop to the right resistor R. An arrow beside the top wire gives the current v over 2 R, and the "
       "right resistor is marked with the power v squared over 4 R.")


@figure("e2-07-nyquist", size=(FULL, 1.8), panels=2, alt=ALT)
def nyquist(a, b):
    xl, xr, yt, yb = 0.0, 1.6, 1.3, 0.0
    ph.resistor(a, (xl, yt), (xl, yb), r"R,\ T", size=0.6, side=1)
    ph.resistor(a, (xr, yt), (xr, yb), r"R,\ T", size=0.6, side=-1)
    ph.wire(a, [(xl, yt), (xr, yt)])
    ph.wire(a, [(xl, yb), (xr, yb)])
    a.arrow((0.35, yt + 0.12), (1.25, yt + 0.12), width=style.VECTOR, color="accent")
    a.arrow((1.25, yt - 0.12), (0.35, yt - 0.12), width=style.VECTOR, color="accent")
    a.label((0.8, yt + 0.12), r"k_\mathrm{B}T\,\Delta f", pos="above", size="footnotesize", color="accent")
    a.label((0.8, yt - 0.12), r"k_\mathrm{B}T\,\Delta f", pos="below", size="footnotesize", color="accent")
    a.caption = "two resistors in balance"
    ph.resistor(b, (xl, yt), (xl, 0.7), "R", size=0.45, side=1)
    noise_source(b, (xl, yb), (xl, 0.7), "v", r=0.2, side=-1)
    ph.resistor(b, (xr, yt), (xr, yb), "R", size=0.6, side=-1)
    ph.wire(b, [(xl, yt), (xr, yt)])
    ph.wire(b, [(xl, yb), (xr, yb)])
    ph.current(b, (xl, yt), (xr, yt), r"v/2R", side=1)
    b.label((xr + 0.25, 0.3), r"\frac{v^2}{4R}", pos="right", size="footnotesize", color="accent")
    b.caption = "the power into one of them"
