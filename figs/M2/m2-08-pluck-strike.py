"""M2, Chapter 8, fig:stw-pluck-strike. The shares of the energy in the modes n = 1..16 at d = L/7: (a) a pluck,
E_n/E = 2 sin^2(n theta)/(n^2 theta (pi - theta)) with theta = pi/7 (eq:stw-energy-share); (b) a narrow strike,
E_n proportional to sin^2(n theta), shown as shares of the energy in these 16 modes. Open circles at n = 7, 14."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TH = np.pi / 7

ALT = ("Two bar charts of the share of the energy in each of the first 16 modes, for a string excited at one seventh "
       "of its length. For the pluck the first mode holds about a third of the energy and the shares fall fast. For the "
       "narrow strike the shares rise and fall in a repeating pattern and do not fall with n. In both, the modes 7 "
       "and 14 are missing and marked with open circles.")


@figure("m2-08-pluck-strike", size=(FULL, 2.1), panels=2, cols=2, alt=ALT)
def pluck_strike(a, b):
    n = np.arange(1, 17)
    pl = 2 * np.sin(n * TH) ** 2 / (n ** 2 * TH * (np.pi - TH))
    st = np.sin(n * TH) ** 2
    st = st / st.sum()
    m = np.arange(1, 200001)
    assert abs((2 * np.sin(m * TH) ** 2 / (m ** 2 * TH * (np.pi - TH))).sum() - 1) < 1e-4
    for c, sh, top, ticks, cap in ((a, pl, 0.36, [0, 0.1, 0.2, 0.3], "a pluck"), (b, st, 0.15, [0, 0.05, 0.1],
                                                                              "a narrow strike")):
        fr = ph.Frame(c, (0, 16.8), (0, top), box=(0, 0, 4, 2))
        fr.axes("n", "E_n/E", xticks=[1, 7, 14], yticks=ticks)
        for k, v in zip(n, sh):
            if v < 1e-12:
                fr.point(k, 0, hollow=True, r=2.0)
            else:
                c.polygon([fr(k - 0.32, 0), fr(k + 0.32, 0), fr(k + 0.32, v), fr(k - 0.32, v)],
                          fill="accent" if c is a else "ink", color=None)
        c.caption = cap
