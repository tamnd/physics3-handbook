"""F5, Chapter 4, fig:drv-noise. The velocity of a simulated spring from noisy positions.

spring of _f5_04s gives the simulated readings y_j of 0.1 sin(2 pi t) m at t_j = 0.01 j s with noise 1 mm. (a) For
t from 0.06 s to 1 s: the true velocity 0.2 pi cos(2 pi t) in ink, the central differences (y_{j+1} - y_{j-1})/(2 dt)
as hollow dots and the slopes of the least-squares lines through 13 readings as accent dots. (b) The root mean square
error over j = 50, ..., 349 against the half width H of the window: central differences with h = H (hollow) and lines
through 2m + 1 readings, H = m dt (accent), as in ExampleLineSlope. The dashed curves are the predictions
sqrt(b^2/2 + n^2): b = A w^3 H^2/6 and n = sigma/(sqrt 2 H) for the central difference, and
b = A w^3 dt^2 (3m^2 + 3m - 1)/30 and n = sigma/(dt sqrt(sum k^2)) for the line. The velocity is drawn in cm/s and H
in ms.
"""

import math

from _f5_04s import spring

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DT, SIGMA, A, W = 0.01, 0.001, 0.1, 2 * math.pi
Y = spring()


def true_v(t):
    return A * W * math.cos(W * t)


def central(j, k):
    return (Y[j + k] - Y[j - k]) / (2 * k * DT)


def line(j, m):
    return sum(k * Y[j + k] for k in range(-m, m + 1)) / (DT * sum(k * k for k in range(-m, m + 1)))


def rms(d):
    return math.sqrt(sum((d(j) - true_v(j * DT)) ** 2 for j in range(50, 350)) / 300)


KS, MS = [1, 2, 4, 8, 16], [2, 4, 6, 8]
EC = [rms(lambda j, k=k: central(j, k)) for k in KS]
EL = [rms(lambda j, m=m: line(j, m)) for m in MS]
assert [f"{e:.4f}" for e in EC] == ["0.0653", "0.0377", "0.0194", "0.0201", "0.0707"]
assert [f"{e:.4f}" for e in EL] == ["0.0338", "0.0142", "0.0102", "0.0127"]


def pred_central(h):
    return math.sqrt((A * W ** 3 * h * h / 6) ** 2 / 2 + (SIGMA / (math.sqrt(2) * h)) ** 2)


def pred_line(m):
    q = m * (m + 1) * (2 * m + 1) / 3
    b = A * W ** 3 * DT * DT * (3 * m * m + 3 * m - 1) / 30
    return math.sqrt(b * b / 2 + (SIGMA / (DT * math.sqrt(q))) ** 2)


def lg(x):
    return math.log10(x)


ALT = ("Two graphs. Left: velocity in centimetres per second, from -50 to 50 on the axis, against time in seconds, "
       "from 0 to 1. A black curve runs like a cosine, from about 60 down to about -60 near 0.5 s and back up to "
       "about 60 at 1 s. Hollow dots scatter about it by up to about 15. Accent dots lie close to the curve. Right: "
       "the root mean square error in metres per second on a logarithmic scale, from 10 to the -2 to 10 to the -1 "
       "on the axis, against the half width H of the window in milliseconds on a logarithmic scale, from 10 to 160. "
       "Five hollow dots, labelled central, fall from about 0.065 to about 0.02 and rise again to about 0.07. Four "
       "accent dots, labelled line, lie lower, with the lowest near 0.01 at 60 ms. Two dashed curves follow the two "
       "sets of dots.")


@figure("f5-04-noise", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def noise(a, b):
    g = ph.Frame(a, (0, 1.04), (-85, 85), box=(0, 0, 2.3, 1.7))
    g.axes("t", "v", "s", "cm/s", xticks=[0, 1], yticks=[-50, 0, 50], grid=False, xat=-85)
    g.curve(lambda t: 100 * true_v(t), 0, 1, color="ink", n=300)
    for j in range(6, 101):
        g.point(j * DT, 100 * central(j, 1), r=1.1, hollow=True)
    for j in range(6, 101, 2):
        g.point(j * DT, 100 * line(j, 6), r=1.1, color="accent")
    a.caption = "the velocity"
    h = ph.Frame(b, (lg(0.008), lg(0.2)), (lg(0.005), lg(0.12)), box=(0, 0, 2.3, 1.7))
    h.axes("H", "\\text{rms error}", "ms", "m/s", xticks=[lg(0.01), lg(0.04), lg(0.16)],
           yticks=[lg(0.01), lg(0.1)], xticklabels=["10", "40", "160"], yticklabels=["10^{-2}", "10^{-1}"],
           grid=False, xat=lg(0.005), yat=lg(0.008))
    h.curve(lambda x: lg(pred_central(10 ** x)), lg(0.01), lg(0.17), color="ink", width=style.CTRL, dash="dashed")
    h.curve(([lg(m * DT) for m in range(1, 10)], [lg(pred_line(m)) for m in range(1, 10)]), color="accent",
            width=style.CTRL, dash="dashed")
    for k, e in zip(KS, EC):
        h.point(lg(k * DT), lg(e), r=1.8, hollow=True)
    for m, e in zip(MS, EL):
        h.point(lg(m * DT), lg(e), r=1.8, color="accent")
    b.text(h(lg(0.0122), lg(EC[0])), "central", pos="right")
    b.text(h(lg(0.06), lg(EL[2])), "line", pos="below", color="accent")
    b.caption = "the error"
