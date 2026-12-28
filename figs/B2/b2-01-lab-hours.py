"""B2, Chapter 1, fig:enu-lab-hours, Section 6 (home lab), lab:enu-home-day. The simulated meter readings of the
sample record of the lab, as the mean power of each hour from 6:00 to 23:00 and one mean over the night from 23:00 to
6:00. The readings are the table of the text; they are simulated, not measured. Each hour carries an error of 0.1 kW
from the tenths of the meter, the night 0.1/7 kW. The fridge line is 1.10 kWh / 24 h."""

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

READ = [4826.4, 4826.6, 4826.7, 4827.1, 4827.3, 4827.7, 4827.8, 4828.0, 4828.1, 4828.2, 4828.5, 4828.6, 4829.0,
        4829.3, 4830.8, 4831.1, 4831.3, 4832.0]                 # 6:00 ... 23:00, kWh
NEXT = 4837.0                                                    # 6:00 the next day
HOURS = [round(b - a, 1) for a, b in zip(READ, READ[1:])]
NIGHT = (NEXT - READ[-1]) / 7
FRIDGE = 1.10 / 24
assert round(NEXT - READ[0], 1) == 10.6 and max(HOURS) == 1.5 and len(HOURS) == 17
assert round(NIGHT, 3) == 0.714 and round(FRIDGE, 3) == 0.046

ALT = ("A step chart of power in kilowatts against the time of day, from 6:00 to 6:00 the next morning. One bar for "
       "each hour from 6:00 to 23:00, mostly between 0.1 and 0.4 kW, with a peak of 1.5 kW from 19:00 to 20:00 and "
       "0.7 kW from 22:00 to 23:00. One wide bar from 23:00 to 6:00 at 0.71 kW. Each bar has an error bar. A dashed "
       "horizontal line is labelled fridge 0.046 kW. The peak is labelled water heater and the wide bar air "
       "conditioner. A note says the readings are simulated.")


@figure("b2-01-lab-hours", size=(4.8, 2.4), aspect="auto", alt=ALT)
def lab_hours(c):
    ticks = list(range(6, 31, 3))
    ph.plot_frame(c, 6, 30, 0, 1.8, x="", y="P", xunit="", yunit="kW", xticks=ticks,
                  xticklabels=[""] * len(ticks), yticks=[0, 0.5, 1.0, 1.5], grid=False)
    for t in ticks:
        c.text((t, -0.04), f"{t % 24}:00", pos="below")
    bars = [(6 + i, 7 + i, p, 0.1) for i, p in enumerate(HOURS)] + [(23, 30, NIGHT, 0.1 / 7)]
    for x0, x1, p, e in bars:
        c.region([(x0, 0), (x1, 0), (x1, p), (x0, p)], color="series4", k=0.55, edge="series4", width=0.5)
        xm = (x0 + x1) / 2
        c.segment((xm, max(p - e, 0)), (xm, p + e), color="ink", width=0.6)
        c.segment((xm - 0.15, p + e), (xm + 0.15, p + e), color="ink", width=0.6)
        c.segment((xm - 0.15, max(p - e, 0)), (xm + 0.15, max(p - e, 0)), color="ink", width=0.6)
    c.segment((6, FRIDGE), (30, FRIDGE), color="ink", width=0.6, dash="dashed")
    c.text((18.9, 1.5), "water heater", pos="left")
    c.text((26.5, NIGHT + 0.12), "air conditioner", pos="above")
    c.text((26.5, FRIDGE + 0.03), "fridge 0.046 kW", pos="above")
    c.text((7, 1.62), "simulated readings", pos="right")
