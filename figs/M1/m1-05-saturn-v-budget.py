"""M1, Chapter 5, fig:saturn-v-budget. The speed budget of the first stage of AS-506 at the outboard cutoff."""

import math

from phb.figlib import WIDE, figure, style, tint

from _m1_05 import AS_EVENTS, AS_ISP, AS_V0, G, Frame

ALT = ("Horizontal bars of speed in km/s. The rocket equation gives 3.25 km/s. Below it, one bar splits into the "
       "2.36 km/s that the stage added and the 0.90 km/s lost to gravity and drag. A grey bar shows the 1.58 km/s "
       "that a vertical climb would lose to gravity.")


@figure("m1-05-saturn-v-budget", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def budget(c):
    (_, t0, m0, _, _), _, (_, t1, m1, v1, _) = AS_EVENTS
    ideal = AS_ISP * math.log(m0 / m1) / 1e3
    gain = (v1 - AS_V0) / 1e3
    loss = ideal - gain
    gt = G * (t1 - t0) / 1e3
    assert abs(ideal - 3.2533) < 0.0001 and abs(gain - 2.356) < 0.001 and abs(gt - 1.582) < 0.001
    f = Frame(c, (0, 3.6), (0, 3.2), (0, 0, 7.0, 3.0))
    f.axes(xlabel="\\Delta v\\,(\\mathrm{km/s})", ylabel="", xticks=[0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5],
           xticklabels=["", "1", "", "2", "", "3", ""], grid=False)

    def bar(x0, x1, y, color, k):
        c.polygon([f(x0, y - 0.3), f(x1, y - 0.3), f(x1, y + 0.3), f(x0, y + 0.3)], color=color,
                  width=style.CTRL, fill=tint(color, k))

    bar(0, ideal, 2.6, "series3", 0.5)
    c.text(f(ideal, 2.6), f"rocket equation, {ideal:.2f}", pos="right")
    bar(0, gain, 1.6, "series1", 0.5)
    bar(gain, ideal, 1.6, "series2", 0.5)
    c.text(f(gain / 2, 1.6), f"gain, {gain:.2f}")
    c.text(f(ideal, 1.6), f"loss, {loss:.2f}", pos="right")
    bar(0, gt, 0.6, "muted", 0.6)
    c.text(f(gt, 0.6), f"vertical climb, {gt:.2f}", pos="right")
