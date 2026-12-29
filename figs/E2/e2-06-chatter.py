"""E2, Chapter 6, fig:fbk-chatter. A ramp from 2.1 V at 10 V/s over 80 ms, with a noise of 20 mV rms that is the
same on every run (_e2_06.noise), at the inverting input of an MCP6002 on 5.0 V, one sample each 0.1 ms. (a) A
comparator with its threshold at 2.50 V changes its output 27 times, from 36.5 ms to 42.5 ms. (b) The Schmitt trigger
of fig:fbk-schmitt, thresholds 2.725 V and 2.275 V, switches once, at 60.6 ms. The moving figure fbk-schmitt runs the
same model.
"""

from _e2_06 import BETA_S, DT_CH, N_CH, SIG_CH, V_MID, V_OH5, V_OL5, chatter, ramp, thresholds

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T_P, T_M = thresholds(BETA_S)
GAP = T_P - T_M
OUT0, FLIPS0, FIRST0 = chatter(SIG_CH, 0.0)
OUT1, FLIPS1, FIRST1 = chatter(SIG_CH, GAP)
assert FLIPS0 == 27 and abs(FIRST0 - 36.5) < 1e-9 and FLIPS1 == 1 and abs(FIRST1 - 60.6) < 1e-9
TS = [k * DT_CH * 1e3 for k in range(N_CH)]
VS = [ramp(k) for k in range(N_CH)]

ALT = ("Two drawings, each with a graph of the input above a graph of the output, against time from 0 to 80 "
       "milliseconds. In both, the input is a ramp from 2.1 to 2.9 volts with a small ragged noise on it. In the first "
       "drawing a dashed line marks the threshold at 2.5 volts, and the output below, which starts high at 5 volts, "
       "flips up and down many times, 27 changes in all, between 36.5 and 42.5 milliseconds, then stays low. In the "
       "second drawing two dashed lines mark the thresholds at 2.725 and 2.275 volts, and the output falls once, at "
       "60.6 milliseconds, and stays low.")


def steps(f, outs):
    """The output as a path of steps in the Frame f: V_OH5 while high, V_OL5 while low."""
    pts, prev = [], None
    for t, hi in zip(TS, outs):
        v = V_OH5 if hi else V_OL5
        if prev is not None and v != prev:
            pts.append(f(t, prev))
        pts.append(f(t, v))
        prev = v
    return pts


def panel(c, outs, lines, names):
    f = ph.Frame(c, (0, 80), (2.1, 2.9), box=(0, 1.15, 2.2, 2.35))
    f.axes("", r"v_\mathrm{in}", "", "V", xticks=[0, 20, 40, 60, 80], xticklabels=["", "", "", "", ""],
           yticks=[2.1, 2.5, 2.9], yticklabels=["2.1", "2.5", "2.9"], grid=False)
    c.path([f(t, v) for t, v in zip(TS, VS)], color="accent", width=style.CTRL)
    for v, name in zip(lines, names):
        c.path([f(0, v), f(80, v)], color="ink", dash="dashed", width=style.CTRL)
        c.label(f(0, v), name, pos="above right", size="scriptsize", gap=1)
    g = ph.Frame(c, (0, 80), (0, 5), box=(0, 0, 2.2, 0.6))
    g.axes("t", r"v_\mathrm{out}", "ms", "V", xticks=[0, 20, 40, 60, 80], yticks=[0, 5],
           yticklabels=["0", "5"], grid=False)
    c.path(steps(g, outs), color="ink", width=style.CURVE)
    return f, g


@figure("e2-06-chatter", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def chatter_fig(a, b):
    f, g = panel(a, OUT0, [V_MID], [r"2.50\ \mathrm{V}"])
    a.text(g(42.5, 2.5), f"{FLIPS0} changes", pos="right", size="footnotesize", gap=6)
    a.caption = "a comparator"
    f, g = panel(b, OUT1, [T_P, T_M], [r"V_\mathrm{T+}", r"V_\mathrm{T-}"])
    b.label(g(FIRST1, 2.5), rf"{FIRST1:.1f}\ \mathrm{{ms}}", pos="right", size="footnotesize", gap=4)
    b.caption = "a Schmitt trigger"
