"""S14, Chapter 7, fig:snd-exr-step-push. The net force on the cart of exr:snd-step-push (STEP_F of _s14_07c, made
up): 1.0 N from 0 to 1 s, 0.50 N to 2 s, 0 to 3 s, -1.0 N to 4 s, then 0 to 5 s, drawn as steps in the accent on a
force-time graph, with a grey line at F = 0 and the time axis at the bottom.
"""

from _s14_07c import STEP_F

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert STEP_F == [1.0, 0.50, 0.0, -1.0]

ALT = ("A graph of the net force F in newtons, from minus 1.0 to 1.0, against the time t in seconds, from 0 to 5. "
       "The force is 1.0 from 0 to 1 s, 0.5 from 1 to 2 s, 0 from 2 to 3 s, minus 1.0 from 3 to 4 s, and 0 after "
       "4 s. The steps are joined by vertical lines.")


@figure("s14-07-exr-step-push", size=(4.4, 2.0), aspect="auto", alt=ALT)
def step_push(c):
    f = ph.Frame(c, (0, 5), (-1.25, 1.25))
    f.axes("t", "F", "s", "N", xticks=[0, 1, 2, 3, 4, 5],
           yticks=[-1.0, -0.5, 0, 0.5, 1.0], yticklabels=["-1.0", "-0.5", "0", "0.5", "1.0"], over=(0.12, 0.08))
    c.path([f(0, 0), f(5, 0)], color="muted", width=style.CTRL)
    pts = []
    for k, x in enumerate(STEP_F + [0.0]):
        pts += [(k, x), (k + 1, x)]
    f.curve(([p[0] for p in pts], [p[1] for p in pts]), color="accent")
