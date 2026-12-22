"""Q1, Chapter 5, fig:xry-opening. The idea of the four spectra of Compton (1923), a scheme and not his data: the mean
K-alpha line of molybdenum, 71.07 pm, and the rays scattered at 45, 90 and 135 degrees, with a peak at the same
wavelength and a second peak at the shifted wavelength of eq:cmp-shift, 71.78, 73.50 and 75.22 pm. The widths and the
heights of the peaks are chosen for the picture."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_05 import HC, compton, k_alpha, xaxis  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("Four panels, one above the other, with the same horizontal axis, the wavelength from 69 to 77 picometres. "
       "The top panel, labelled primary, has one narrow peak at 71.1 picometres. The panels below are labelled 45 "
       "degrees, 90 degrees and 135 degrees. Each has a peak at 71.1 picometres, marked by a dotted vertical line "
       "through all four panels, and a second peak to its right: at 71.8 picometres for 45 degrees, at 73.5 for 90 "
       "degrees and at 75.2 for 135 degrees. The second peak moves farther to the right from panel to panel, and it "
       "is taller than the first in the lower panels.")

L0 = HC * 1000 / k_alpha("Mo")
# the angle, the height of the unshifted peak and the height of the shifted peak, chosen for the picture
PANELS = ((None, 1.0, 0.0), (45, 0.75, 0.6), (90, 0.45, 0.8), (135, 0.35, 0.85))
SHIFTED = [compton(L0, a) for a, _, _ in PANELS[1:]]
assert f"{L0:.2f}" == "71.07" and [f"{x:.1f}" for x in SHIFTED] == ["71.8", "73.5", "75.2"]
H, STEP = 0.62, 0.8       # the height of a panel and the step between panels, in the units of the drawing


def peak(x: float, x0: float, w: float) -> float:
    return math.exp(-0.5 * ((x - x0) / w) ** 2)


@figure("q1-05-opening", size=(FULL, 3.0), alt=ALT)
def opening(c):
    for i, (ang, h0, h1) in enumerate(PANELS):
        y0 = -i * STEP
        g = ph.Frame(c, (69, 77), (0, 1), box=(0, y0, 7.0, y0 + H))
        x1 = compton(L0, ang) if ang else L0

        def f(x, h0=h0, h1=h1, x1=x1):
            return h0 * peak(x, L0, 0.12) + h1 * peak(x, x1, 0.22)

        g.curve(f, 69, 77, color="accent", n=400)
        if i < 3:
            c.segment(g(69, 0), g(77, 0), color="ink", width=style.AXIS)
        else:
            xaxis(c, g, range(69, 78), r"\lambda", "pm")
        c.text(g(69, 0.75), "primary" if ang is None else rf"${ang}^\circ$", pos="right")
    c.segment((7.0 * (L0 - 69) / 8, -3 * STEP), (7.0 * (L0 - 69) / 8, H + 0.05), color="ink", width=style.CTRL,
              dash="dotted")
