"""B1, Chapter 4, fig:bdy-day-power, Section 1 (food energy). The metabolic power of a model day of a person of 60 kg,
as bars whose width is the time of an activity and whose height is its power, P_m = n x 1.162 W/kg x 60 kg
(eq:bdy-met), with MET values n from the 2024 Adult Compendium of Physical Activities: sleeping 07030 1.0, sitting
quietly 07021 1.0, standing quietly 07040 1.3, cleaning (general, light) 05040 2.5, walking (2.8 to 3.4 mph) 17190
3.8, cycling (10 to 11.9 mph) 01020 6.8. The hours are model values. The dashed line is the mean power of the day,
108 W (eq:bdy-mean-power). The figure is a model; interactive=bdy-day-power lets the reader change the hours."""

from phb.figlib import figure
from phb.figlib import physics as ph

MASS, W_PER_MET = 60.0, 1.162
DAY = [("sleep", 8.0, 1.0), ("sit", 9.0, 1.0), ("stand", 3.0, 1.3), ("clean", 1.5, 2.5), ("walk", 1.5, 3.8),
       ("cycle", 1.0, 6.8)]   # (activity, hours, MET)
assert sum(h for _, h, _ in DAY) == 24
P = [n * W_PER_MET * MASS for _, _, n in DAY]
MEAN = sum(p * h for p, (_, h, _) in zip(P, DAY)) / 24
assert [round(p, 1) for p in P] == [69.7, 69.7, 90.6, 174.3, 264.9, 474.1]
assert round(MEAN) == 108
assert round(MEAN * 86400 / 4184) == 2229   # kcal in the day

ALT = ("A bar chart of power in watts, from 0 to 500, against the time of day in hours, from 0 to 24. Six bars stand "
       "side by side, each as wide as the time of an activity: sleep, 8 hours at 70 watts; sit, 9 hours at 70 watts; "
       "stand, 3 hours at 91 watts; clean, 1.5 hours at 174 watts; walk, 1.5 hours at 265 watts; cycle, 1 hour at "
       "474 watts. A dashed level line marks the mean power of 108 watts.")


@figure("b1-04-day-power", size=(4.6, 2.5), aspect="auto", alt=ALT)
def day_power(c):
    ph.plot_frame(c, 0, 24, 0, 520, x="t", xunit="h", y=r"P_\mathrm{m}", yunit="W",
                  xticks=[0, 6, 12, 18, 24], yticks=[0, 100, 200, 300, 400, 500])
    t = 0.0
    for (name, h, _), p in zip(DAY, P):
        c.path([(t, 0), (t + h, 0), (t + h, p), (t, p)], color="accent", width=0.5, closed=True, fill="accent!35")
        if p < MEAN:
            c.text((t + h / 2, p / 2), name)
        elif name in ("clean", "walk"):     # right-aligned to the bar, clear of the taller bar after it
            c.text((t + h - 0.25, p), name, pos="above left")
        else:
            c.text((t + h / 2, p), name, pos="above")
        t += h
    c.segment((0, MEAN), (24, MEAN), color="ink", width=0.6, dash="dashed")
    c.label((3.0, MEAN), r"\bar P = 108\ \mathrm{W}", pos="above")
