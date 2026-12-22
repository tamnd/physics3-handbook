"""S14, Chapter 7, fig:snd-one-run. Run A3 of the class experiment (SIMULATED readings, ONE in _s14_07a.py): the pull
0.30 N on 0.500 kg, 18 readings every 0.1 s until the cart has moved 1.0 m. (a) The force readings against the time,
with their mean 0.295 N as a dashed line. (b) The velocity readings against the time, with the least squares line,
slope 0.60 m/s^2.
"""

from _s14_07a import ONE, ONE_FIT

from phb.figlib import figure, style
from phb.figlib import physics as ph

B, A0 = ONE_FIT
assert len(ONE["t"]) == 18 and f"{ONE['F']:.3f} {B:.2f}" == "0.295 0.60"
assert 0.2 < min(ONE["Fr"]) and max(ONE["Fr"]) < 0.4 and max(ONE["v"]) < 1.2
T_TICKS = [0, 0.5, 1.0, 1.5, 2.0]
T_LABELS = ["0", "0.5", "1.0", "1.5", "2.0"]

ALT = ("Two graphs against the time t in seconds, from 0 to 2. (a) The force F in newtons, from 0 to 0.4: eighteen "
       "dots wobble a little about a dashed level line marked mean 0.295 N. (b) The velocity v in metres per second, "
       "from 0 to 1.2: eighteen dots lie close to a straight line from the origin, marked slope 0.60 m/s squared.")


@figure("s14-07-one-run", size=(5.2, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def one_run(a, b):
    f = ph.Frame(a, (0, 2.0), (0, 0.4))
    f.axes("t", "F", "s", "N", xticks=T_TICKS, xticklabels=T_LABELS, yticks=[0, 0.1, 0.2, 0.3, 0.4],
           yticklabels=["0", "0.1", "0.2", "0.3", "0.4"], over=(0.12, 0.03))
    f.curve(lambda t: ONE["F"], 0, 1.9, color="accent", dash="dashed")
    f.errorbars(ONE["t"], ONE["Fr"], r=1.5)
    a.label(f(1.0, 0.08), r"\text{mean } 0.295\,\mathrm{N}", color="accent")
    a.path([f(1.0, 0.1), f(1.0, ONE["F"] - 0.03)], color="accent", width=style.CTRL, arrow="->")

    g = ph.Frame(b, (0, 2.0), (0, 1.2))
    g.axes("t", "v", "s", "m/s", xticks=T_TICKS, xticklabels=T_LABELS, yticks=[0, 0.4, 0.8, 1.2],
           yticklabels=["0", "0.4", "0.8", "1.2"], over=(0.12, 0.08))
    g.curve(lambda t: B * t + A0, 0.02, 1.9, color="accent")
    g.errorbars(ONE["t"], ONE["v"], r=1.5)
    b.label(g(1.15, B * 1.15 + A0), r"\text{slope } 0.60\,\mathrm{m/s^2}", pos="below right", color="accent", gap=6)
