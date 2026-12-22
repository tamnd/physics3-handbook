"""Q1, Chapter 4, fig:pho-photon-counts. Photon fluxes on a logarithmic scale, from eq:pho-flux: sunlight above the
air on 1 cm^2 (the sum over the ASTM E-490 table of data/Q1/solar-am0), a green laser pointer of 1 mW at 532 nm, the
same behind a filter of 1e-6, the dimmest flash that the eye sees (about 100 photons in 1 ms, Hecht, Shlaer and
Pirenne 1942) and the dark count of a small photomultiplier (a typical value)."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_03 import e490  # noqa: E402
from _q1_04b import C, H  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A horizontal bar chart of the number of photons each second on a logarithmic axis from 1 to 10 to the 18. "
       "Five bars from top to bottom: sunlight above the air on 1 square centimetre, 6.5 times 10 to the 17; a "
       "green laser of 1 milliwatt, 2.7 times 10 to the 15; the same laser behind a filter of 10 to the minus 6, "
       "2.7 times 10 to the 9; the dimmest flash that the eye sees, at the rate during its 1 millisecond, about "
       "10 to the 5; a photomultiplier in the dark, about 100.")


def sun_flux() -> float:
    """The photons of sunlight above the air on 1 cm^2 each second, the trapezoid sum over the table."""
    d = e490()
    s = sum((y1 * l1 + y2 * l2) / 2 * (l2 - l1) for (l1, y1), (l2, y2) in zip(d, d[1:], strict=False))
    return s * 1e-6 / (H * C) * 1e-4


LASER = 1e-3 * 532e-9 / (H * C)
BARS = (("sunlight on 1 cm$^2$", sun_flux(), r"6.5 \times 10^{17}"),
        ("green laser, 1 mW", LASER, r"2.7 \times 10^{15}"),
        ("laser behind a filter of $10^{-6}$", LASER * 1e-6, r"2.7 \times 10^{9}"),
        ("dimmest flash seen", 100 / 1e-3, r"10^{5}"),
        ("photomultiplier in the dark", 100.0, r"10^{2}"))

assert f"{BARS[0][1]:.2e}" == "6.53e+17" and f"{LASER:.2e}" == "2.68e+15"


@figure("q1-04-photon-counts", size=(FULL, 2.0), alt=ALT)
def photon_counts(c):
    g = ph.Frame(c, (0, 18), (0, 5), box=(0, 0, 3.6, 1.9))
    c.path([g(0, 0), g(18, 0) + (0.12, 0)], color="ink", width=style.AXIS, arrow="->")
    for t in range(0, 19, 3):
        c.tick(g(t, 0), (0, 1))
        c.label(g(t, 0), f"10^{{{t}}}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.path([g(0, 0), g(0, 5)], color="ink", width=style.AXIS)
    c.label(g(18, 0) + (0.12, 0), r"\dot{N}\;(\mathrm{s^{-1}})", pos="right", gap=3)
    for k, (name, v, tex) in enumerate(BARS):
        y = 4.5 - k
        x = math.log10(v)
        c.region([g(0, y - 0.3), g(x, y - 0.3), g(x, y + 0.3), g(0, y + 0.3)], color="accent",
                 k=style.REGION_STRONG)
        c.label(g(x, y), tex, pos="right", size="footnotesize")
        c.text(g(0, y), name, pos="left")
