"""F5, Chapter 6, fig:ode-opening. Comet 2P/Encke from 2017 to 2027 against the positions of JPL Horizons.

(a) Seen from the north of the ecliptic, heliocentric x and y in au: the orbits of Mercury, Venus, the Earth, Mars and
Jupiter, each one period of RK4 about the Sun by itself from its state on 2017 Jan 1 in data/F5/horizons-encke, and the
path of the comet from the full model of (b), one point per adaptive step. The dots are the Horizons positions of the
comet every 30 days of its last orbit, the last 1207 days of the data. (b) The error of the computed comet in km
against the years since 2017 Jan 1, on a logarithmic scale, for the three models of ExampleRun_lab, all with the
tolerance 1e-12: the Sun by itself (ink), the Sun with Jupiter and Saturn (ink, dashed) and the Sun with the eight
planets, the jets and relativity (accent). Errors below 1 km are left out. The band is the 1-sigma uncertainty of the
Horizons position of the comet, 100 to 500 km (data/F5/horizons-encke/CITATION.md).
"""

import math

from _f5_06 import MU, PERIOD, PLANETS, fixed, read_vectors, run, step

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DATA = read_vectors()
JD0 = DATA["encke"][0][0]
MODELS = [(["sun"], False, False), (["sun", "jupiter", "saturn"], False, False), (["sun"] + PLANETS, True, True)]
RUNS, PATH = [], []
for _b, _j, _g in MODELS:
    RUNS.append(run(DATA, _b, _j, _g, 1e-12, PATH if _j else None))
assert [r[3] for r in RUNS] == [2121, 1425, 6461]
assert [round(r[2][-1]) for r in RUNS] == [42058577, 1448697, 114]


def kepler3(t, y, dy):
    r2 = y[0] * y[0] + y[1] * y[1] + y[2] * y[2]
    s = -MU / (r2 * math.sqrt(r2))
    dy[0:3] = y[3:6]
    dy[3], dy[4], dy[5] = s * y[0], s * y[1], s * y[2]


def orbit(body):
    """One period of the body about the Sun by itself, from its heliocentric state on the first day."""
    _, x, v = DATA[body][0]
    _, xs, vs = DATA["sun"][0]
    y = [x[i] - xs[i] for i in range(3)] + [v[i] - vs[i] for i in range(3)]
    r = math.sqrt(y[0] ** 2 + y[1] ** 2 + y[2] ** 2)
    a = -MU / (2 * ((y[3] ** 2 + y[4] ** 2 + y[5] ** 2) / 2 - MU / r))
    p = 2 * math.pi * math.sqrt(a ** 3 / MU)
    path = [y]
    fixed(step, kepler3, 0, y, p / 400, 400, path)
    return [q[0] for q in path], [q[1] for q in path]


ORBITS = [orbit(b) for b in PLANETS[:5]]
LAST = len(DATA["encke"]) - 1
DOTS = []
for _k in range(LAST, -1, -3):
    if DATA["encke"][LAST][0] - DATA["encke"][_k][0] > math.ceil(PERIOD):
        break
    _x, _s = DATA["encke"][_k][1], DATA["sun"][_k][1]
    DOTS.append((_x[0] - _s[0], _x[1] - _s[1]))
assert len(DOTS) == 41 and round(PERIOD) == 1207


def curve(r):
    ts, ls = [], []
    for t, e in zip(r[0], r[2]):
        if e >= 1:
            ts.append((t - JD0) / 365.25)
            ls.append(math.log10(e))
    return ts, ls


ALT = ("Two panels. Left: the Solar System seen from above, axes x and y in au from -5 to 5, a dot for the Sun at "
       "the centre. Five nearly circular orbits surround it, the outermost, labelled Jupiter, of radius about 5. A "
       "long thin accent ellipse, labelled Encke, reaches from just inside the smallest orbit, about 0.3 au from the"
       " Sun, out to about 4 au on the right. Accent dots lie along the ellipse, far apart near the Sun and crowded "
       "near its far end. Right: the error in km on a logarithmic scale from 1 to 10 to the 8, against time in years"
       " from 0 to 10. A shaded band lies between 100 and 500 km. A solid black curve, labelled Sun, rises from "
       "about 20 km to about 4 times 10 to the 7 at 10 years, with peaks near 3.5 and 7 years. A dashed black curve,"
       " labelled Jupiter and Saturn, rises below it to about 1.4 times 10 to the 6. An accent curve, labelled full "
       "model, starts at 1 km after about a year, stays below the band with peaks near 3.5 and 7 years, and ends "
       "near 110 km.")


@figure("f5-06-opening", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def opening(a, b):
    g = ph.Frame(a, (-5.8, 5.8), (-5.8, 5.8), box=(0, 0, 1.9, 1.9))
    g.axes("x", "y", "au", "au", xticks=[-5, 0, 5], yticks=[-5, 0, 5], grid=False)
    for xs, ys in ORBITS:
        g.curve((xs, ys), color="ink", width=style.CONSTR)
    g.curve(([p[0] for p in PATH], [p[1] for p in PATH]), color="accent", width=style.CTRL)
    for x, y in DOTS:
        g.point(x, y, r=1.1, color="accent")
    g.point(0, 0, r=1.8)
    a.text(g(3.7, -3.7), "Jupiter", pos="below right")
    a.text(g(3.9, 0.7), "Encke", pos="above", color="accent")
    a.caption = "the orbits"
    h = ph.Frame(b, (0, 10.3), (-0.9, 8.4), box=(0, 0, 2.3, 1.9))
    h.axes("t", "\\text{error}", "yr", "km", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 2, 4, 6, 8],
           yticklabels=["1", "10^{2}", "10^{4}", "10^{6}", "10^{8}"], grid=False)
    lo, hi = 2.0, math.log10(500)
    b.region([h(0, lo), h(10, lo), h(10, hi), h(0, hi)], color="accent")
    h.curve(curve(RUNS[0]), color="ink", width=style.CTRL)
    h.curve(curve(RUNS[1]), color="ink", width=style.CTRL, dash="dashed")
    h.curve(curve(RUNS[2]), color="accent", width=style.CTRL)
    b.text(h(10, math.log10(RUNS[0][2][-1])), "Sun", pos="above left")
    b.text(h(7.6, 4.7), "Jupiter and Saturn", pos="below")
    b.text(h(8.4, 0.95), "full model", pos="below", color="accent")
    b.caption = "the error"
