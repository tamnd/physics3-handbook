"""T1, Chapter 13, fig:rgs-lab-fit. The van der Waals constants of carbon dioxide from the readings of Andrews.

(a) For each of his six readings at 48.1 °C [@andrews1869], a = V^2 (RT/(V - b) - p) for b = 36, 40.7 and 46 cm3/mol.
(b) His readings at 48.1, 35.5 and 13.1 °C and the van der Waals isotherms from a = 0.348 Pa m6/mol2 and b = 40.7
cm3/mol, with the level line of the Maxwell construction at 13.1 °C. The molar volume is l/17000 of 22.263 L.
Asserted: the values of tbl:rgs-lab-a, the mean 0.348 with the smallest spread at 40.7, and 304.7 K.
"""

from _t1_13 import R, equal_areas, pvdw, rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A, B, MOLE, ATM = 0.348, 40.7, 22263.0 / 17000, 1.01325
READ = [(r["l"] * MOLE, r["air_ratio"] * ATM, r["t_co2_C"] + 273.15, r["t_nominal_C"])
        for r in rows("andrews-1869", "isotherms")]
HOT = sorted(q for q in READ if q[3] == 48.1)


def a_of(q, b):
    v, p, t, _ = q
    return (v * 1e-6) ** 2 * (R * t / ((v - b) * 1e-6) - p * 1e5)


def spread(b):
    s = [a_of(q, b) for q in HOT]
    return max(s) - min(s)


assert [round(a_of(q, 40.7), 3) for q in HOT] == [0.352, 0.342, 0.345, 0.348, 0.350, 0.352]
assert min((spread(30 + 0.1 * k), 30 + 0.1 * k) for k in range(200))[1] - 40.7 < 0.05
assert round(sum(a_of(q, B) for q in HOT) / 6, 3) == A
TK, PK = 8 * A / (27 * R * B * 1e-6), A / (27 * (B * 1e-6) ** 2) / 1e5
assert round(TK, 1) == 304.7 and round(PK, 1) == 77.8

ALT = ("(a) The constant a, from 0.30 to 0.42, against the molar volume from 80 to 310 cubic centimetres. For b of 36 "
       "the six points fall from 0.335 on the right to 0.312 on the left. For 40.7 they stay between 0.342 and "
       "0.352. For 46 they stay near 0.370 and jump to 0.407 at the densest. (b) The pressure in bar against the "
       "molar volume. The curve at 48.1 degrees Celsius runs through its six points. At 35.5 degrees the curve "
       "follows the points down to a volume near 110, and then leaves them upwards. At 13.1 degrees the level line "
       "lies at 60 bar and the points at 50.")


@figure("t1-13-lab-fit", size=(FULL, 2.8), panels=2, alt=ALT)
def lab_fit(a, b):
    f = ph.Frame(a, (60, 320), (0.30, 0.42), box=(0, 0, 2.0, 2.05))
    f.axes(r"V_\mathrm{m}", "a", r"\mathrm{cm^3/mol}", r"\mathrm{Pa\,m^6/mol^2}", xticks=[100, 200, 300],
           yticks=[0.30, 0.34, 0.38, 0.42], over=0.12)
    a.path([f(60, A), f(320, A)], color="muted", width=style.CONSTR, dash="dashed")
    for bb, col, y in ((36.0, "series1", 0.319), (40.7, "series5", 0.359), (46.0, "series2", 0.387)):
        d = [(q[0], a_of(q, bb)) for q in HOT]
        f.curve(([q[0] for q in d], [q[1] for q in d]), color=col, width=style.VECTOR)
        for q in d:
            f.point(*q, color=col, r=1.9)
        a.label(f(210, y), "b = 46" if bb == 46 else "36" if bb == 36 else "40.7", pos="right", gap=0, color=col,
                size="footnotesize")
    a.caption = "one value for all six"
    g = ph.Frame(b, (40, 320), (40, 130), box=(0, 0, 2.05, 2.05))
    g.axes(r"V_\mathrm{m}", "p", r"\mathrm{cm^3/mol}", r"\mathrm{bar}", xticks=[100, 200, 300],
           yticks=[40, 60, 80, 100, 120], over=0.12)
    for t, col in ((48.1, "series2"), (35.5, "series5"), (13.1, "series1")):
        tk = t + 273.15
        ps, vl, vg = 0, 0, 0
        if tk < TK:
            ps, vl, vg = equal_areas(tk / TK)
            ps, vl, vg = ps * PK, 3 * B * vl, 3 * B * vg
        xs = [45 + 0.5 * k for k in range(551)]
        d = [(x, ps if vl < x < vg else pvdw(tk, x * 1e-6, A, B * 1e-6) / 1e5) for x in xs]
        d = [q for q in d if 40 <= q[1] <= 130]
        g.curve(([q[0] for q in d], [q[1] for q in d]), color=col, width=style.VECTOR)
        for q in READ:
            if q[3] == t and q[0] <= 320 and 40 <= q[1] <= 130:
                g.point(q[0], q[1], color=col, r=1.6)
    for x, y, col, s in ((204, 92, "series2", r"48.1\ ^\circ\mathrm{C}"), (104, 71, "series5", "35.5"),
                         (120, 55.5, "series1", "13.1")):
        b.label(g(x, y), s, pos="right", gap=2, color=col, size="footnotesize")
    b.caption = "all with these two numbers"
