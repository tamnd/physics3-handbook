"""M1, Chapter 9, fig:turntable-walker. A person of 50 kg walks at u = 1.0 m/s along the edge of a turntable (uniform
disc, 200 kg, R = 1.5 m) that starts at rest. Total L = 0 gives omega = -m R u / (I + m R^2) = -0.222 rad/s, and the
walker moves at 0.667 m/s relative to the ground (ex:turntable-walker). Panel (b) plots the angles turned in one lap
relative to the table, in turns."""

import math

from phb.figlib import FULL, figure, style

from _m1_09 import Frame, disc_top, person_top, turn_arrow

M, R, U, MD = 50.0, 1.5, 1.0, 200.0
I = MD * R * R / 2
W_T = -M * R * U / (I + M * R * R)
V_W = U + W_T * R
T_LAP = 2 * math.pi * R / U
assert round(W_T, 3) == -0.222 and round(V_W, 3) == 0.667
assert abs(M * R * V_W + I * W_T) < 1e-12

ALT = ("Two panels. Left: a turntable seen from above, a disc with spokes. A person stands on its edge at the top "
       "and walks counterclockwise, with an arrow u. A curved arrow inside the disc shows that the table turns "
       "clockwise. Right: a graph of the angle turned against time for one lap of the walker relative to the "
       "table, 9.4 seconds. The angle of the walker rises to two thirds of a turn, and the angle of the table falls "
       "to minus one third of a turn.")


@figure("m1-09-turntable-walker", size=(FULL, 2.4), panels=2, ratios=(1, 1.5), share=False, alt=ALT)
def walker(a, b):
    disc_top(a, (0, 0), R, color="muted", k=0.8, spokes=8)
    a.circle((0, 0), 0.08, color="ink", width=style.CTRL, fill="white")
    person_top(a, (0, R), 180, arms=0.32, body=0.16)
    a.arrow((-0.25, R + 0.28), (-1.05, R + 0.05), color="accent", width=style.CURVE, label=r"u", pos="above")
    turn_arrow(a, (0, 0), 0.85, 330, 210, color="ink")
    a.label((0.0, -0.85), r"\omega", pos="below")
    a.caption = "seen from above"
    f = Frame(b, (0, 10), (-0.45, 0.8), (0, 0, 4.6, 3.0))
    f.axes(xlabel=r"t\ (\mathrm{s})", ylabel=r"\theta\ (\mathrm{turns})", xticks=[0, 2, 4, 6, 8, 10],
           yticks=[-1 / 3, 0, 1 / 3, 2 / 3], yticklabels=[r"-\tfrac13", "0", r"\tfrac13", r"\tfrac23"],
           xat=0.0)
    ts = [T_LAP * k / 100 for k in range(101)]
    b.curve(f.pts(ts, [V_W / R * t / (2 * math.pi) for t in ts]), color="accent")
    b.curve(f.pts(ts, [W_T * t / (2 * math.pi) for t in ts]), color="ink")
    b.text(f(5.2, V_W / R * 5.2 / (2 * math.pi)), "walker", pos="above left", color="accent")
    b.text(f(5.2, W_T * 5.2 / (2 * math.pi)), "table", pos="below left")
    b.helper(f(T_LAP, -0.45), f(T_LAP, 0.8))
    b.label(f(T_LAP, 0.8), r"9.4\ \mathrm{s}", pos="above", size="footnotesize")
    b.caption = "the angles relative to the ground"
