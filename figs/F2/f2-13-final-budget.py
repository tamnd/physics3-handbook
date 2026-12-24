"""F2, Chapter 13, fig:rpt-final-budget. The final budget of the milestone as bars, simulated readings.

The contribution u_i(g) of each input of tbl:rpt-final to the u_c of the final g of the lab of Chapter 12 (FB), in
units of 10^-3 m/s^2, largest at the top, with its share of u_c^2 in percent at the end of the bar. Inputs with a
finite number of degrees of freedom are coloured, the others grey.
"""

import math

from _f2_13b import FB, FB_NU, FB_SHARE, LG_U

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

NAMES = {"class": r"\text{tape class } (\ell, d, H)", "ell": r"\ell \text{, ends}",
         "d": r"d \text{, balance and ends}", "T0": r"T_0 \text{, scatter}", "clock": r"\text{clock}",
         "k2": r"r_\mathrm{g}^2", "cair": r"C_\mathrm{b}", "H": r"H \text{, ends and ball}",
         "t0": r"\bar{t} \text{ at } h_\mathrm{p} = 0", "t1": r"\bar{t} \text{ at } h_\mathrm{p} = 0.5\ \mathrm{m}",
         "t2": r"\bar{t} \text{ at } h_\mathrm{p} = 1\ \mathrm{m}"}
ORDER = sorted(FB, key=lambda k: -abs(FB[k][0]))
assert ORDER == ["d", "H", "class", "t1", "t0", "k2", "t2", "ell", "cair", "T0", "clock"]
assert max(1e3 * abs(u) for u, _ in FB.values()) < 8.0
assert f"{LG_U:.6f}" == "0.014313" and f"{FB_NU:.1f}" == "254.1"

ALT = ("Eleven horizontal bars of the contribution to u of g, in units of 10^-3 m/s^2, on an axis marked 0, 2, 4, 6 "
       "and 8, each named on the left and with a percentage at its end. From the top: d, balance and ends, 7.8, 30.0 "
       "percent; H, ends and ball, 5.7, 15.9 percent; tape class, 5.0, 12.4 percent; t bar at h_p = 0.5 m, 4.7, 10.8 "
       "percent, coloured; t bar at h_p = 0, 4.5, 9.8 percent, coloured; r_g squared, 4.2, 8.5 percent, coloured; t "
       "bar at h_p = 1 m, 3.9, 7.5 percent, coloured; ell, ends, 2.6, 3.3 percent; C_b, 1.6, 1.2 percent, coloured; "
       "T_0, scatter, 0.9, 0.4 percent, coloured; clock, 0.3, 0.0 percent. Above the bars: u_c = 0.014313 m/s^2 and "
       "nu_eff = 254.1.")


@figure("f2-13-final-budget", size=(FULL, 2.8), aspect="auto", alt=ALT)
def final_budget(c):
    n = len(ORDER)
    f = ph.Frame(c, (0, 9), (0, n), box=(1.9, 0, 2.6, 2.2))
    f.axes(r"u_i(g)", "", r"10^{-3}\ \mathrm{m/s^2}", "", xticks=(0, 2, 4, 6, 8), yticks=(), grid=True,
           over=(0.1, 0.0))
    for i, k in enumerate(ORDER):
        u, nu = FB[k]
        v = 1e3 * abs(u)
        y = n - 0.5 - i
        col = "muted" if math.isinf(nu) else "accent"
        c.polygon([f(0, y - 0.32), f(v, y - 0.32), f(v, y + 0.32), f(0, y + 0.32)], color=col, width=style.CONSTR,
                  fill=tint(col, 0.55 if col == "accent" else 0.75))
        c.label(f(0, y), NAMES[k], pos="left", gap=3)
        c.label(f(v, y), f"{FB_SHARE[k]:.1f}\\,\\%", pos="right", gap=2.5)
    c.label(f(4.5, n + 0.2), rf"u_\mathrm{{c}} = {LG_U:.6f}\ \mathrm{{m/s^2}}, \quad \nu_\mathrm{{eff}} = {FB_NU:.1f}",
            pos="above", gap=2)
