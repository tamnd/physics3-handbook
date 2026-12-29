"""E4, Chapter 2, fig:mpl-lab. The lab of one magnet and two: the set-up, and the readings on log-log axes.

(a) The set-up from above, to scale in centimetres, with the pair at r = 8 cm. The phone (7 cm wide, cut off below)
lies flat with tape across its two edges and a mark at its sensor, 1.2 cm in from its side edge and 1 cm below its top
edge. The magnets lie on the line through the sensor, parallel to the top edge and out past the side of the phone. The
ruler lies on the table just outside the top edge, parallel to that line, with its zero level with the mark, so its
numbers are the distances r. The two discs, 1 cm across, touch on the line, the north pole up (accent) and the south
pole up (ink), and r runs from the sensor to their midpoint.
(b) The simulated readings of the table of the lab, |B_z| in microtesla against r in centimetres, on log-log axes:
one disc (ink dots) and the pair (accent dots). The lines are the weighted least-squares fits of ln|B_z| against
ln r from 5 to 15 cm, with the uncertainty of ln|B_z| the sum in quadrature of 0.3 uT / |B_z| and k 0.03 / r (k = 3
for one disc, 4 for the pair, r in cm), drawn from 2.7 to 17 cm. The grey line is the field of the Earth, 45.8 uT.
Asserted: the slopes -2.998(24) and -4.027(51) of the text, -3.012(17) and -4.06(3) with the points at 3 and 4 cm,
and the fits with the slope fixed, m = 0.2431 A m^2 and m s = 2.49e-3 A m^3 (the values, not the errors).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

RS = np.array([3, 4, 5, 6, 7, 8, 10, 12, 15], float)
ONE = np.array([923.2, 387.5, 192.0, 111.1, 71.4, 48.3, 24.3, 13.8, 7.0])
PAIR = np.array([992.6, 300.8, 119.1, 57.5, 31.8, 17.8, 7.4, 3.5, 1.2])
EARTH = 45.8
K = 1e-7                                          # mu0 / 4 pi


def sigma(b, k):
    return np.hypot(0.3 / b, k * 0.03 / RS)


def fit(b, k, lo=5):
    """The weighted line ln b = c + s ln r over r >= lo: (s, its error, c)."""
    use = RS >= lo
    x, y, w = np.log(RS[use]), np.log(b[use]), sigma(b, k)[use] ** -2
    d = w.sum() * (w * x * x).sum() - (w * x).sum() ** 2
    s = (w.sum() * (w * x * y).sum() - (w * x).sum() * (w * y).sum()) / d
    c = ((w * y).sum() - s * (w * x).sum()) / w.sum()
    return s, math.sqrt(w.sum() / d), c


def fixed(b, k, n):
    """The weighted fit of ln b = c - n ln r over 5 to 15 cm, with n fixed: (c, its error)."""
    use = RS >= 5
    w = sigma(b, k)[use] ** -2
    y = np.log(b[use]) + n * np.log(RS[use])
    return (w * y).sum() / w.sum(), w.sum() ** -0.5


S1, E1, C1 = fit(ONE, 3)
S2, E2, C2 = fit(PAIR, 4)
assert round(S1, 3) == -2.998 and round(E1, 3) == 0.024 and f"{S1:.2f}" == "-3.00"
assert round(S2, 3) == -4.027 and round(E2, 3) == 0.051 and f"{S2:.2f}" == "-4.03"
s, e, _ = fit(ONE, 3, lo=3)
assert round(s, 3) == -3.012 and round(e, 3) == 0.017
s, e, _ = fit(PAIR, 4, lo=3)
assert round(s, 2) == -4.06 and round(e, 2) == 0.03
c, e = fixed(ONE, 3, 3)
M = math.exp(c) * 1e-6 * 1e-6 / K                 # uT cm^3 -> T m^3, then / (mu0 / 4 pi)
assert round(M, 4) == 0.2431
c, e = fixed(PAIR, 4, 4)
MS = math.exp(c) * 1e-6 * 1e-8 / (3 * K)
assert round(MS * 1e3, 2) == 2.49

# (a) the set-up, in cm: the sensor at the origin, the line out from it along +x
EDGE = 1.2                                        # the sensor is 1.2 cm in from the edge of the phone
PHONE = (-EDGE - 5.8, EDGE, -12.0, 1.0)            # x0, x1, y0, y1; 7 cm wide, the top 1 cm above the sensor
RY = (1.25, 2.55)                                 # the ruler, on the table just outside the top edge
R0 = 8.0
# (b) the plot, in decades
XR = (math.log10(2.5), math.log10(18.0))
YR = (math.log10(0.7), math.log10(1500.0))
BOX = (0.0, 0.0, 2.7, 2.3)

ALT = ("Two drawings. (a) A view from above: a phone lies flat at the left, held by two strips of tape, with a small "
       "cross for its sensor near the top right. A ruler lies on the table just above the top edge of the phone, its "
       "zero level with the sensor, numbered 0, 5, 10 and 15 centimetres to the right. On the line through the sensor, "
       "beside the ruler and past the side of the phone, lie two touching discs, one accent with its north pole up and one "
       "dark with its south pole up, and a dimension r runs from the sensor to the point where they touch. (b) A "
       "log-log graph of the vertical field, from 1 to 1000 microtesla, against r from 3 to 15 centimetres. Dark dots "
       "for one disc lie on a dark line of slope -3.00; accent dots for the pair lie on a steeper accent line of "
       "slope -4.03, above the dark dots at 3 centimetres and far below them at 15. A grey horizontal line at 45.8 "
       "microtesla is the field of the Earth.")


@figure("e4-02-lab", size=(FULL, 2.35), panels=2, ratios=(3.0, 2.3), share=False, alt=ALT)
def lab(a, b):
    # (a) the set-up from above
    a.view(-7.4, 16.6, -5.2, 3.6)
    x0, x1, y0, y1 = PHONE
    a.rounded_rect(x0, y0, x1, y1, 0.8, color="ink", width=style.VECTOR, fill=tint("muted", 0.85))
    a.rounded_rect(x0 + 0.5, y0 + 0.5, x1 - 0.5, y1 - 0.9, 0.3, color="muted", width=style.CONSTR,
                   fill=tint("muted", 0.7))
    for xc in (x0, x1):
        a.polygon([(xc - 0.9, -4.7), (xc + 0.9, -4.7), (xc + 0.9, -3.8), (xc - 0.9, -3.8)],
                  fill=tint("muted", 0.6), color=None, opacity=0.8)
    a.text(((x0 + x1) / 2, -1.8), "phone", size="footnotesize")
    d = 0.35
    a.segment((-d, -d), (d, d), color="ink", width=style.CTRL)
    a.segment((-d, d), (d, -d), color="ink", width=style.CTRL)
    a.text((-0.4, 0.0), "sensor", pos="left", size="footnotesize")
    # the ruler: on the table just outside the top edge, its zero level with the sensor
    a.rounded_rect(-0.6, RY[0], 16.4, RY[1], 0.1, color="ink", width=style.CTRL, fill="white")
    for k in range(0, 17):
        h = 0.4 if k % 5 == 0 else 0.22
        a.segment((k, RY[0]), (k, RY[0] + h), color="ink", width=style.CONSTR)
        if k % 5 == 0:
            a.label((k, RY[0] + h), str(k), pos="above", size="footnotesize", gap=0.8, tick=True)
    a.segment((0, 0.4), (0, RY[0]), color="muted", width=style.CONSTR, dash="dashed")
    a.text((12.5, RY[1]), "ruler", pos="above", size="footnotesize")
    # the paper marks at the nine distances
    for r in RS:
        a.segment((r, -0.35), (r, 0.0), color="muted", width=style.CONSTR)
    # the pair, touching, midpoint at R0
    a.circle((R0 - 0.5, 0), 0.5, color="ink", width=style.CTRL, fill="accent")
    a.circle((R0 + 0.5, 0), 0.5, color="ink", width=style.CTRL, fill="ink")
    a.text((R0 - 0.5, -0.5), "N", pos="below", color="accent", size="footnotesize")
    a.text((R0 + 0.5, -0.5), "S", pos="below", size="footnotesize")
    a.segment((0, -2.9), (R0, -2.9), color="ink", width=style.CTRL, arrow="<->")
    a.segment((0, -0.6), (0, -3.3), color="muted", width=style.CONSTR, dash="dashed")
    a.segment((R0, -1.4), (R0, -3.3), color="muted", width=style.CONSTR, dash="dashed")
    a.label((R0 / 2, -2.9), "r", pos="below", size="footnotesize")
    a.caption = "the set-up"

    # (b) the readings
    f = ph.Frame(b, XR, YR, box=BOX)
    rt = [3, 4, 5, 6, 8, 10, 15]
    f.axes("r", "\\lvert B_z\\rvert", "cm", "µT", xticks=[math.log10(r) for r in rt],
           xticklabels=[str(r) for r in rt], yticks=[0, 1, 2, 3], yticklabels=["1", "10", "100", "10^3"],
           over=0.15)
    f.curve(lambda x: math.log10(EARTH) + 0 * x, color="muted", width=style.VECTOR)
    b.text(f(math.log10(2.55), math.log10(EARTH)), "Earth", pos="above right", color="muted", size="footnotesize")
    lo, hi = math.log10(2.7), math.log10(17.0)
    for s, c0, col in ((S1, C1, "ink"), (S2, C2, "accent")):
        f.curve(lambda x, s=s, c0=c0: (c0 + s * x * math.log(10)) / math.log(10), lo, hi, color=col,
                width=style.VECTOR)
    for r, u, v in zip(RS, ONE, PAIR):
        f.point(math.log10(r), math.log10(u), color="ink", r=1.8)
        f.point(math.log10(r), math.log10(v), color="accent", r=1.8)
    x = math.log10(6.5)
    b.label(f(x, (C1 + S1 * x * math.log(10)) / math.log(10)), f"\\text{{slope}}\\ {{{S1:.2f}}}", pos="above right",
            size="footnotesize", halo=True)
    x = math.log10(10.0)
    b.label(f(x, (C2 + S2 * x * math.log(10)) / math.log(10)), f"\\text{{slope}}\\ {{{S2:.2f}}}", pos="below left",
            color="accent", size="footnotesize", halo=True)
    b.caption = "the readings"
