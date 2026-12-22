"""Q1, Chapter 3, fig:bbr-misc-band. Planck's spectrum B_lambda over its peak value against lambda/lambda_max, the
same curve for every temperature. A quarter of the exitance lies at wavelengths below the peak and three quarters
above it; the band within 10 percent of the peak holds 13 percent.
"""

import math

from _q1_03 import B_WIEN, C2

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

XM = C2 / B_WIEN               # 4.965


def shape(u: float) -> float:
    return u ** -5 * math.expm1(XM) / math.expm1(XM / u) if u > 0.05 else 0.0


def frac_below(x0: float) -> float:
    """The fraction of the exitance at x = c2/(lambda T) above x0, that is at wavelengths below c2/(x0 T)."""
    return 15 / math.pi ** 4 * sum(math.exp(-n * x0) * (x0 ** 3 / n + 3 * x0 ** 2 / n ** 2 + 6 * x0 / n ** 3
                                                        + 6 / n ** 4) for n in range(1, 80))


assert [f"{shape(u):.2f}" for u in (2, 3, 5)] == ["0.41", "0.14", "0.03"]
assert f"{frac_below(XM):.3f}" == "0.250" and f"{frac_below(XM / 1.1) - frac_below(XM / 0.9):.3f}" == "0.130"

ALT = ("A plot of the spectrum over its peak value, from 0 to 1, against the wavelength over the peak "
       "wavelength, from 0 to 5. One curve rises from 0 near 0.3 to 1 at 1 and falls slowly, to 0.41 at 2, 0.14 "
       "at 3 and 0.03 at 5. The area under the curve left of 1 is shaded light and labelled 25 percent; the area "
       "right of 1 is labelled 75 percent. A darker band from 0.9 to 1.1 has a leader line to the words 13 "
       "percent within 10 percent of the peak.")


@figure("q1-03-misc-band", size=(FULL, 2.4), alt=ALT)
def misc_band(c):
    g = ph.Frame(c, (0, 5), (0, 1.15), box=(0, 0, 8.0, 3.2))
    g.axes(r"\lambda/\lambda_\mathrm{max}", r"B_\lambda/B_\mathrm{max}", "", "", xticks=[0, 1, 2, 3, 4, 5],
           yticks=[0, 0.5, 1])
    us = [0.15 + k * 0.85 / 60 for k in range(61)]
    c.region([g(0.15, 0)] + [g(u, shape(u)) for u in us] + [g(1, 0)], color="series3", k=0.85)
    ub = [0.9 + k * 0.2 / 20 for k in range(21)]
    c.region([g(0.9, 0)] + [g(u, shape(u)) for u in ub] + [g(1.1, 0)], color="series1", k=0.6)
    g.curve(shape, 0.15, 5, color="ink", width=style.VECTOR)
    c.label(g(0.7, 0.15), r"25\,\%", pos="center", size="footnotesize")
    c.label(g(1.6, 0.3), r"75\,\%", pos="center", size="footnotesize")
    c.segment(g(1.0, 1.02), g(1.3, 1.08), color="muted", width=style.CTRL)
    c.text(g(1.3, 1.08), "13 percent within 10 percent of the peak", pos="right", size="footnotesize")
