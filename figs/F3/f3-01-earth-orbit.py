"""F3, Chapter 1, fig:vec-earth-orbit. The orbit of the Earth in 2025 and h = r x v (ex:vec-earth-orbit).

The data are data/F3/horizons-earth: 366 days, from 2025 January 1 to 2026 January 1. (a) The orbit in the ecliptic
in units of 10^8 km, with r from the Sun and v (0.025 units per km/s) on January 1, April 1, July 1 and October 1;
h = r x v points out of the page each day (h_z > 0, and h_x, h_y < 1e-4 h, asserted). (b) r, v and h, each divided
by its mean, against the day of the year. r and v change by 3.4 percent ((max - min)/min), h by less than 2 parts in
10^5, between 4.45508e9 and 4.45516e9 km^2/s (asserted, as the text says). The three keep the series colours 1, 2 and
3 in both panels.
"""

import numpy as np
from _f3_01 import earth, out_of_page

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DATES, RK, VK = earth()
H = np.cross(RK, VK)
r, v, h = (np.linalg.norm(x, axis=1) for x in (RK, VK, H))
assert len(DATES) == 366 and DATES[0] == "2025-Jan-01" and DATES[-1] == "2026-Jan-01"
assert np.all(H[:, 2] > 0) and np.max(np.abs(H[:, :2]).max(axis=1) / h) < 1e-4
for x in (r, v):
    assert round(100 * (x.max() - x.min()) / x.min(), 1) == 3.4
assert (h.max() - h.min()) / h.min() < 2e-5
assert round(h.min() / 1e9, 5) == 4.45508 and round(h.max() / 1e9, 5) == 4.45516
assert abs(H[0, 2] - 4.45516e9) < 5e3
assert DATES[int(np.argmin(r))] == "2025-Jan-03" and DATES[int(np.argmax(r))] == "2025-Jul-05"

DAYS = ((0, "1 Jan", "above left"), (90, "1 Apr", "left"), (181, "1 Jul", "below right"),
        (273, "1 Oct", "right"))
assert [DATES[k] for k, _, _ in DAYS] == ["2025-Jan-01", "2025-Apr-01", "2025-Jul-01", "2025-Oct-01"]
KM = 1e8                                        # the unit of panel (a)
VSCALE = 0.025                                  # units of (a) per km/s

ALT = ("(a) The orbit of the Earth round the Sun, a closed curve that is nearly a circle, seen from the north of the "
       "ecliptic, with the Sun as a dot near its centre. On four days, 1 January, 1 April, 1 July and 1 October, an "
       "arrow r goes from the Sun to the Earth and a shorter arrow v goes from the Earth along the orbit, "
       "counterclockwise. A small circle with a dot beside each Earth marks h, out of the page. (b) A graph against "
       "the day of the year from 0 to 365, with three curves divided by their means. The distance r dips to its "
       "lowest in early January and rises to its highest in early July; the speed v does the opposite. Both stay "
       "within about 2 percent of 1. The length h is a flat line at 1.")


@figure("f3-01-earth-orbit", size=(FULL, 2.6), panels=2, ratios=(1, 1.35), share=False, alt=ALT)
def orbit(a, b):
    xy = RK[:, :2] / KM
    a.path(xy, color="ink", width=style.CONSTR, closed=True)
    a.point((0, 0), r=2.6)
    a.text((0, 0), "Sun", pos="below", size="footnotesize")
    for k, (k_day, name, pos) in enumerate(DAYS):
        p = xy[k_day]
        a.arrow((0, 0), p, color="series1", width=style.VECTOR, label="\\mathbf{r}" if k == 0 else None, at=0.5,
                pos="right")
        a.arrow(p, p + VSCALE * VK[k_day, :2], color="series2", width=style.CURVE,
                label="\\mathbf{v}" if k == 0 else None, pos="above")
        a.point(p, r=2.0)
        out_of_page(a, p - 0.2 * p / np.hypot(*p), r=0.07, color="series3")
        a.text(p + 0.16 * p / np.hypot(*p), name, pos=pos, size="footnotesize")
    p0 = xy[0]
    a.label(p0 - 0.2 * p0 / np.hypot(*p0), "\\mathbf{h}", pos="left", color="series3", gap=4)
    a.caption = "the orbit"

    day = np.arange(len(DATES), dtype=float)
    f = ph.Frame(b, (0, 365), (0.975, 1.025), box=(0, 0, 4.2, 2.5))
    f.axes("t", "", "d", xticks=[0, 100, 200, 300], yticks=[0.98, 0.99, 1.0, 1.01, 1.02], over=0.3)
    f.curve((day, r / r.mean()), color="series1", width=style.CURVE)
    f.curve((day, v / v.mean()), color="series2", width=style.CURVE, dash="dashed")
    f.curve((day, h / h.mean()), color="series3", width=style.CURVE)
    b.label(f(185, r[185] / r.mean()), "r/\\bar{r}", pos="above", color="series1", gap=2)
    b.label(f(185, v[185] / v.mean()), "v/\\bar{v}", pos="below", color="series2", gap=2)
    b.label(f(335, 1.0), "h/\\bar{h}", pos="above", color="series3", gap=2)
    b.caption = "divided by the mean"
