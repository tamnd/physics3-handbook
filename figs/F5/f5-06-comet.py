"""F5, Chapter 6, fig:ode-comet. The full model of comet 2P/Encke against Horizons, and the pulls on the comet.

(a) The error of the computed comet in km against the years since 2017 Jan 1, on a logarithmic scale, from run of
_f5_06 with the tolerance 1e-12, as in ExampleRun_lab: the Sun and the eight planets (ink, dashed), with the jets
(ink) and with the jets and relativity (accent). Errors below 1 km are left out. The band is the uncertainty of the
Horizons position of the comet, 100 to 500 km. (b) The size of each acceleration of the comet in m/s², on a
logarithmic scale, at the rows of data/F5/horizons-encke, from the Horizons positions: the pull of the Sun, the
difference between the pulls of Jupiter and of Venus on the comet and on the Sun, the jets of Jets and the term of
Relativity. TABLE holds the same numbers for all the bodies at the perihelion row of 2017 Mar 12 (row 7) and at the
row of 2022 Jan 25 (row 185), the nearest to Jupiter, as printed in sec:ode-comet.
"""

import math

from _f5_06 import AU, GM, MU, PLANETS, gm_au, jets, read_vectors, relativity, run

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DATA = read_vectors()
JD0 = DATA["encke"][0][0]
MS2 = AU * 1000 / 86400 ** 2  # 1 au/day² in m/s²
ALL = ["sun"] + PLANETS
RUNS = [run(DATA, ALL, j, g, 1e-12) for j, g in ((False, False), (True, False), (True, True))]
assert all(abs(r[2][-1] - w) < 1 for r, w in zip(RUNS, (25741, 1132, 114))) and RUNS[2][3] == 6461


def pulls(k):
    """The sizes of the accelerations of the comet at the row k of the data, in m/s², and the distances of the comet
    from the Sun and from Jupiter in au."""
    _, xc, vc = DATA["encke"][k]
    _, xs, vs = DATA["sun"][k]
    r = [xc[i] - xs[i] for i in range(3)]
    v = [vc[i] - vs[i] for i in range(3)]
    d = math.sqrt(r[0] * r[0] + r[1] * r[1] + r[2] * r[2])
    out = {"sun": MU / (d * d)}
    dj = 0.0
    for p in PLANETS:
        xp = DATA[p][k][1]
        dc = [xp[i] - xc[i] for i in range(3)]
        ds = [xp[i] - xs[i] for i in range(3)]
        n1 = math.sqrt(dc[0] * dc[0] + dc[1] * dc[1] + dc[2] * dc[2])
        n2 = math.sqrt(ds[0] * ds[0] + ds[1] * ds[1] + ds[2] * ds[2])
        a = [gm_au(GM[p]) * (dc[i] / n1 ** 3 - ds[i] / n2 ** 3) for i in range(3)]
        out[p] = math.sqrt(a[0] * a[0] + a[1] * a[1] + a[2] * a[2])
        if p == "jupiter":
            dj = n1
    for name, a in (("jets", jets(r, v)), ("relativity", relativity(MU, r, v))):
        out[name] = math.sqrt(a[0] * a[0] + a[1] * a[1] + a[2] * a[2])
    return {key: val * MS2 for key, val in out.items()}, d, dj


ROWS = [pulls(k) for k in range(len(DATA["encke"]))]
TABLE = {k: {key: f"{val:.2e}" for key, val in ROWS[k][0].items()} for k in (7, 185)}
assert DATA["encke"][7][0] == 2457824.5 and DATA["encke"][185][0] == 2459604.5
assert f"{ROWS[7][1]:.3f}" == "0.340" and f"{ROWS[185][1]:.3f}" == "4.098" and f"{ROWS[185][2]:.2f}" == "0.91"
assert min(range(len(ROWS)), key=lambda k: ROWS[k][2]) == 185
assert list(TABLE[7].values()) == ["5.13e-02", "6.19e-09", "6.55e-08", "2.37e-08", "2.27e-10", "2.43e-08", "5.68e-10",
                                   "1.96e-11", "7.46e-12", "1.82e-08", "3.52e-09"]
assert list(TABLE[185].values()) == ["3.53e-04", "8.93e-09", "2.75e-08", "1.80e-08", "8.13e-10", "6.57e-06",
                                     "2.49e-08", "1.82e-10", "1.14e-10", "6.38e-15", "3.28e-12"]
YEARS = [(r[0] - JD0) / 365.25 for r in DATA["encke"]]


def curve(r):
    ts, ls = [], []
    for t, e in zip(YEARS, r[2]):
        if e >= 1:
            ts.append(t)
            ls.append(math.log10(e))
    return ts, ls


ALT = ("Two panels. Left: the error in km, logarithmic from 1 to 10 to the 5, against time from 0 to 10 years. "
       "A shaded band lies between 100 and 500 km. A dashed black curve, labelled eight planets, rises to about "
       "2.6 times 10 to the 4. A solid black curve, labelled and jets, ends near "
       "1100. An accent curve, labelled and relativity, ends near 110 km. Right: "
       "the acceleration in m/s squared, logarithmic from 10 to the -15 to 10 to the -1, against time. A "
       "black curve, labelled Sun, swings between about 3.5 times 10 to the -4 and 5 times 10 to the -2, with peaks "
       "near 0.2, 3.5 and 6.8 years. A dashed black curve, labelled Jupiter, rises from near 10 to the -7 to a hump "
       "near 7 times 10 to the -6 at 5 years. A dotted black curve, labelled Venus, stays near 3 times 10 to the "
       "-8. An accent curve, labelled jets, peaks near 2 times 10 to the -8 with the Sun and drops below 10 to the "
       "-14 between. A dashed accent curve, labelled relativity, peaks near 4 times 10 to the -9.")


@figure("f5-06-comet", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def comet(a, b):
    g = ph.Frame(a, (0, 10.3), (-0.4, 5.3), box=(0, 0, 2.3, 1.8))
    g.axes("t", "\\text{error}", "yr", "km", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 1, 2, 3, 4, 5],
           yticklabels=["1", "10", "10^{2}", "10^{3}", "10^{4}", "10^{5}"], grid=False, xat=-0.4)
    lo, hi = 2.0, math.log10(500)
    a.region([g(0, lo), g(10, lo), g(10, hi), g(0, hi)], color="accent")
    g.curve(curve(RUNS[0]), color="ink", width=style.CTRL, dash="dashed")
    g.curve(curve(RUNS[1]), color="ink", width=style.CTRL)
    g.curve(curve(RUNS[2]), color="accent", width=style.CTRL)
    a.text(g(9.9, math.log10(RUNS[0][2][-1])), "eight planets", pos="above left")
    a.text(g(10.1, math.log10(RUNS[1][2][-1])), "and jets", pos="right")
    a.text(g(6.4, 0.65), "and relativity", pos="below", color="accent")
    a.caption = "the error"
    h = ph.Frame(b, (0, 12.6), (-15.5, -0.5), box=(0, 0, 2.3, 1.8))
    h.axes("t", "\\text{acceleration}", "yr", "m/s^2", xticks=[0, 2, 4, 6, 8, 10], yticks=[-14, -10, -6, -2],
           yticklabels=["10^{-14}", "10^{-10}", "10^{-6}", "10^{-2}"], grid=False, xat=-15.5)
    styles = (("sun", "ink", "solid"), ("jupiter", "ink", "dashed"), ("venus", "ink", "dotted"),
              ("jets", "accent", "solid"), ("relativity", "accent", "dashed"))
    for key, color, dash in styles:
        ts, ls = [], []
        for t, row in zip(YEARS, ROWS):
            if row[0][key] >= 10 ** -15.4:
                ts.append(t)
                ls.append(math.log10(row[0][key]))
        h.curve((ts, ls), color=color, width=style.CTRL, dash=dash)
    end = ROWS[-1][0]
    b.text(h(10.1, math.log10(end["sun"])), "Sun", pos="right")
    b.text(h(6.0, -5.3), "Jupiter", pos="right")
    b.text(h(10.1, -7.5), "Venus", pos="right")
    b.text(h(10.1, -9.1), "jets", pos="right", color="accent")
    b.text(h(10.1, -10.7), "relativity", pos="right", color="accent")
    b.caption = "the accelerations"
