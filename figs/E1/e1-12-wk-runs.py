"""E1, Chapter 12, fig:mxw-wk-runs. The five runs of Weber and Kohlrausch (1856): E/tau = 2 x (the printed
E/(2 tau)) for each run, computed from the printed E and tau in data/E1/weber-kohlrausch1856/extract/runs.csv, in
units of 1e8 m/s (1 mm/s = 1e-3 m/s). The authors give no uncertainty for one run. Their mean 3.108 with its
standard error 0.044 (standard deviation 0.098 over the root of 5) is drawn at the right. The dashed line is
c = 2.998e8 m/s."""

import math
import os

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, "..", "..", "data", "E1", "weber-kohlrausch1856", "extract", "runs.csv")
C = 2.99792458

ALT = ("A graph of the ratio of the units, in units of 10 to the 8 metres per second, for the five runs of Weber "
       "and Kohlrausch. The five dots lie between 3.0 and 3.23 and scatter by a few percent. At the right a dot "
       "for the mean, 3.11, has an error bar of 0.04 each way. A dashed horizontal line at 3.00 marks today's "
       "speed of light; it lies below the error bar of the mean, and only run 4 sits on it.")


def ratios():
    t = ph.read_table(RUNS)
    return [e / tau * 1e-3 / 1e8 for e, tau in zip(t["E_esu_mm_mg"], t["tau_s"], strict=True)]


@figure("e1-12-wk-runs", size=(WIDE, 2.3), alt=ALT)
def wk_runs(c):
    r = ratios()
    n = len(r)
    mean = sum(r) / n
    sd = math.sqrt(sum((x - mean) ** 2 for x in r) / (n - 1))
    se = sd / math.sqrt(n)
    f = ph.Frame(c, (0.4, 7.2), (2.9, 3.3), box=(0, 0, 5.0, 2.6))
    f.axes(r"\text{run}", r"E/\tau", yunit=r"10^{8}\,\mathrm{m/s}", xticks=[1, 2, 3, 4, 5, 6.5],
           xticklabels=["1", "2", "3", "4", "5", r"\text{mean}"], yticks=[2.9, 3.0, 3.1, 3.2, 3.3], grid=False)
    c.path([f(0.4, C), f(7.2, C)], color="muted", width=style.VECTOR, dash="dashed")
    c.label(f(7.2, C), "c", pos="below left", color="mutedtext")
    f.errorbars(list(range(1, n + 1)), r, color="ink")
    f.errorbars([6.5], [mean], [se], color="accent")
