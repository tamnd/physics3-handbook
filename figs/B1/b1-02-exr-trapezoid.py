"""B1, Chapter 2, fig:jmp-exr-trapezoid, for exr:jmp-trapezoid. A model force plate record of a squat jump of a
person of 60 kg, made of straight lines: the ground force starts at the weight, rises to 1400 N at 0.10 s, stays
there to 0.25 s and falls to zero at take-off, at 0.32 s. The asserts check the impulse, the take-off speed, the
height, the largest speed and its time, and the mean force that the solution prints."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

G, M, F1 = 9.81, 60.0, 1400.0
W = M * G
T1, T2, TP = 0.10, 0.25, 0.32
PTS = [(0.0, W), (T1, F1), (T2, F1), (TP, 0.0)]
J = (W + F1) / 2 * T1 + F1 * (T2 - T1) + F1 * (TP - T2) / 2     # the impulse of the ground force
V0 = (J - W * TP) / M
H = V0 * V0 / (2 * G)
T_CROSS = T2 + (TP - T2) * (1 - W / F1)                        # the force falls through the weight
V_MAX = ((W + F1) / 2 * T1 + F1 * (T2 - T1) + (F1 + W) / 2 * (T_CROSS - T2) - W * T_CROSS) / M

assert abs(J - 358.4) < 0.05 and abs(J - W * TP - 170.1) < 0.05
assert abs(V0 - 2.835) < 5e-4 and abs(H - 0.410) < 5e-4
assert abs(T_CROSS - 0.2906) < 5e-5 and abs(V_MAX - 2.979) < 5e-4
assert abs(J / TP / W - 1.90) < 5e-3

ALT = ("A graph of the ground force F_N in newtons, from 0 to 1600, against the time t in seconds, from 0 to 0.35. "
       "The force starts at 589 newtons at time 0, rises on a straight line to 1400 newtons at 0.10 seconds, stays "
       "level to 0.25 seconds and falls on a straight line to 0 at 0.32 seconds. A dashed level line marks the "
       "weight, 589 newtons.")


@figure("b1-02-exr-trapezoid", size=(3.8, 2.1), aspect="auto", alt=ALT)
def trapezoid(c):
    ph.plot_frame(c, 0, 0.35, 0, 1600, x="t", xunit="s", y="F_\\mathrm{N}", yunit="N",
                  xticks=[0, 0.1, 0.2, 0.3], yticks=[0, 400, 800, 1200, 1600])
    c.segment((0, W), (0.35, W), color="muted", dash="dashed")
    c.label((0.35, W), "mg", pos="above left")
    c.curve(PTS, color="accent")
    c.point((0, W), color="accent", r=2.2)
    c.point((TP, 0), color="accent", r=2.2)
