"""B1, Chapter 2, fig:jmp-exr-two-stage, for exr:jmp-two-stage. A squat jump of a person of 70 kg from rest with a
push in two stages: a ground force of 2.6 mg for 0.12 s, then 1.6 mg for 0.16 s, to take-off. Top: the force per
weight. Bottom: the power P = F_N v that the centre of mass receives. The asserts check the speeds, the powers, the
push distance, the energy and the mean power that the solution prints."""

from phb.figlib import figure
from phb.figlib import physics as ph

G, M = 9.81, 70.0
W = M * G
N1, T1, N2, T2 = 2.6, 0.12, 1.6, 0.16
V1 = (N1 - 1) * G * T1
V0 = V1 + (N2 - 1) * G * T2
TP = T1 + T2
D = V1 * T1 / 2 + (V1 + V0) / 2 * T2
H = V0 * V0 / (2 * G)
E = W * (D + H)


def v(t):
    return (N1 - 1) * G * t if t <= T1 else V1 + (N2 - 1) * G * (t - T1)


def power(t):
    return (N1 if t <= T1 else N2) * W * v(t)


assert abs(V1 - 1.884) < 5e-4 and abs(V0 - 2.825) < 5e-4
assert abs(D - 0.4897) < 5e-5 and abs(H - 0.4068) < 5e-5 and abs(E - 615.7) < 0.05
assert abs(N1 * W * V1 - 3363) < 0.5 and abs(N2 * W * V1 - 2069) < 0.5 and abs(N2 * W * V0 - 3104) < 0.5
assert abs(E / TP - 2199) < 0.5

ALT = ("Two graphs against the same time axis, t in seconds from 0 to 0.3. Top: the force per weight F_N over m g, "
       "from 0 to 3. It is level at 2.6 from 0 to 0.12 seconds, then level at 1.6 to 0.28 seconds, the take-off, where it "
       "drops to 0. A dashed level line marks 1. Bottom: the power P in kilowatts, from 0 to 4. It rises on a straight line from 0 "
       "to about 3.4 at 0.12 seconds, drops at once to about 2.1, and rises on a straight line to about 3.1 at "
       "take-off. A dashed level line marks the mean power over the push, about 2.2.")


@figure("b1-02-exr-two-stage", size=(4.0, 3.2), aspect="auto", alt=ALT)
def two_stage(c):
    top = ph.Frame(c, (0, 0.3), (0, 3), box=(0, 1.9, 4.0, 3.2))
    top.axes("t", "F_\\mathrm{N}/mg", "s", "", xticks=[0, 0.1, 0.2, 0.3], yticks=[0, 1, 2, 3], over=0.15)
    c.segment(top(0, 1), top(0.3, 1), color="muted", dash="dashed")
    c.curve([top(0, N1), top(T1, N1), top(T1, N2), top(TP, N2), top(TP, 0)], color="accent")
    bot = ph.Frame(c, (0, 0.3), (0, 4), box=(0, 0, 4.0, 1.3))
    bot.axes("t", "P", "s", "kW", xticks=[0, 0.1, 0.2, 0.3], yticks=[0, 2, 4], over=0.15)
    c.segment(bot(0, E / TP / 1000), bot(TP, E / TP / 1000), color="muted", dash="dashed")
    c.label(bot(0.3, E / TP / 1000), r"\bar P", pos="right")
    c.curve([bot(0, 0), bot(T1, power(T1) / 1000)], color="accent")
    c.curve([bot(T1, N2 * W * V1 / 1000), bot(TP, power(TP) / 1000)], color="accent")
    c.segment(bot(T1, power(T1) / 1000), bot(T1, N2 * W * V1 / 1000), color="accent", dash="dotted")
