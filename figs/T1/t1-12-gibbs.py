"""T1, Chapter 12, fig:phs-gibbs. The chemical potential of liquid water and of its vapour against the temperature.

From the rows of data/T1/nist-webbook-fluids/extract/water-saturation.csv, one each kelvin from 323.15 K to
403.15 K, by mu_liq and mu_vap of _t1_12: on the line both equal M (h_l - T s_l), counted from the reference of the
data; off the line the liquid moves by M v_l (p - p_s) and the vapour, as an ideal gas, by R T ln(p/p_s)
(eq:phs-mu-gas). The liquid is drawn at 101.325 kPa; at 33.7 kPa it lies within 2 J/mol of that line. The vapour is
solid at 101.325 kPa and dashed at 33.7 kPa [@west1983]. Each crossing is found by a straight line between the rows
where the difference changes its sign. Asserted: the crossings, 99.97 °C and 71.8 °C, the shift of the liquid,
less than 2 J/mol, and the value of ex:phs-steam-table at 373.15 K, -1.236 kJ/mol on the line.
"""

from _t1_12 import P_EVEREST, mu_liq, mu_sat, mu_vap

from phb.figlib import figure, style
from phb.figlib import physics as ph

TS = [323.15 + k for k in range(81)]
assert round(mu_sat(373.15) / 1e3, 3) == -1.236
assert max(abs(mu_liq(t, 101325.0) - mu_liq(t, P_EVEREST)) for t in TS) < 2.0


def crossing(p):
    d = [mu_vap(t, p) - mu_liq(t, p) for t in TS]
    for k in range(len(TS) - 1):
        if d[k] > 0 >= d[k + 1]:
            return TS[k] + d[k] / (d[k] - d[k + 1]) - 273.15
    raise ValueError(p)


X1, X2 = crossing(101325.0), crossing(P_EVEREST)
assert round(X1, 2) == 99.97 and round(X2, 1) == 71.8

ALT = ("A graph of the chemical potential in kilojoules per mole against the temperature, from 50 to 130 degrees "
       "Celsius. The line of the liquid falls slowly, from about minus 0.3 to minus 2.0. The solid line of the "
       "vapour at 101.325 kilopascals falls steeply, from about plus 5.3 to minus 5.3, and crosses the line of the "
       "liquid at 99.97 degrees. The dashed line of the vapour at 33.7 kilopascals runs about 3 kilojoules per "
       "mole lower, falls in the same way, and crosses the line of the liquid at 71.8 degrees. Both crossings are "
       "marked with dots and with dotted lines down to the axis.")


@figure("t1-12-gibbs", size=(4.6, 2.6), alt=ALT)
def gibbs(c):
    f = ph.Frame(c, (50, 130), (-10, 6), box=(0, 0, 3.6, 2.2))
    f.axes(r"\theta", r"\mu", r"^\circ\mathrm{C}", r"\mathrm{kJ/mol}", xticks=[50, 70, 90, 110, 130],
           yticks=[-10, -5, 0, 5], grid=True, over=0.15)
    xs = [t - 273.15 for t in TS]
    f.curve((xs, [mu_liq(t, 101325.0) / 1e3 for t in TS]), color="series1")
    f.curve((xs, [mu_vap(t, 101325.0) / 1e3 for t in TS]), color="series5")
    f.curve((xs, [mu_vap(t, P_EVEREST) / 1e3 for t in TS]), color="series5", dash="dashed")
    for x, p in ((X1, 101325.0), (X2, P_EVEREST)):
        t0 = 273.15 + x - (x % 1.0)
        y = (mu_liq(t0, p) + (x % 1.0) * (mu_liq(t0 + 1, p) - mu_liq(t0, p))) / 1e3
        c.path([f(x, -10), f(x, y)], color="muted", width=style.CONSTR, dash="dotted")
        f.point(x, y, r=2.0)
    c.label(f(X1, -10), r"99.97", pos="above right", gap=2, size="footnotesize")
    c.label(f(X2, -10), r"71.8", pos="above right", gap=2, size="footnotesize")
    c.text(f(128, mu_liq(401.15, 101325.0) / 1e3), "liquid", pos="above left", gap=3, color="series1")
    c.label(f(56, mu_vap(329.15, 101325.0) / 1e3), r"101.325\,\mathrm{kPa}", pos="above right", gap=3, color="series5")
    c.label(f(84, mu_vap(357.15, P_EVEREST) / 1e3), r"33.7\,\mathrm{kPa}", pos="below left", gap=3, color="series5")
    c.text(f(112, 3.5), "vapour", pos="center", color="series5")
