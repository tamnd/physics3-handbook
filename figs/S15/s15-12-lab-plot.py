"""S15, Chapter 12, fig:amo-lab-plot (sec:amo-chair-lab). The simulated phyphox trace of run 1 with bottles of
tbl:amo-lab-readings: omega_z against t, one reading every 0.1 s from the let-go. The chair slows a little by
friction with the arms out, jumps up when the bottles come in at 4.0 s, slows a little faster, and drops when they
go out at 9.0 s (LAB_* of _s15_12d.py, the model CH_*). The two larger dots are the readings of the table, 0.1 s
before and 0.1 s after the pull.
"""

from _s15_12d import CH_PULL, LAB_T_IN, LAB_T_OUT, LAB_TRACE, LAB_TS, LAB_WITH

from phb.figlib import figure, style
from phb.figlib import physics as ph

T_B = round(LAB_T_IN - 0.1, 1)
T_A = round(LAB_T_IN + CH_PULL + 0.1, 1)
W_B = LAB_TRACE[LAB_TS.index(T_B)]
W_A = LAB_TRACE[LAB_TS.index(T_A)]
assert (W_B, W_A) == LAB_WITH[0] and LAB_TS[-1] == 14.0 and max(LAB_TRACE) < 3.0 and min(LAB_TRACE) > 1.0

ALT = ("A graph of the angular velocity omega z in radians per second, from 0 to 3, against the time t in seconds, "
       "from 0 to 14. A wobbly line of simulated readings starts near 1.5 and falls a little until 4 seconds. There "
       "it jumps up to about 2.3 in less than a second, and falls a little faster until 9 seconds. There it drops "
       "back to about 1.3 and falls a little more until 14 seconds. Labels above the three parts read arms out, arms "
       "in and arms out. Two larger dots mark the readings immediately before and immediately after the first jump.")


@figure("s15-12-lab-plot", size=(3.6, 1.9), alt=ALT)
def lab_plot(c):
    f = ph.Frame(c, (0, 14), (0, 3), box=(0, 0, 2.9, 1.45))
    f.axes("t", r"\omega_z", "s", "rad/s", xticks=[0, 2, 4, 6, 8, 10, 12, 14], yticks=[0, 1, 2, 3],
           over=(0.15, 0.12))
    c.path([tuple(p) for p in f.pts(LAB_TS, LAB_TRACE)], color="accent", width=style.CTRL)
    f.point(T_B, W_B, r=2.0)
    f.point(T_A, W_A, r=2.0)
    c.text(f(2.0, 1.95), "arms out", pos="above")
    c.text(f(6.8, 2.6), "arms in", pos="above")
    c.text(f(11.6, 1.7), "arms out", pos="above")
