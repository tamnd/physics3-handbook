"""Q1, Chapter 5, fig:xry-shift-angle. The Compton shift lambda_C (1 - cos theta) against the scattering angle, with
dots at the three angles of Compton (1923), 45, 90 and 135 degrees."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_05 import COMPTON  # noqa: E402

from phb.figlib import WIDE, figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A plot of the shift of the wavelength in picometres, from 0 to 5, against the scattering angle theta from 0 "
       "to 180 degrees. A curve shaped like an S rises from 0 at 0 degrees through 2.43 at 90 degrees to 4.85 at 180 "
       "degrees. Three dots on the curve at 45, 90 and 135 degrees are labelled 0.71, 2.43 and 4.14.")


def shift(deg: float) -> float:
    return COMPTON * (1 - math.cos(math.radians(deg)))


DOTS = [(45, "0.71", "above left"), (90, "2.43", "above left"), (135, "4.14", "below right")]
assert [f"{shift(d):.2f}" for d, _, _ in DOTS] == [t for _, t, _ in DOTS] and f"{shift(180):.2f}" == "4.85"


@figure("q1-05-shift-angle", size=(WIDE, 2.5), alt=ALT)
def shift_angle(c):
    g = ph.Frame(c, (0, 180), (0, 5), box=(0, 0, 5.4, 3.0))
    g.axes(r"\theta\;(^\circ)", r"\lambda' - \lambda", "", "pm", xticks=[0, 45, 90, 135, 180],
           yticks=[0, 1, 2, 3, 4, 5])
    g.curve(shift, 0, 180, color="accent")
    for d, t, pos in DOTS:
        g.point(d, shift(d), color="ink", r=2.0)
        c.label(g(d, shift(d)), t, pos=pos, gap=3)
