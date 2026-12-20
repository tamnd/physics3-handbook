"""M2, Chapter 3, fig:rsn-millennium. The effective damping of three lateral modes of the Millennium Bridge against
the number of walkers on the span. A model from the values of the data set millennium-bridge, not a record of sway.

The damping ratio gamma_eff/2 omega0 = c (1 - N/N_L) (@eq:rsn-walkers-damping), with N_L = 8 pi c f M / b_w
(@eq:rsn-walkers-limit) [@dallard2001], the damping ratio c = b/b_c = 0.7 % (the measured 0.6 to 0.8 %),
b_w = 300 N s/m, and the frequency and modal mass of each mode from Table 3 of the paper: CL1 0.48 Hz and 128 t
(the low end of the measured 128 to 130 t), SL1 0.80 Hz and 160 t, NL1 1.03 Hz and 113 t (from the analysis; no
measured value). N_L = 36, 75 and 68. The dashed line marks the onset of the sway on the north span in the crowd test
of December 2000, at about 165 walkers [@strogatz2005; @belykh2017].
"""

import csv
import os

from _m2_03b import C_MB, MB, n_limit

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ROWS = {r["mode"]: r for r in csv.DictReader(open(os.path.join(MB, "modes.csv")))}
MODES = []
for name in ("CL1", "SL1", "NL1"):
    r = ROWS[name]
    m_t = float(r["m_meas_lo_t"] or r["m_anal_t"])
    MODES.append((name, float(r["f_meas_hz"]), m_t * 1e3))
NL = [n_limit(f, m) for _, f, m in MODES]
assert [round(x) for x in NL] == [36, 75, 68]

ALT = ("A model graph of the effective damping ratio in per cent, from minus 1 to 1, against the number of "
       "walkers on the span, from 0 to 200, for three sideways modes of the Millennium Bridge. Each mode starts "
       "at 0.7 per cent with no walkers and falls along a straight line. The line of the first central mode "
       "crosses zero at 36 walkers, the north mode at 68 and the south mode at 75. Below zero, in a shaded "
       "region, a sway grows by itself. A dashed vertical line at 165 walkers marks where the sway of the north "
       "span took off in a crowd test.")


@figure("m2-03-millennium", size=(FULL, 2.6), alt=ALT)
def millennium(c):
    f = ph.Frame(c, (0, 200), (-1.0, 1.0), box=(0, 0, 8.4, 3.2))
    c.region([f(0, -1.0), f(200, -1.0), f(200, 0), f(0, 0)], color="series3", k=0.88)
    f.axes(r"N", r"\gamma_\mathrm{eff}/2\omega_0", yunit="\\%", xticks=[0, 50, 100, 150, 200],
           yticks=[-1, -0.5, 0, 0.5, 1], over=0.2)
    c.segment(f(0, 0), f(200, 0), color="ink", width=style.CTRL)
    for i, ((name, _, _), nl) in enumerate(zip(MODES, NL, strict=True)):
        col = f"series{i + 1}"
        f.curve(lambda n, nl=nl: 100 * C_MB * (1 - n / nl), 0, min(200, 2.4 * nl), color=col)
        f.point(nl, 0, color=col, r=2.2)
        c.label(f(nl, 0), rf"{round(nl)}", pos="above right" if i != 2 else "below left", color=col, gap=2)
        n_lab = 0.55 * nl if i != 2 else 1.2 * nl
        c.text(f(n_lab, 100 * C_MB * (1 - n_lab / nl)), name, pos="below left" if i != 2 else "above right",
               color=col)
    c.segment(f(165, -1.0), f(165, 1.0), color="muted", width=style.CTRL, dash="dashed")
    c.text(f(165, 0.85), "test, north span", pos="left", size="small")
    c.text(f(120, -0.85), "the sway grows", pos="center", color="series3")
