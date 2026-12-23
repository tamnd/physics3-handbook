"""T1, Chapter 9, fig:frg-cycle. The vapour-compression cycle of an ideal isobutane fridge.

The states come from cycle() of _t1_09, on the NIST saturation table of isobutane [@lemmon2026], between -25 °C in
the box and 40 °C behind the fridge, as in tbl:frg-states. (a) The loop, not to scale: the evaporator in the box
takes the heat Q_c, the compressor takes the work W_in, the condenser gives the heat Q_h to the kitchen, and the
throttle drops the pressure. The fluid flows from 1 to 2 to 3 to 4 and back to 1. (b) The same cycle on a T-s
diagram, with the saturation curve of the table, left open at its last row, 403.15 K, since the critical point near
407.8 K is not in the table: 4 to 1 boils at T_c, 1 to 2 is the isentropic compression, 2 to 3 condenses at T_h, and
the throttle 3 to 4 is dashed, since it is not reversible and has no line of states. The shaded area under 4 to 1 is
T_c (s1 - s4), the heat taken from the box. Asserted: the states of tbl:frg-states, the coefficient 2.75, and that
the shaded area is q_c = h1 - h4.
"""

from _t1_09 import INSIDE, cycle, isobutane

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

TAB = isobutane()
TC, TH = 248.15, 313.15
ST = cycle(TAB, TC, TH)
assert [round(x["h"], 2) for x in ST] == [520.99, 602.70, 296.28, 296.28]
assert [round(x["s"], 4) for x in ST] == [2.3048, 2.3048, 1.3263, 1.3993]
assert [round(x["x"], 3) for x in ST] == [1.0, 0.984, 0.0, 0.403]
QC, W = ST[0]["h"] - ST[3]["h"], ST[1]["h"] - ST[0]["h"]
assert round(QC / W, 2) == 2.75 and abs(TC * (ST[0]["s"] - ST[3]["s"]) - QC) < 0.05
TS = sorted(TAB)

ALT = ("Two panels. (a) A rectangular loop of pipe, not to scale. Along the bottom a coil, the evaporator, sits in "
       "the cold box at minus 25 degrees Celsius, and an arrow Q c comes into it from the box. On the right a circle, "
       "the compressor, takes in the work W in. Along the top a second coil, the condenser at 40 degrees, gives an "
       "arrow Q h up to the kitchen. On the left a narrow throttle. Arrows show the fluid going round from 1 at the "
       "bottom right to 2 at the top right, 3 at the top left and 4 at the bottom left. (b) A graph of the "
       "temperature, from 0 to 420 kelvins, against the specific entropy, from 0 to 2.6 kilojoules per kilogram "
       "kelvin. A curve shaped like a dome rises from the left to about 403 kelvins, where it is left open, and "
       "falls on the right. "
       "The cycle runs along a level line at 248 kelvins from 4 to 1, straight up from 1 to 2 at 313 kelvins, along "
       "a level line back to 3 on the left side of the dome, and down a dashed line to 4. The area under the line "
       "from 4 to 1, down to zero, is shaded.")


def coil(c, x0, x1, y, n=10, h=0.08):
    """A zigzag coil along y from x0 to x1."""
    c.path([(x0 + (x1 - x0) * k / n, y + (h if k % 2 else -h) * (0 < k < n)) for k in range(n + 1)],
           color="ink", width=style.CURVE)


@figure("t1-09-cycle", size=(FULL, 2.7), panels=2, share=False, alt=ALT)
def cycle_fig(a, b):
    # (a) the loop
    a.rounded_rect(0.25, -0.9, 1.75, 0.45, 0.05, fill=INSIDE, color="ink", width=style.CTRL)
    a.path([(0.5, 0), (0, 0), (0, 0.65)], color="ink", width=style.CURVE)
    a.path([(0, 0.95), (0, 1.6), (0.5, 1.6)], color="ink", width=style.CURVE)
    a.path([(1.5, 1.6), (2, 1.6), (2, 1.0)], color="ink", width=style.CURVE)
    a.path([(2, 0.6), (2, 0), (1.5, 0)], color="ink", width=style.CURVE)
    coil(a, 0.5, 1.5, 0.0)
    coil(a, 0.5, 1.5, 1.6)
    # the throttle: two wedges that close the pipe to a slit
    a.polygon([(-0.12, 0.65), (0.12, 0.65), (0.02, 0.8), (-0.02, 0.8)], fill="white", color="ink",
              width=style.VECTOR)
    a.polygon([(-0.12, 0.95), (0.12, 0.95), (0.02, 0.8), (-0.02, 0.8)], fill="white", color="ink",
              width=style.VECTOR)
    a.circle((2, 0.8), 0.2, color="ink", width=style.CURVE, fill="white")
    a.polygon([(1.88, 0.68), (2.12, 0.72), (2.12, 0.88), (1.88, 0.92)], color="ink", width=style.CTRL)
    for p, q in (((0.15, 0), (0.35, 0)), ((2, 0.2), (2, 0.4)), ((1.85, 1.6), (1.65, 1.6)), ((0, 1.4), (0, 1.2))):
        a.path([p, q], color="ink", width=style.CURVE, arrow="->")
    for p, n, pos in (((2, 0), "1", "below right"), ((2, 1.6), "2", "above right"), ((0, 1.6), "3", "above left"),
                      ((0, 0), "4", "below left")):
        a.point(p, r=1.6)
        a.label(p, n, pos=pos, gap=3)
    a.arrow((1.5, -0.72), (1.5, -0.12), color="series1", width=style.CURVE)
    a.label((1.5, -0.66), r"Q_\mathrm{c}", pos="right", gap=3)
    a.arrow((1.0, 1.72), (1.0, 2.25), color="series5", width=style.CURVE)
    a.label((1.0, 2.05), r"Q_\mathrm{h}", pos="right", gap=3)
    a.arrow((2.7, 0.8), (2.24, 0.8), color="muted", width=style.CURVE)
    a.label((2.5, 0.8), r"W_\mathrm{in}", pos="above", gap=3)
    a.text((1.0, 0.1), "evaporator", pos="above", gap=0)
    a.text((0.32, -0.5), "box", pos="above right", gap=0)
    a.label((0.32, -0.8), r"-25\,^\circ\mathrm{C}", pos="above right", gap=0)
    a.text((1.0, 1.5), "condenser", pos="below", gap=0)
    a.label((1.0, 1.2), r"40\,^\circ\mathrm{C}", pos="below", gap=0)
    a.text((0, 0.8), "throttle", pos="left", gap=6)
    a.text((2.22, 0.62), "compressor", pos="below right", gap=0)
    a.caption = "the loop"
    # (b) the T-s diagram
    f = ph.Frame(b, (0, 2.6), (0, 420), box=(0, 0, 2.0, 2.0))
    f.axes("s", "T", r"\mathrm{kJ/(kg\,K)}", "K", xticks=[0, 1, 2], yticks=[0, 100, 200, 300, 400], grid=True,
           over=0.12)
    for side in ("s_l", "s_v"):
        b.path([f(TAB[t][side], t) for t in TS], color="muted", width=style.VECTOR)
    s1, s4 = ST[0]["s"], ST[3]["s"]
    b.polygon([f(s4, 0), f(s1, 0), f(s1, TC), f(s4, TC)], fill=tint("series1", 0.75), color=None)
    b.path([f(s4, TC), f(s1, TC), f(s1, TH), f(ST[2]["s"], TH)], color="series5", width=style.CURVE)
    b.path([f(ST[2]["s"], TH), f(s4, TC)], color="series5", width=style.VECTOR, dash="dashed")
    for x, n, pos in zip(ST, "1234", ("above left", "above right", "above left", "below left")):
        f.point(x["s"], x["T"], color="series5", r=1.6)
        b.label(f(x["s"], x["T"]), n, pos=pos, gap=3)
    b.label(f(0.5 * (s1 + s4), 110), r"q_\mathrm{c}", pos="center")
    b.caption = "temperature and entropy"
