"""M1, Chapter 7, fig:dart-period-change. The orbit period of Dimorphos before and after the DART impact, from
data/M1/dart-dimorphos/extract/dart.csv (Thomas et al. 2023): 11.92148 +- 0.00013 h before and 11.372 +- 0.017 h after,
both at three standard deviations; the change is -32.97 min, -33.0 min as Thomas et al. give it. The dashed level is
the period for beta = 1, the push of DART with no ejecta: Delta P is proportional to Delta v (eq:period-change-push),
so Delta P(beta = 1) = 32.97 min x 0.769 / 2.713 = 9.35 min (derived.json), and the level is 11.92148 h - 9.35 min =
11.766 h."""

import csv
import json
import os

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "M1", "dart-dimorphos", "extract")
with open(os.path.join(_DATA, "dart.csv")) as _f:
    ROWS = {r["name"]: r for r in csv.DictReader(_f)}
with open(os.path.join(_DATA, "derived.json")) as _f:
    DERIVED = json.load(_f)

P0, S0 = float(ROWS["period_pre"]["value"]), float(ROWS["period_pre"]["uncertainty"])
P1, S1 = float(ROWS["period_post"]["value"]), float(ROWS["period_post"]["uncertainty"])
DP = (P1 - P0) * 60                                          # min
DV, DV0 = -DERIVED["delta_v_from_period_mm_s"], DERIVED["delta_v_no_ejecta_mm_s"]
DP1 = DP * DV0 / DV                                          # min, for beta = 1
P_BETA1 = P0 + DP1 / 60
assert (P0, S0, P1, S1) == (11.92148, 0.00013, 11.372, 0.017)
assert f"{P0:.3f}" == "11.921" and f"{DP:.2f}" == "-32.97" and f"{DP:.1f}" == "-33.0"
assert f"{DP:.2f}" == f"{DERIVED['period_change_min']:.2f}" and float(ROWS["period_change"]["value"]) == -33.0
assert f"{DP1:.2f}" == "-9.35" and round(DP1) == -9 and f"{P_BETA1:.3f}" == "11.766"

ALT = ("A graph of the orbit period P of Dimorphos in hours, before and after the DART impact. Before, the period is "
       "11.921 hours, with an error bar too short to see. After, it is 11.372 hours, with an error bar of 0.017 "
       "hours. An arrow between them marks the fall of 33.0 minutes. A dashed level at 11.766 hours, labelled beta "
       "equal to 1, shows the period that the push of DART would give with no ejecta.")


@figure("m1-07-dart-period-change", size=(WIDE, 2.5), alt=ALT)
def period(c):
    f = ph.Frame(c, (0.4, 2.6), (11.2, 12.0), box=(0, 0, 4.4, 3.3))
    f.axes("", "P", "", "h", xticks=(1, 2), yticks=(11.2, 11.4, 11.6, 11.8, 12.0), xticklabels=["", ""],
           yticklabels=["11.2", "11.4", "11.6", "11.8", "12.0"], over=0.25)
    c.text(f(1, 11.2) - (0, 0.28), "before", pos="center")
    c.text(f(2, 11.2) - (0, 0.28), "after", pos="center")
    c.segment(f(0.4, P_BETA1), f(2.6, P_BETA1), color="muted", width=style.VECTOR, dash="dashed")
    c.label(f(2.6, P_BETA1), r"\beta = 1", pos="above left", gap=2)
    f.errorbars([1, 2], [P0, P1], yerr=[S0, S1], r=2.0)
    c.label(f(1, P0), rf"{P0:.3f}\ \mathrm{{h}}", pos="above", gap=4)
    c.label(f(2, P1), rf"{P1:.3f} \pm {S1:.3f}\ \mathrm{{h}}", pos="below", gap=5)
    c.segment(f(1.08, P0), f(1.5, P0), color="muted", width=style.CONSTR)
    c.arrow(f(1.5, P0), f(1.5, P1), color="accent", width=style.CURVE)
    c.segment(f(1.5, P1), f(1.92, P1), color="muted", width=style.CONSTR)
    c.label(f(1.5, (P0 + P1) / 2 - 0.05), rf"\Delta P = {DP:.1f}\ \mathrm{{min}}", pos="right", color="accent")
