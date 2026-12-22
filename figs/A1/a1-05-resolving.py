"""A1, Chapter 5, fig:spc-resolving. The two yellow lines of mercury, 576.961 nm and 579.067 nm in air (data/Q1/
nist-hg-lines, kramida2026), in the first order of a grating with N lit lines, for N = 100, 275 and 1200. Each line
gives the pattern of many slits of M2 (eq:itf-many-intensity), I/I_peak = [sin(N phi/2) / (N sin(phi/2))]^2 with the
phase step phi = 2 pi d sin(theta) / lambda; the two lines are taken as equal. The horizontal axis is x = d sin(theta),
the wavelength that eq:spc-grating gives in the first order at the angle theta, so phi = 2 pi x / lambda.

The program checks the caption: one peak for N = 100, two peaks with a dip between them for N = 275 and N = 1200, and
the resolving power lambda / delta lambda = 274 that the text needs.
"""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

L1, L2 = 576.961, 579.067                   # nm, the yellow pair of mercury in air
NS = (100, 275, 1200)
XR = (572.0, 584.0)


def single(x: float, lam: float, n: int) -> float:
    """The pattern of one line of wavelength lam with n lit lines, at x = d sin(theta), with its peak 1."""
    half = math.pi * x / lam                # phi / 2
    den = n * math.sin(half)
    return 1.0 if abs(den) < 1e-12 else (math.sin(n * half) / den) ** 2


def both(x: float, n: int) -> float:
    return single(x, L1, n) + single(x, L2, n)


def peaks(n: int) -> int:
    xs = [XR[0] + i * (XR[1] - XR[0]) / 6000 for i in range(6001)]
    ys = [both(x, n) for x in xs]
    return sum(1 for i in range(1, 6000) if ys[i] > ys[i - 1] and ys[i] > ys[i + 1] and ys[i] > 0.5)


assert round(0.5 * (L1 + L2) / (L2 - L1)) == 274
assert [peaks(n) for n in NS] == [1, 2, 2]

ALT = ("Three graphs, one above the other, of the light of a grating against the wavelength from 572 to 584 "
       "nanometres, for the two yellow lines of mercury at 577.0 and 579.1 nanometres. Thin grey curves show each "
       "line on its own and a thick curve their sum. With N equal to 100 the two lines merge into one broad hump. "
       "With N equal to 275 the sum has two peaks with a shallow dip between them. With N equal to 1200 the two "
       "peaks are narrow and stand clear apart.")


@figure("a1-05-resolving", size=(4.25, 3.3), aspect="auto", alt=ALT)
def resolving(c):
    for i, n in enumerate(reversed(NS)):
        y0 = 1.55 * i
        f = ph.Frame(c, XR, (0.0, 2.2), box=(0, y0, 7.6, y0 + 1.15))
        last = i == 0
        f.axes(r"\lambda" if last else "", "", "nm" if last else "", "", xticks=[574, 576, 578, 580, 582],
               yticks=[], xticklabels=None if last else [""] * 5)
        for lam in (L1, L2):
            f.curve(lambda x, lam=lam: single(x, lam, n), XR[0], XR[1], color="muted", width=0.5, n=1500)
        f.curve(lambda x: both(x, n), XR[0], XR[1], color="accent", n=1500)
        c.label(f(XR[0] + 0.3, 2.0), rf"N = {n}", pos="right", size="footnotesize")
