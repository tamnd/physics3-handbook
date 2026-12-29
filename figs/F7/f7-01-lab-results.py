"""F7, Chapter 1, fig:rdp-lab-results, Section 6 (the cross-staff lab). The simulated readings of tbl:rdp-lab turned
into angles with eq:rdp-cross-staff (x_0 = 25 mm and the effective widths of the text, 27.561 mm for Castor and Pollux
and 27.908 mm for Mintaka and Alnitak, from eq:rdp-segment with a faintest magnitude of 6.2), their mean with its
uncertainty from tbl:rdp-lab-budget, and the catalogue value from the Bright Star Catalogue (Hoffleit and Warren
1991). A grey band of 10 minutes, one step of Ptolemy's longitudes, is centred on the catalogue value. The readings
are simulated (seed 20261229: x_0 = 25 mm, a faintest magnitude of 6.0, which gives effective widths of 27.636 and
28.032 mm, and 0.1 degree per setting), not measured."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

X0 = 25.0
W = {"CP": 27.561, "MA": 27.908}
SETS = {
    "CP": ([331, 327, 323, 325, 337, 335, 331, 325, 332, 321], 4.505, 0.116, (4.2, 4.7)),
    "MA": ([571, 564, 537, 549, 581, 548, 570, 565, 552, 531], 2.736, 0.073, (2.5, 3.0)),
}


def angle(x, key):
    return math.degrees(2 * math.atan(W[key] / (2 * (x + X0))))


MEANS = {k: angle(sum(r) / len(r), k) for k, (r, *_) in SETS.items()}
assert round(MEANS["CP"], 3) == 4.462 and round(MEANS["MA"], 3) == 2.748

ALT = ("Two panels. Each shows ten small accent dots for single readings converted to angles, an accent mark with "
       "an error bar for the mean, and a filled mark for the catalogue value. The left panel, Castor and Pollux, "
       "has the catalogue at 4.505 degrees and the mean at 4.462 with a bar of 0.116. The right panel, Mintaka and "
       "Alnitak, has the catalogue at 2.736 degrees and the mean at 2.748 with a bar of 0.073. A grey band in each "
       "panel, centred on the catalogue value, is labelled Ptolemy's step, 10 minutes.")


def panel(c, key):
    readings, cat, u, (lo, hi) = SETS[key]
    ticks = [round(lo + 0.1 * k, 1) for k in range(6)]
    ph.plot_frame(c, lo, hi, 0.0, 3.0, x=r"\theta", y="", xunit=r"^\circ", xticks=ticks,
                  xticklabels=[f"{t:.1f}" for t in ticks], yticks=[], grid=False)
    step = 10 / 60
    c.region([(cat - step / 2, 0), (cat + step / 2, 0), (cat + step / 2, 2.5), (cat - step / 2, 2.5)],
             color="muted", k=0.8, edge=None)
    c.text((cat, 2.5), "Ptolemy's step, 10′", pos="above", gap=2)   # above the band, which is narrower than it
    seen = {}
    for x in readings:
        a = round(angle(x, key), 3)
        n = seen.get(round(a, 2), 0)
        seen[round(a, 2)] = n + 1
        c.point((a, 1.9 + 0.17 * n), color="accent", r=1.3)
    ph.errorbars(c, [MEANS[key]], [1.2], xerr=u, color="accent")
    c.point((MEANS[key], 1.2), color="accent", r=2.6)
    c.point((cat, 0.5), color="ink", r=2.6)


@figure("f7-01-lab-results", size=(4.6, 2.0), panels=2, aspect="auto", alt=ALT)
def lab_results(a, b):
    panel(a, "CP")
    a.caption = "Castor and Pollux"
    panel(b, "MA")
    b.caption = "Mintaka and Alnitak"
