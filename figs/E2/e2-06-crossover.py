"""E2, Chapter 6, fig:fbk-crossover. (a) An MCP6002 drives a push-pull pair of emitter followers, a 2N3904 and a
2N3906, on 5.0 V; 470 uF keeps the mean of 2.5 V out of a speaker of 8 ohm, and the feedback wire runs from the
emitters to the inverting input. (b) A sine of 1.0 V at 1 kHz about V_ref. The model of the pair, _e2_06.dead, passes
nothing within V_BE = 0.6 V of the middle. Fed from a follower (the pair outside the loop) the output is dead for
0.2 ms at each crossing. With the loop round the pair (_e2_06.push_pull: the op-amp is an integrator of 2 pi f_GBW held
to its slew rate, stepped by Euler with 1 ns) the output stays within 0.05 V of the input, and the error is above
2 mV for about 8 us at each crossing.
"""

import math

from _e2_01 import ground, terminal
from _e2_04 import npn
from _e2_05 import opamp
from _e2_06 import V_BE, dead, pnp, push_pull

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

F, AMP = 1e3, 1.0


def sine(t: float) -> float:
    """The input (V about V_ref) at the time t in ms."""
    return AMP * math.sin(2 * math.pi * F * t * 1e-3)


LOOP = [(t * 1e3, y) for t, y in push_pull(F, AMP, True)]
ERR = [abs(y - sine(t)) for t, y in LOOP]
STEP = LOOP[1][0] - LOOP[0][0]                            # ms between the points kept
assert abs(2 * math.asin(V_BE / AMP) / (2 * math.pi * F) - 0.2e-3) < 0.01e-3
assert max(ERR) < 0.05 and abs(sum(STEP for e in ERR if e > 2e-3) / 2 * 1e3 - 8) < 2
DRAW = LOOP[::10]

ALT = ("Two drawings. The first is a circuit. An input v in goes to the plus input of an op-amp. Its output feeds the "
       "bases of two transistors, a 2N3904 above and a 2N3906 below. The collector of the upper one goes to plus 5.0 "
       "volts and that of the lower one to the ground. Their emitters are joined; from there a capacitor of 470 "
       "microfarads leads to a speaker of 8 ohms to the ground, and a feedback wire runs down, back to the left and "
       "up into the minus input. The second drawing is a graph of voltage about V ref against time from 0 to 1 "
       "millisecond. A dashed sine of plus and minus 1.0 volt is the input. A solid ink line, the pair outside the "
       "loop, is flat at zero near each crossing of the middle and reaches only 0.4 volt. A coloured line, the pair "
       "inside the loop, lies on the dashed sine.")


@figure("e2-06-crossover", size=(FULL, 2.4), panels=2, ratios=(1.15, 1.0), alt=ALT)
def crossover(a, b):
    p = opamp(a, (0.5, 1.0), s=0.7, minus_top=False)
    terminal(a, (0.0, p["+"][1]), r"v_\mathrm{in}", pos="left")
    ph.wire(a, [(0.0, p["+"][1]), p["+"]])
    s, xq, xw = 0.5, 1.75, 1.4
    qn = npn(a, (xq, 1.45), s=s)
    qp = pnp(a, (xq, 0.55), s=s)
    ph.wire(a, [qn["B"], (xw, 1.45), (xw, 0.55), qp["B"]])
    ph.wire(a, [p["out"], (xw, 1.0)])
    ph.junction(a, (xw, 1.0))
    a.text((xw - 0.05, 1.85), "2N3904", pos="left", size="footnotesize")
    a.text((xw - 0.05, 0.15), "2N3906", pos="left", size="footnotesize")
    xe = qn["E"][0]
    ph.wire(a, [qn["C"], (xe, 2.0)])
    terminal(a, (xe, 2.0), r"+5.0\ \mathrm{V}", pos="above")
    ph.wire(a, [qn["E"], qp["E"]])
    ph.junction(a, (xe, 1.0))
    ph.wire(a, [qp["C"], (xe, 0.0)])
    ground(a, (xe, 0.0))
    xf = 2.3
    ph.wire(a, [(xe, 1.0), (2.45, 1.0)])
    ph.junction(a, (xf, 1.0))
    ph.capacitor(a, (2.45, 1.0), (2.85, 1.0), r"470\ \mu\mathrm{F}", side=1)
    xs = 3.1
    ph.wire(a, [(2.85, 1.0), (xs, 1.0)])
    ph.resistor(a, (xs, 1.0), (xs, 0.0), r"8\ \Omega", size=0.45, side=1)
    ground(a, (xs, 0.0))
    a.text((xs, -0.25), "speaker", pos="center", size="footnotesize")
    yb, xl = -0.4, 0.2
    ph.wire(a, [(xf, 1.0), (xf, yb), (xl, yb), (xl, p["-"][1]), p["-"]], color="accent")
    a.text((1.25, yb), "feedback", pos="below", size="footnotesize", color="accent")
    a.text((0.8, 0.5), "MCP6002", pos="center", size="footnotesize", color="muted")
    a.caption = "the circuit"
    f = ph.Frame(b, (0, 1), (-1.3, 1.3), box=(0, 0, 2.5, 1.8))
    f.axes("t", r"v - V_\mathrm{ref}", "ms", "V", xticks=[0, 0.25, 0.5, 0.75, 1],
           xticklabels=["0", "0.25", "0.5", "0.75", "1"], yticks=[-1, -0.6, 0, 0.6, 1],
           yticklabels=["-1", "-0.6", "0", "0.6", "1"], grid=True)
    f.curve(sine, 0, 1, n=400, color="ink", dash="dashed", width=style.CTRL)
    f.curve(lambda t: dead(sine(t)), 0, 1, n=1000, color="ink", width=style.CURVE)
    b.path([f(t, y) for t, y in DRAW], color="accent", width=style.CURVE)
    rows = ((1.15, "input", "ink", "dashed", style.CTRL), (0.88, "outside the loop", "ink", "solid", style.CURVE),
            (0.61, "inside the loop", "accent", "solid", style.CURVE))
    for y, words, color, dash, width in rows:
        b.path([f(0.56, y), f(0.63, y)], color=color, dash=dash, width=width)
        b.text(f(0.65, y), words, pos="right", size="footnotesize", color=color)
    b.caption = "the output"
