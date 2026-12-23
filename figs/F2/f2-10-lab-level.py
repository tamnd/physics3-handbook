"""F2, Chapter 10, fig:gof-lab-level. The simulated record of the glass and its residuals (sec:gof-sound-decay-lab).

(a) The 46 simulated levels GL_L_ALL against GL_T_ALL, in dB on the uncalibrated scale, with error bars of GL_U: the
31 readings GL_L up to GL_FIT_END as filled dots, the 15 after it as open dots. The line GL_FIT is drawn solid over the
fitted range and dotted on to 4.5 s, so that GL_ABOVE, the later readings minus the line, can be seen; a dashed line
marks GL_FLOOR, the level of the room. (b) The normalized residuals GL_FIT.nres of the 31 fitted readings against
time, with a grey band from -1 to +1. The asserts check the numbers of the caption.
"""

from _f2_10 import GL_ABOVE, GL_FIT, GL_FIT_END, GL_FLOOR, GL_L, GL_L_ALL, GL_T, GL_T_ALL, GL_U

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

N = len(GL_T)
assert len(GL_T_ALL) == len(GL_L_ALL) == 46 and (GL_T_ALL[0], GL_T_ALL[-1]) == (0.0, 4.5)
assert N == 31 and GL_T[-1] == GL_FIT_END == 3.0 and GL_L == GL_L_ALL[:N]
assert len(GL_ABOVE) == 15 and all(t > GL_FIT_END for t in GL_T_ALL[N:])
assert sum(1 for d in GL_ABOVE if d > 0) >= 10 and f"{max(GL_ABOVE):.1f}" == "1.9"   # mostly above, by up to 1.9 dB
assert GL_U == 0.40 and GL_FLOOR == -64.0 and GL_FLOOR < min(GL_L_ALL) and max(GL_L_ALL) < -5
NRES = GL_FIT.nres
assert (f"{min(NRES):.1f}", f"{max(NRES):.1f}") == ("-3.4", "4.9")
CRESTS = [0.1, 0.7, 1.6, 2.4, 3.0]
for (a, b), tc in zip(((0.0, 0.4), (0.5, 1.1), (1.2, 2.0), (2.1, 2.7), (2.8, 3.0)), CRESTS):
    k = max((i for i, t in enumerate(GL_T) if a - 1e-9 <= t <= b + 1e-9), key=lambda i: NRES[i])
    assert abs(GL_T[k] - tc) <= 0.1 + 1e-9 and NRES[k] > 1.5                         # a crest near tc
assert (f"{GL_L[0]:.0f}", f"{GL_FIT.at(GL_FIT_END):.0f}", f"{GL_L_ALL[-1]:.0f}") == ("-11", "-43", "-58")

ALT = ("Two panels. (a) A plot of the level L_p in dB, from -70 to -5, against the time t in s from 0 to 4.6. 31 "
       "filled dots from 0 to 3.0 s fall along a straight line from -11 to about -43; each has an error bar about as "
       "long as the dot is wide. The line is solid to 3.0 s and dotted on to 4.5 s. 15 open dots from 3.1 to 4.5 s "
       "go on falling to about -58; most lie a little above the dotted line, by up to 1.9 dB. A dashed horizontal "
       "line at -64 is labelled room. The word simulated stands in the upper right corner. (b) The normalized "
       "residuals of the 31 filled dots, from -4 to 6, against t from 0 to 3.0 s, with a grey band from -1 to +1: "
       "they swing between -3.4 and +4.9 in a wave, with crests near 0.1, 0.7, 1.6, 2.4 and 3.0 s.")


def level(c):
    f = ph.Frame(c, (0, 4.6), (-70, -5), box=(0, 0, 2.5, 1.9))
    f.axes("t", "L_p", "s", "dB", xticks=(0, 1, 2, 3, 4), yticks=(-70, -60, -50, -40, -30, -20, -10), grid=False,
           over=0.12)
    c.segment(f(0, GL_FLOOR), f(4.6, GL_FLOOR), color="muted", width=style.CTRL, dash="dashed")
    c.label(f(0.1, GL_FLOOR), r"\text{room}", pos="above right", gap=2)
    f.curve(GL_FIT.at, 0, GL_FIT_END, color="accent", width=style.VECTOR)
    f.curve(GL_FIT.at, GL_FIT_END, 4.5, color="accent", width=style.CTRL, dash="dotted")
    f.errorbars(GL_T, GL_L, yerr=[GL_U] * N, color="ink", r=1.4)
    f.errorbars(GL_T_ALL[N:], GL_L_ALL[N:], yerr=[GL_U] * (46 - N), color="ink", r=1.4, hollow=True)
    c.label(f(4.6, -5), r"\text{simulated}", pos="below left", gap=2, color="muted")


def residuals(c):
    f = ph.Frame(c, (0, 3.1), (-4, 6), box=(0, 0, 1.75, 1.9))
    f.axes("t", r"d/u", "s", "", xticks=(0, 1, 2, 3), yticks=(-4, -2, 0, 2, 4, 6), grid=False, over=0.12)
    c.polygon([f(0, -1), f(3.1, -1), f(3.1, 1), f(0, 1)], color="muted", width=style.CONSTR, fill=tint("muted", 0.6))
    c.segment(f(0, 0), f(3.1, 0), color="muted", width=style.CONSTR)
    for t, v in zip(GL_T, NRES):
        f.point(t, v, color="accent", r=1.6)


@figure("f2-10-lab-level", size=(5.3, 2.5), panels=2, share=False, ratios=(1.4, 1), alt=ALT)
def lab_level(a, b):
    level(a)
    residuals(b)
