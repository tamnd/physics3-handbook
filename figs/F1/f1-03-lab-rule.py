"""F1, Chapter 3, fig:dim-lab-rule. The stopping distances of the Highway Code (data/S14/highway-code-stopping) in
feet against the speed in mph, with the curve of the rule d = v + v^2/20 and its first term d = v, dashed. The gap
between the dashed line and the curve is the braking part of the rule.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_03 import ROWS, rule_ft

assert max(abs(rule_ft(m) - ft) for m, *_, ft in ROWS) == 2

ALT = ("A graph of the stopping distance d in feet, from 0 to 350 up, against the speed v in mph, from 0 to 80 "
       "across. Six dots at 20, 30, 40, 50, 60 and 70 mph rise from 40 to 315 feet. A curve in the accent, marked "
       "d equals v plus v squared over 20, starts at zero and passes through all six dots. A dashed straight line "
       "from zero, marked d equals v, reaches 70 feet at 70 mph. A double arrow between the line and the curve at "
       "60 mph is marked braking part.")


@figure("f1-03-lab-rule", size=(WIDE, 2.6), alt=ALT)
def lab_rule(c):
    f = Frame(c, (0, 80), (0, 350), (0, 0, 3.3, 2.1))
    f.axes(xlabel="v (mph)", ylabel="d (ft)", xticks=[0, 20, 40, 60, 80], yticks=[0, 100, 200, 300])
    c.curve(f.pts([i * 0.5 for i in range(0, 157)], [rule_ft(i * 0.5) for i in range(0, 157)]), width=1.0)
    c.path([f(0, 0), f(78, 78)], color="ink", width=0.7, dash="dashed")
    for m, *_, ft in ROWS:
        f.mark(m, ft, r=2.0)
    c.label(f(48, rule_ft(48)), "d = v + v^{2}/20", pos="above left", gap=6, color="accent")
    c.label(f(70, 70), "d = v", pos="below", gap=4)
    c.arrow(f(60, 62), f(60, rule_ft(60) - 8), color="muted", width=0.5, both=True)
    c.text(f(61, 150), "braking part", pos="right", gap=2)
