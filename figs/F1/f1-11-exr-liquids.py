"""F1, Chapter 11, fig:phe-exr-liquids. The mass of one drop from the tip of lab:phe-drop-mass for three liquids,
with bars of one standard error, for exr:phe-alcohol: water and soapy water from the simulated readings
(_f1_11.LAB_W, LAB_S), and rubbing alcohol from three made-up runs (_f1_11.EXR_ALC).
"""

from phb.figlib import WIDE, figure, style

from _f1_01 import Frame
from _f1_11 import EXR_ALC, LAB_N, LAB_S, LAB_W, mean_se

ALT = ("A graph of the mass of one drop in milligrams, from 0 to 45 up, for three liquids side by side, marked "
       "simulated. Water is at 37.6 mg, soapy water at 16.0 mg and rubbing alcohol at 12.0 mg. Each dot is the mean "
       "of three runs, with a bar of one standard error, shorter than the dot is wide. Three small open circles "
       "beside each dot give the three runs.")


@figure("f1-11-exr-liquids", size=(WIDE, 2.5), alt=ALT)
def exr_liquids(c):
    f = Frame(c, (0.4, 3.6), (0.0, 45.0), (0.55, 0.35, 3.75, 2.1))
    f.axes(ylabel=r"$m$ (mg)", yticks=[0, 10, 20, 30, 40], yticklabels=["0", "10", "20", "30", "40"])
    for i, (words, runs) in enumerate((("water", LAB_W), ("soapy water", LAB_S), ("rubbing alcohol", EXR_ALC))):
        x = i + 1
        m, _, se = mean_se(runs)
        y, e = m / LAB_N * 1e3, se / LAB_N * 1e3
        p, q = f(x, y - e), f(x, y + e)
        c.path([p, q], color="ink", width=style.CTRL)
        for v in (p, q):
            c.path([(v[0] - 0.03, v[1]), (v[0] + 0.03, v[1])], color="ink", width=style.CTRL)
        f.mark(x, y, r=2.2)
        for r in runs:
            f.mark(x + 0.18, r / LAB_N * 1e3, hollow=True, r=1.4)
        c.text(f(x, 0), words, pos="below", gap=4)
        c.text(f(x, y), f"{y:.1f} mg", pos="above", gap=8)
    c.text(f(3.6, 45), "simulated", pos="below left", gap=6, color="mutedtext")   # top right, clear of the labels
