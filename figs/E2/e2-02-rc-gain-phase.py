"""E2, Chapter 2, fig:sig-rc-gain-phase. The gain and the phase of the RC low-pass (solid) and high-pass (dashed)
against f/f_c from 0 to 5, on linear axes.

Low-pass: |H| = 1/sqrt(1 + x^2), phase -arctan x. High-pass: |H| = x/sqrt(1 + x^2), phase 90 deg - arctan x. At
x = 1 both gains are 0.707 and the phases are -45 deg and +45 deg.
"""

from _e2_02 import hp, lp, phase

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert abs(abs(lp(1.0)) - 0.7071) < 1e-4 and abs(abs(hp(1.0)) - 0.7071) < 1e-4 and abs(phase(hp(1.0)) - 45) < 1e-9

ALT = ("Two graphs against the frequency in units of the corner frequency, from 0 to 5. The first is the gain, from "
       "0 to 1: the low-pass curve, solid, falls from 1 and passes 0.707 at the corner; the high-pass curve, dashed, "
       "rises from 0 and passes 0.707 at the corner, where the two cross. The second is the phase, from minus 90 to "
       "plus 90 degrees: the low-pass falls from 0 through minus 45 degrees at the corner towards minus 90; the "
       "high-pass falls from plus 90 through plus 45 degrees towards 0.")


@figure("e2-02-rc-gain-phase", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def rc_gain_phase(a, b):
    f = ph.Frame(a, (0, 5), (0, 1.05), box=(0, 0, 2.0, 1.3))
    f.axes(r"f/f_\mathrm{c}", r"\lvert H\rvert", "", "", xticks=[0, 1, 2, 3, 4, 5],
           yticks=[0, 0.5, 0.707, 1], yticklabels=["0", "0.5", "0.707", "1"])
    f.curve(lambda x: abs(lp(x)), 0, 5)
    f.curve(lambda x: abs(hp(x)), 0, 5, color="ink", dash="dashed", width=style.VECTOR)
    a.text(f(3.2, abs(lp(3.2))), "low-pass", pos="above right", size="footnotesize", color="accent")
    a.text(f(3.2, abs(hp(3.2))), "high-pass", pos="below right", size="footnotesize")
    a.caption = "gain"
    g = ph.Frame(b, (0, 5), (-90, 90), box=(0, 0, 2.0, 1.3))
    g.axes(r"f/f_\mathrm{c}", r"\arg H", "", "", xticks=[0, 1, 2, 3, 4, 5], yticks=[-90, -45, 0, 45, 90],
           yticklabels=[r"-90^\circ", r"-45^\circ", r"0^\circ", r"45^\circ", r"90^\circ"])
    g.curve(lambda x: phase(lp(x)), 0, 5)
    g.curve(lambda x: phase(hp(x)) if x > 0 else 90.0, 0, 5, color="ink", dash="dashed", width=style.VECTOR)
    b.caption = "phase"
