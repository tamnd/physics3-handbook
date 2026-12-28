"""F5, Chapter 7, fig:ham-energy. The energy of the oscillator over a million periods, and the leapfrog with h = 1.

(a) E/E0 of the oscillator H = (p^2 + q^2)/2 against the number of periods n, on a base-10 logarithmic scale from 1
to 10^6. RK4 multiplies the energy by |R|^2 = 1 - h^6/72 + h^8/576 each step, so after n periods of m steps it is
(|R|^2)^(m n): with m = 64 (ink) it is 0.999205 at 10^3 periods, 0.923585 at 10^5 and 0.451617 at 10^6, as in
ExampleRun_oscillator; with m = 16 (ink, dashed), the cost of the leapfrog, half the energy is gone after 867 periods.
The accent band is the range of the leapfrog with 64 steps, from 1 - h^2/4 = 0.997590 to 1. (b) The leapfrog with
h = 1 from (1, 0), q and p from -1.3 to 1.3: its states after 0 to 5 steps, the points (1, 0), (0.5, -0.75),
(-0.5, -0.75), (-1, 0), (-0.5, 0.75) and (0.5, 0.75), on the ellipse 3q^2/4 + p^2 = 3/4 (accent); the dashed circle
of radius 1 is the true path.
"""

import math

from _f5_07 import leapfrog, oscillator

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def gain(m):
    """|R|^2 of one RK4 step on the oscillator with m steps a period."""
    h = 2 * math.pi / m
    return 1 - h ** 6 / 72 + h ** 8 / 576


def rk4_energy(m, n):
    return math.exp(m * n * math.log(gain(m)))


LOW = 1 - (2 * math.pi / 64) ** 2 / 4
HALF = math.log(0.5) / (16 * math.log(gain(16)))
assert [f"{rk4_energy(64, n):.6f}" for n in (1e3, 1e5, 1e6)] == ["0.999205", "0.923585", "0.451617"]
assert f"{LOW:.6f}" == "0.997590" and round(HALF) == 867

HEX = [(1.0, 0.0)]
_q, _p = [1.0], [0.0]
for _ in range(5):
    leapfrog(oscillator, _q, _p, 1.0)
    HEX.append((_q[0], _p[0]))
assert [(round(q, 12), round(p, 12)) for q, p in HEX] == [(1, 0), (0.5, -0.75), (-0.5, -0.75), (-1, 0), (-0.5, 0.75),
                                                           (0.5, 0.75)]
assert all(abs(0.75 * q * q + p * p - 0.75) < 1e-12 for q, p in HEX)

ALT = ("Two panels. Left: E over E0 from 0 to 1.05 against the number of periods on a logarithmic scale from 1 to a "
       "million. A thin accent band, labelled leapfrog, runs flat at 1 across the whole width. A solid black line "
       "labelled 64 steps runs along the band up to about ten thousand periods, then bends down to about 0.92 at a "
       "hundred thousand and 0.45 at a million. A dashed black line labelled 16 steps leaves 1 after about ten "
       "periods, falls through 0.5 near nine hundred periods and reaches 0 before ten thousand. Right: the phase "
       "plane, q across and p up from -1.3 to 1.3. A dashed circle of radius 1 and an accent ellipse that is as wide "
       "as the circle but slightly flatter, reaching 0.87 up and down. Six black dots on the ellipse, numbered 0 to "
       "5 clockwise from the right: 0 at (1, 0), then 1 and 2 below, 3 at (-1, 0), and 4 and 5 above.")


@figure("f5-07-energy", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def energy_fig(a, b):
    g = ph.Frame(a, (0, 6), (0, 1.05), box=(0, 0, 2.5, 1.8))
    g.axes("n", "E/E_0", "", "", xticks=[0, 2, 4, 6], xticklabels=["1", "10^2", "10^4", "10^6"],
           yticks=[0, 0.5, 1], grid=False)
    a.region([g(0, LOW), g(6, LOW), g(6, 1), g(0, 1)], edge="accent", width=style.CTRL)
    g.curve(lambda x: rk4_energy(64, 10 ** x), 0, 6, color="ink", width=style.VECTOR)
    g.curve(lambda x: rk4_energy(16, 10 ** x), 0, 6, color="ink", width=style.VECTOR, dash="dashed")
    a.text(g(3.0, 1.0), "leapfrog", pos="above", color="accent")
    a.text(g(5.6, rk4_energy(64, 10 ** 5.6)), "64 steps", pos="left")
    a.text(g(math.log10(HALF), 0.5), "16 steps", pos="left")
    a.caption = "a million periods"
    h = ph.Frame(b, (-1.3, 1.3), (-1.3, 1.3), box=(0, 0, 1.8, 1.8))
    h.axes("q", "p", "", "", xticks=[-1, 0, 1], yticks=[-1, 0, 1], grid=False, xat=-1.3, yat=-1.3)
    ring = [k * math.pi / 64 for k in range(128)]
    b.path(h.pts([math.cos(s) for s in ring], [math.sin(s) for s in ring]), color="ink", width=style.CONSTR,
           dash="dashed", closed=True)
    b.path(h.pts([math.cos(s) for s in ring], [math.sqrt(0.75) * math.sin(s) for s in ring]), color="accent",
           width=style.CURVE, closed=True)
    for k, (q, p) in enumerate(HEX):
        h.point(q, p, r=1.8, color="ink")
        b.label(h(q, p), f"{k}", pos=math.degrees(math.atan2(p, q)), color="ink")
    b.caption = "the long step"
