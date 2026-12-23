"""S14, Chapter 11, fig:drg-steps (02-drg-terminal, moving figure drg-steps). The table of the step-by-step computation
of the shuttlecock (step_rows of _s14_11a.py: m = 5.0 g, b = 1.0e-3 kg/m, steps of 0.1 s; the six rows of the text
and fourteen more, to 2.0 s) as bars. Each bar
stands over its step, has the height of the weight (49.05 mN), and is split into the net force (grey, below) and the
drag of the air at the start of the step (red tint, on top). A dashed line marks the weight. A legend above
the bars names the two parts.
"""

from _s14_11a import SH_W, step_rows

from phb.figlib import figure
from phb.figlib import physics as ph

W = SH_W * 1e3           # mN
ROWS = step_rows(n=20)   # the first two seconds

ALT = ("A bar chart of force in millinewtons, from 0 to 50, against time in seconds, from 0 to 2. Twenty bars stand "
       "side by side, one over each step of 0.1 seconds, and all reach a dashed line marked weight. Each bar is grey "
       "below, for the net force, and red above, for the drag of the air. From the first bar to the last the red part "
       "grows from nothing to nearly the full height and the grey part shrinks to a sliver. A legend above the bars names the two parts.")


@figure("s14-11-steps", size=(5.1, 2.5), aspect="auto", alt=ALT)
def steps(c):
    f = ph.Frame(c, (0, 2.0), (0, 68), box=(0, 0, 3.2, 2.0))
    f.axes("t", "F", "s", "mN", xticks=[0, 0.5, 1.0, 1.5, 2.0], yticks=[0, 10, 20, 30, 40, 50],
           grid=False, over=(0.15, 0.12))
    for r in ROWS:
        x0, x1 = r["t"] + 0.012, r["t"] + 0.088
        net, drag = r["net"] * 1e3, r["drag"] * 1e3
        c.polygon([f(x0, 0), f(x1, 0), f(x1, net), f(x0, net)], fill="muted!45", color="ink", width=0.6)
        if drag > 0.05:
            c.polygon([f(x0, net), f(x1, net), f(x1, W), f(x0, W)], fill="series5!30", color="ink", width=0.6)
    c.path([f(0, W), f(2.0, W)], color=ph.FORCES["weight"], dash="dashed")
    c.text(f(2.0, W), "weight", pos="right", gap=4, color=ph.FORCES["weight"])
    for x, fill, words in ((0.02, "muted!45", "net force"), (0.72, "series5!30", "drag of the air")):
        c.polygon([f(x, 60), f(x + 0.08, 60), f(x + 0.08, 66), f(x, 66)], fill=fill, color="ink", width=0.6)
        c.text(f(x + 0.08, 63), words, pos="right", gap=4)
