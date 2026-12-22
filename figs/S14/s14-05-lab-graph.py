"""S14, Chapter 5, fig:tdm-lab-graph. The range of the marble of lab:tdm-table-launch against the start height h on the
ramp, from a table 0.762 m high (SIMULATED readings, simulate_lab of _s14_05b: true launch speeds 0.53, 0.75, 0.92 and
1.06 m/s, a normal scatter of 0.01 m/s on each speed and of 0.003 m on each landing mark, default_rng(505)).

Open circles: the predicted range R = v sqrt(2H/g) from each mean speed, with error bars of 0.79 cm (the largest half
range of the speeds, 0.020 m/s, times the fall time 0.3941 s). Dots: the mean measured range, with error bars of
0.70 cm (the largest half range of the landing marks), drawn 0.15 cm to the right so that the two sets do not cover
each other.
"""

from _s14_05b import LAB_DPRED, LAB_DR, LAB_PRED, LAB_RAMP_CM, LAB_RM

from phb.figlib import figure
from phb.figlib import physics as ph

PRED = [100 * r for r in LAB_PRED]
MEAS = [100 * r for r in LAB_RM]
EP, EM = 100 * LAB_DPRED, 100 * LAB_DR
SHIFT = 0.15
assert " ".join(f"{r:.2f}" for r in PRED) == "20.76 29.30 36.66 41.91"
assert " ".join(f"{r:.2f}" for r in MEAS) == "21.03 29.07 36.27 41.80"
assert f"{EP:.2f} {EM:.2f}" == "0.79 0.70"

ALT = ("A graph of the range R in centimetres, from 0 to 50, against the start height h on the ramp in "
       "centimetres, from 0 to 9. At h = 2, 4, 6 and 8 cm an open circle and a dot just to its right sit close "
       "together, each with a short vertical error bar. The open circles are at 20.8, 29.3, 36.7 and 41.9 cm, and "
       "the dots at 21.0, 29.1, 36.3 and 41.8 cm. The error bars of each pair overlap. A key in the upper left "
       "marks the open circles as predicted and the dots as measured.")


@figure("s14-05-lab-graph", size=(5.1, 2.6), aspect="auto", alt=ALT)
def lab_graph(c):
    f = ph.Frame(c, (0, 9), (0, 50))
    f.axes("h", "R", "cm", "cm", xticks=[0, 2, 4, 6, 8], yticks=[0, 10, 20, 30, 40, 50], over=(0.3, 2.0))
    f.errorbars(LAB_RAMP_CM, PRED, yerr=EP, hollow=True, r=2.2)
    f.errorbars([h + SHIFT for h in LAB_RAMP_CM], MEAS, yerr=EM, r=2.2)
    # the key
    c.point(f(0.6, 46), hollow=True, r=2.2)
    c.text(f(0.6, 46), "predicted", pos="right", gap=5)
    c.point(f(0.6, 40), r=2.2)
    c.text(f(0.6, 40), "measured", pos="right", gap=5)
