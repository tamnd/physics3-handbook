"""M1, Chapter 6, fig:jumper-forces. (a) The free-body diagram of a person who pushes off the floor: the weight F_g at
the centre of mass and the normal force F_N of the floor on the feet. (b) The model of ex:jumper: a person of 70 kg
starts at rest in a crouch and pushes with a constant F_N = 2.25 m g over 0.40 m of rise of the centre of mass, then
flies 0.50 m higher. Top: F_N / (m g) against t; the dashed hump has the same area above the line m g. Bottom: the
speed of the centre of mass, which rises to 3.1 m/s at take-off and then falls at g."""

import math

from _m1_06 import G, Frame, dot, force

from phb.figlib import FULL, figure, style

M, D, H = 70.0, 0.40, 0.50
V = math.sqrt(2 * G * H)
A = V * V / (2 * D)
FN = M * (G + A)
TP = V / A
TF = V / G
assert abs(V - 3.13) < 0.01 and abs(FN / (M * G) - 2.25) < 1e-9 and abs(TP - 0.255) < 0.001
assert abs(TF - 0.319) < 0.001
AMP = (FN / (M * G) - 1) * math.pi / 2  # a half sine over TP with the same area above 1


def hump(t):
    return 1 + AMP * math.sin(math.pi * t / TP)


assert abs(sum(hump((i + 0.5) * TP / 1000) - 1 for i in range(1000)) * TP / 1000 - 1.25 * TP) < 1e-6

ALT = ("(a) A stick figure in a crouch on the floor, with a dot at its centre of mass. The weight F_g points down "
       "from the dot, and the normal force F_N points up from the feet. (b) Two graphs against time. Top: the normal "
       "force in units of m g is 1 before the push, a step at 2.25 for 0.26 s, and zero in flight; a dashed hump "
       "over the same time has the same area above the line at 1. Bottom: the speed of the centre of mass rises in a "
       "straight line to 3.1 m/s at take-off and falls in a straight line to zero at the top of the jump.")


def crouch(c, x, y, s=1.0):
    hip, knee, neck = (x - 0.15 * s, y + 0.45 * s), (x + 0.15 * s, y + 0.3 * s), (x + 0.05 * s, y + 0.9 * s)
    c.path([(x - 0.1 * s, y), knee, hip], color="ink", width=style.CURVE)
    c.path([(x + 0.1 * s, y), (x - 0.12 * s, y)], color="ink", width=style.CURVE)
    c.path([hip, neck], color="ink", width=style.CURVE)
    c.path([(x + 0.02 * s, y + 0.82 * s), (x - 0.3 * s, y + 0.55 * s), (x - 0.4 * s, y + 0.4 * s)], color="ink",
           width=style.CURVE)
    c.circle((neck[0] + 0.03 * s, neck[1] + 0.11 * s), 0.09 * s, color="ink", width=style.VECTOR)
    return (x - 0.05 * s, y + 0.6 * s)


@figure("m1-06-jumper-forces", size=(FULL, 3.1), alt=ALT)
def jumper(c):
    c.segment((-0.3, 0.6), (2.3, 0.6), color="ink", width=style.VECTOR)
    cm = crouch(c, 0.9, 0.6, s=2.2)
    dot(c, cm)
    force(c, cm, (0, -1.0), r"\mathbf{F}_g", pos="left")
    force(c, (1.35, 0.6), (0, 2.25), r"\mathbf{F}_N", pos="right")
    c.text((-0.3, 4.3), "(a)", pos="right")
    t0, t1 = -0.1, 0.62
    top = Frame(c, (t0, t1), (0, 3.2), (3.6, 2.35, 9.0, 4.25))
    top.axes(xlabel="t\\ (\\mathrm{s})", ylabel=r"F_N/mg", xticks=(0.2, 0.4, 0.6), yticks=(1, 2, 3),
             xat=0, yat=0, over=0.3)
    step = [top(t0, 1), top(0, 1), top(0, 2.25), top(TP, 2.25), top(TP, 0), top(t1, 0)]
    c.path(step, color="accent", width=style.CURVE)
    c.curve([top(TP * i / 100, hump(TP * i / 100)) for i in range(101)], color="accent", dash="dashed",
            width=style.VECTOR)
    c.segment(top(t0, 1), top(t1, 1), color="muted", width=style.CONSTR, dash="dotted")
    c.text((3.1, 4.5), "(b)", pos="right")
    bot = Frame(c, (t0, t1), (0, 3.6), (3.6, 0.0, 9.0, 1.8))
    bot.axes(xlabel="t\\ (\\mathrm{s})", ylabel=r"v_\mathrm{cm}\ (\mathrm{m/s})", xticks=(0.2, 0.4, 0.6),
             yticks=(1, 2, 3), xat=0, yat=0, over=0.3)
    c.path([bot(t0, 0), bot(0, 0), bot(TP, V), bot(TP + TF, 0)], color="accent", width=style.CURVE)
    c.text(bot(TP + TF, 0), "top", pos="above right", size="footnotesize")
    c.helper(top(TP, 0), bot(TP, V))
    c.point(bot(TP, V), color="accent")
    c.text(bot(TP, V), "take-off", pos="above right", size="footnotesize")
