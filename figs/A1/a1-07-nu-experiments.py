"""A1, Chapter 7, fig:str-nu-experiments. What the detectors of solar neutrinos measured, as a fraction of what the
model of the Sun predicts for each (B16-GS98, vinyoles2017), from data/A1/solar-neutrinos
(solar-neutrino-experiments.csv): Homestake (cleveland1998), GALLEX with GNO (altmann2005), SAGE (abdurashitov2009),
Kamiokande (fukuda1996), Super-Kamiokande (hosaka2006) and SNO (ahmad2002), whose charged-current reaction sees only
electron neutrinos and whose neutral-current reaction sees all three kinds. The bars join the statistical and the
systematic errors in quadrature (the mean of the upper and lower error where they differ); the grey band of each row
is the error of the prediction.

The program checks the numbers of the text: Homestake saw a third of the prediction (2.56 SNU against 7.9), every
detector of electron neutrinos saw between a third and a half or so, and SNO saw the whole flux of boron-8 by the
neutral current, 0.93 of the prediction, within its errors.
"""

import math
import os

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _a1_07 import ROOT, rows

EXP = {(d["experiment"], d["quantity"]): d
       for d in rows(os.path.join(ROOT, "data", "A1", "solar-neutrinos", "extract", "solar-neutrino-experiments.csv"))}

ROWS = [("Homestake (chlorine)", ("Homestake", "capture rate")),
        ("GALLEX and GNO (gallium)", ("GALLEX+GNO", "capture rate")),
        ("SAGE (gallium)", ("SAGE", "capture rate")),
        ("Kamiokande (water)", ("Kamiokande II+III", "8B flux")),
        ("Super-Kamiokande (water)", ("Super-Kamiokande I", "8B flux")),
        ("SNO, electron neutrinos", ("SNO CC", "8B flux")),
        ("SNO, all three kinds", ("SNO NC", "8B flux (all active flavours)"))]


def ratio(d):
    stat = (d["stat_plus"] + d["stat_minus"]) / 2
    syst = (d["syst_plus"] + d["syst_minus"]) / 2
    p = d["pred_b16_gs98"]
    return d["value"] / p, math.hypot(stat, syst) / p, d["pred_b16_gs98_unc"] / p


DATA = [(name, *ratio(EXP[key])) for name, key in ROWS]
H = EXP[("Homestake", "capture rate")]
assert H["value"] == 2.56 and round(H["pred_b16_gs98"], 1) == 7.9 and round(DATA[0][1], 2) == 0.33
assert all(0.3 <= r < 0.6 for _, r, _, _ in DATA[:6])
NC = DATA[6]
assert round(NC[1], 2) == 0.93 and abs(NC[1] - 1) < math.hypot(NC[2], NC[3])

ALT = ("Seven rows, one for each measurement, with a dot and a horizontal error bar on a scale of the measured "
       "flux over the predicted flux, from 0 to 1.2. A dashed vertical line at 1 is the prediction. Homestake sits "
       "at 0.33, the two gallium experiments near 0.55 and 0.52, Kamiokande at 0.51, Super-Kamiokande at 0.43 and "
       "SNO for electron neutrinos at 0.32. The last row, SNO for all three kinds of neutrino, sits at 0.93, on the "
       "prediction within its errors.")


@figure("a1-07-nu-experiments", size=(FULL, 2.4), aspect="auto", alt=ALT)
def nu_experiments(c):
    n = len(DATA)
    f = ph.Frame(c, (0.0, 1.2), (-0.6, n - 0.4), box=(2.2, 0, 5.4, 2.8))
    f.axes("", "", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2], yticks=[], grid=False)
    c.label(f(1.2, -0.6) + (0.25, 0), r"\Phi / \Phi_\mathrm{model}", pos="right", gap=3)
    for j, (name, r, err, pred) in enumerate(DATA):
        y = n - 1 - j
        c.region([f(1 - pred, y - 0.3), f(1 + pred, y - 0.3), f(1 + pred, y + 0.3), f(1 - pred, y + 0.3)],
                 color="muted", k=0.7)
        f.errorbars([r], [y], xerr=[err], color="accent" if j == n - 1 else "ink")
        c.text(f(0, y), name, pos="left", gap=6)
    c.path([f(1.0, -0.6), f(1.0, n - 0.4)], color="ink", width=style.CTRL, dash="dashed")
    c.text(f(1.0, n - 0.4), "prediction", pos="above", gap=2)
