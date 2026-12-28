"""E3, Chapter 9, fig:fpi-filter. An interference filter for lambda_0 = 532 nm: 23 lossless films of titanium dioxide
(H, 2.35) and silica (L, 1.46) on glass (1.52), (HL)^5 H, a spacer LL, H (LH)^5 from the air side (filter_layers of
_e3_09b, the same stack as calc2.py and calc3.py of the writer).

(a) The design, to scale in depth: H films 532 / (4 x 2.35) = 56.6 nm, L films 91.1 nm and the spacer 182.2 nm, half
a wave in silica; the whole filter is 1.77 um thick (asserted). Two mirrors of eleven films each, braced, with the
spacer (tinted) between them; glass below, air above, the light coming down.

(b) The transmission T from 420 to 680 nm along the normal, on a grid of 0.05 nm with a grid of 0.0005 nm from 531
to 533 nm, so that the narrow peak reaches its true height. The shaded band is the stop band of the mirrors,
eq:fpi-stop-band for 532 nm, from 532 / 1.15 = 463 to 532 / 0.85 = 626 nm. Inside it T is below 0.05 except at the
peak (asserted); outside it the side lobes pass up to 0.99.

(c) The peak drawn wider, 527 to 535 nm: along the normal it reaches 0.957 at 532.00 nm and is 0.74 nm wide at
half height (asserted). Dashed: the same filter tilted by 10 degrees in air, for unpolarized light, the mean of s and
p. The peaks of s and p both lie at 529.11 nm (asserted), so the mean has its peak there too, 0.957 high (asserted),
a move of 2.9 nm.
"""

import numpy as np

from _e3_09b import N_H, N_L, N_S, W, filter_layers, stack, unpolarized
from phb.figlib import figure, style
from phb.figlib import physics as ph

L0 = 532.0
LAY = filter_layers()
DH, DL = L0 / (4 * N_H), L0 / (4 * N_L)
THICK = 12 * DH + 10 * DL + 2 * DL
assert len(LAY) == 23 and round(DH, 1) == 56.6 and round(DL, 1) == 91.1 and round(2 * DL, 1) == 182.2
assert round(THICK / 1000, 2) == 1.77
LO, HI = L0 / 1.15, L0 / 0.85
assert round(LO) == 463 and round(HI) == 626


def peak(xs, ts):
    i = int(np.argmax(ts))
    half = xs[ts >= ts[i] / 2]
    return float(xs[i]), float(ts[i]), float(half[-1] - half[0])


_x = np.arange(531.0, 533.0 + 1e-9, 0.0005)
_T0 = stack(LAY, N_S, _x, L0)[1]
P0 = peak(_x, _T0)
assert abs(P0[0] - 532.0) < 1e-3 and round(P0[1], 3) == 0.957 and round(P0[2], 2) == 0.74
_xt = np.arange(528.0, 530.0 + 1e-9, 0.0005)
_ps = peak(_xt, stack(LAY, N_S, _xt, L0, th0=10.0, pol="s")[1])
_pp = peak(_xt, stack(LAY, N_S, _xt, L0, th0=10.0, pol="p")[1])
_Tt = unpolarized(LAY, N_S, _xt, L0, th0=10.0)[1]
PT = peak(_xt, _Tt)
assert round(_ps[0], 2) == 529.11 and round(_pp[0], 2) == 529.11 and round(PT[0], 1) == 529.1
assert round(PT[1], 3) == 0.957 and round(L0 - PT[0], 1) == 2.9

XB = np.union1d(np.arange(420.0, 680.0 + 1e-9, 0.05), _x)
TB = stack(LAY, N_S, XB, L0)[1]
_band = (XB > LO) & (XB < HI) & (np.abs(XB - L0) > 3)
assert float(TB[_band].max()) < 0.05 and float(TB[(XB < LO) | (XB > HI)].max()) > 0.98

ALT = ("Three panels. (a) The design of the filter, a column of 23 thin films on glass, with air above: eleven "
       "films of titanium dioxide and silica in turn make the upper mirror, then a thicker spacer of silica, half a "
       "wave thick, then eleven more films make the lower mirror. (b) The transmission, from 0 to 1, against the "
       "wavelength from 420 to 680 nanometres. Across the shaded stop band, from 463 to 626 nanometres, it is close "
       "to 0, except for one narrow peak at 532 nanometres that rises to 0.96. Outside the band, side lobes "
       "pass much light. (c) The peak drawn wider, from 527 to 535 nanometres: a solid peak at 532 nanometres, "
       "0.96 high and 0.74 nanometre wide at half height, and a dashed peak of the same height at 529.1 nanometres "
       "for the filter tilted by 10 degrees.")

SCALE = 2.2 / THICK                          # drawing units per nm in (a)


@figure("e3-09-filter", size=(W(1.0), 2.4), panels=3, ratios=(0.75, 1.3, 1.0), share=False, alt=ALT)
def filter_fig(a, b, c):
    # ------------------------------------------------------------------------------------- (a) the design
    x0, x1 = 0.0, 0.7
    y = 0.0
    tops = []
    for n, q in LAY:
        h = q * L0 / (4 * n) * SCALE
        tops.append(y)
        fill = "accent!30" if q == 2 else ("muted!65" if n == N_H else "muted!15")
        a.path([(x0, y), (x1, y), (x1, y - h), (x0, y - h)], color="ink", width=0.25, fill=fill, closed=True)
        y -= h
    bottom = y
    a.path([(x0, bottom), (x1, bottom), (x1, bottom - 0.3), (x0, bottom - 0.3)], color=None, fill="muted!25",
           closed=True)
    a.text((x1 + 0.06, bottom - 0.15), "glass", pos="right", gap=2)
    a.text((x1 + 0.06, 0.15), "air", pos="right", gap=2)
    a.arrow((x0 - 0.18, 0.45), (x0 - 0.18, 0.05), color="accent", width=style.VECTOR)
    y_sp0, y_sp1 = tops[11], tops[12]
    for ya, yb in ((0.0, y_sp0), (y_sp1, bottom)):
        a.brace((x1 + 0.06, ya), (x1 + 0.06, yb), "", amplitude=3.0)
        a.text((x1 + 0.2, 0.5 * (ya + yb)), "11 films", pos="right", gap=2)
    a.text((x1 + 0.06, 0.5 * (y_sp0 + y_sp1)), "spacer", pos="right", gap=4)
    a.caption = "the design"
    # ------------------------------------------------------------------------------------- (b) the transmission
    f = ph.Frame(b, (420, 680), (0, 1), box=(0, 0, 2.8, 2.0))
    b.region([f(LO, 0), f(HI, 0), f(HI, 1), f(LO, 1)], color="accent", k=0.88)
    f.axes(r"\lambda", "T", r"\mathrm{nm}", "", xticks=[450, 500, 550, 600, 650], yticks=[0, 0.5, 1], grid=False,
           over=0.15)
    f.curve((XB, TB), color="accent", width=style.VECTOR)
    b.text(f(530, 1.0), "stop band", pos="above", gap=3)
    b.text(f(672, 1.0), "side lobes", pos="above", gap=3)
    b.caption = "the transmission"
    # ------------------------------------------------------------------------------------- (c) the peak
    g = ph.Frame(c, (527.0, 535.0), (0, 1), box=(0, 0, 2.2, 2.0))
    g.axes(r"\lambda", "T", r"\mathrm{nm}", "", xticks=[529.1, 532, 534], yticks=[0, 0.5, 1],
           xticklabels=["529.1", "532", "534"], grid=False, over=0.15)
    xs = np.arange(527.0, 535.0 + 1e-9, 0.002)
    g.curve((xs, stack(LAY, N_S, xs, L0)[1]), color="accent", width=style.CURVE)
    g.curve((xs, unpolarized(LAY, N_S, xs, L0, th0=10.0)[1]), color="ink", width=style.VECTOR, dash="dashed")
    h = P0[1] / 2
    lo, hi = P0[0] - P0[2] / 2, P0[0] + P0[2] / 2
    c.segment(g(lo - 0.7, h), g(lo, h), color="muted", width=style.CONSTR, arrow="->")
    c.segment(g(hi + 1.4, h), g(hi, h), color="muted", width=style.CONSTR, arrow="->")
    c.label(g(hi + 0.45, h), r"0.74\ \mathrm{nm}", pos="above right", gap=2)
    c.label(g(P0[0], P0[1]), "0.96", pos="above right", gap=2)
    c.label(g(PT[0] + 0.3, 0.8), r"10^\circ", pos="right", gap=2)
    c.caption = "the peak"
