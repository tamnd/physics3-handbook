"""R1, Chapter 9, fig:cld-peaks. Three regions of the CMS spectrum of fig:cld-opening, from
data/R1/cms-dimuons/extract/masses.csv [mccauley2017], in bins of fixed width, with a least-squares fit of bell
curves on a straight background. Each bin weighs 1/max(N, 1).

- (a) J/psi: 2.8 to 3.4 GeV in bins of 10 MeV. One bell curve. Centre 3.0936 GeV, sigma 0.031 GeV.
- (b) Upsilon: 8.5 to 11.3 GeV in bins of 40 MeV. Three bell curves whose widths grow in proportion to their
  centres. Centres 9.447, 10.003 and 10.343 GeV, sigma of the 1S 0.102 GeV.
- (c) Z: 80 to 102 GeV in bins of 0.5 GeV. One bell curve. Centre 90.83 GeV, sigma 2.09 GeV.

The short ticks under each peak mark the masses of pdg-masses [navas2024]: 3.0969, 9.4604, 10.0234, 10.3551 and
91.188 GeV.
"""

import csv
import os

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.normpath(os.path.join(_HERE, "..", ".."))
DATA = os.path.join(_ROOT, "data/R1/cms-dimuons", "extract", "masses.csv")
PDG = os.path.join(_ROOT, "data/R1/pdg-masses", "extract", "masses.csv")

with open(DATA, newline="", encoding="utf-8") as fh:
    M = np.array([float(r["M_GeV"]) for r in csv.DictReader(fh)])
with open(PDG, newline="", encoding="utf-8") as fh:
    REVIEW = {r["particle"]: float(r["mass_GeV"]) for r in csv.DictReader(fh)}
assert len(M) == 100000


def gauss(x, mu, sg):
    return np.exp(-0.5 * ((x - mu) / sg) ** 2)


def fit(f, p, x, y, s):
    """Levenberg-Marquardt: the parameters p that make sum(((y - f(x, p)) / s)^2) smallest."""
    p, lam = np.array(p, float), 1e-3

    def chi(q):
        return float(np.sum(((y - f(x, q)) / s) ** 2))

    c = chi(p)
    for _ in range(300):
        jac = np.empty((len(x), len(p)))
        for k in range(len(p)):
            d = np.zeros_like(p)
            d[k] = 1e-6 * max(abs(p[k]), 1e-3)
            jac[:, k] = (f(x, p + d) - f(x, p - d)) / (2 * d[k]) / s
        a, g = jac.T @ jac, jac.T @ ((y - f(x, p)) / s)
        while True:
            dp = np.linalg.solve(a + lam * np.diag(np.diag(a)), g)
            cn = chi(p + dp)
            if cn < c:
                p, lam = p + dp, lam / 3
                break
            lam *= 4
            if lam > 1e10:
                break
        if abs(c - cn) < 1e-9 * c:
            break
        c = min(c, cn)
    return p


def jpsi(x, p):
    return p[0] * gauss(x, p[1], p[2]) + p[3] + p[4] * (x - 3.1)


def ups(x, p):
    return (p[0] * gauss(x, p[3], p[6]) + p[1] * gauss(x, p[4], p[6] * p[4] / p[3])
            + p[2] * gauss(x, p[5], p[6] * p[5] / p[3]) + p[7] + p[8] * (x - 10.0))


def zed(x, p):
    return p[0] * gauss(x, p[1], p[2]) + p[3] + p[4] * (x - 91.0)


# name, lo, hi, bin, model, start, centres of the fit, masses of the Review, ymax, xticks, yticks
REGIONS = [
    ("a", 2.8, 3.4, 0.01, jpsi, [1500, 3.1, 0.03, 100, 0], [1], ["J/psi(1S)"], 1050, [2.8, 3.1, 3.4],
     [0, 500, 1000]),
    ("b", 8.5, 11.3, 0.04, ups, [400, 150, 80, 9.45, 10.0, 10.35, 0.08, 250, -50], [3, 4, 5],
     ["Upsilon(1S)", "Upsilon(2S)", "Upsilon(3S)"], 600, [9, 10, 11], [0, 200, 400]),
    ("c", 80.0, 102.0, 0.5, zed, [300, 91, 2.5, 10, 0], [1], ["Z"], 500, [80, 90, 100], [0, 200, 400]),
]
NAMES = {"a": r"\mathrm{J}/\psi", "b": r"\Upsilon", "c": r"\mathrm{Z}"}


def histogram(lo, hi, w):
    edges = np.arange(lo, hi + w / 2, w)
    n, _ = np.histogram(M, edges)
    return edges, n


FITS = {}
for key, lo, hi, w, model, p0, *_ in REGIONS:
    e, n = histogram(lo, hi, w)
    FITS[key] = fit(model, p0, 0.5 * (e[1:] + e[:-1]), n, np.sqrt(np.maximum(n, 1)))
assert round(FITS["a"][1], 4) == 3.0936 and round(abs(FITS["a"][2]), 3) == 0.031
assert [round(FITS["b"][k], 3) for k in (3, 4, 5)] == [9.447, 10.003, 10.343]
assert round(abs(FITS["b"][6]), 3) == 0.102
assert round(FITS["c"][1], 2) == 90.83 and round(abs(FITS["c"][2]), 2) == 2.09

ALT = ("Three histograms side by side, each with the mass of the pair of muons across in GeV and the number of "
       "events in each bin up, with a smooth curve of the fit over the bars. The first, from 2.8 to 3.4 GeV in bins "
       "of 10 MeV, has a narrow peak of about 970 events at 3.09 GeV over a floor of about 35. The second, from "
       "8.5 to 11.3 GeV in bins of 40 MeV, has three peaks over a floor that rises from about 80 to 190: a tall one of about 540 near 9.45 "
       "GeV and two smaller ones near 10.0 and 10.35 GeV. The third, from 80 to 102 GeV in bins of 0.5 GeV, has a "
       "broad peak of about 450 events near 91 GeV over a floor of about 25. Short ticks under the peaks mark the "
       "masses of the Review of Particle Physics, each a little to the right of the top of its peak.")


def panel(c, region):
    key, lo, hi, w, model, _, centres, names, ymax, xticks, yticks = region
    e, n = histogram(lo, hi, w)
    f = ph.Frame(c, (lo, hi), (0.0, ymax), box=(0.0, 0.0, 1.0, 1.15))
    f.axes("", r"N" if key == "a" else "", xticks=xticks, yticks=yticks, grid=False, over=(0.04, 0.07))
    # the name of the axis goes under its numbers, so that the axis can fill the width of the panel
    c.label(f(0.5 * (lo + hi), 0.0), r"$Mc^2$ (GeV)", pos="below", gap=13)
    pts = [f(lo, 0.0)]
    for k in range(len(n)):
        pts += [f(e[k], n[k]), f(e[k + 1], n[k])]
    pts.append(f(hi, 0.0))
    c.polygon(pts, color="ink", width=style.CONSTR, fill=tint("ink", 0.8))
    xs = np.linspace(lo, hi, 400)
    c.path(f.pts(xs, model(xs, FITS[key])), color="accent", width=style.CURVE)
    for name in names:
        m = REVIEW[name]
        c.path([f(m, 0.0), f(m, -0.022 * ymax)], color="accent", width=style.VECTOR)   # ends above the numbers
    top = FITS[key][centres[0]]
    high = max(model(np.array([top]), FITS[key])[0], n.max())      # the name stands above the highest bar too
    c.label(f(top, high), NAMES[key], pos="above right", gap=3, size="footnotesize")
    c.caption = {"a": "bins of 10 MeV", "b": "bins of 40 MeV", "c": "bins of 0.5 GeV"}[key]


@figure("r1-09-peaks", size=(FULL, 2.3), panels=3, alt=ALT)
def peaks(a, b, c):
    for cv, region in zip((a, b, c), REGIONS):
        panel(cv, region)
