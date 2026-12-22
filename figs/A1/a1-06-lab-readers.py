"""A1, Chapter 6, fig:dst-lab-readers. Simulated results of lab:dst-phone-parallax: the distance of a tower that ten
readers find, divided by the distance on the map, against the map distance, with the error bar of each result, and
the same ratio without the correction for the parallax of the hill.

The results are a model, not measurements. Each reader (the list READERS of _a1_06) has a tower from 180 m to 950 m
away, a hill 1.5 km to 20 km away (given to 7 percent by the map), a baseline of 4 m to 8 m and a phone with a focal
length of 2800 to 3300 pixels. Each calibrates the phone on two marks 2.000 m apart at 15.00 m and takes five pairs of
photos, as in the sample record (fixed seed); reader 4 is the sample record. The analysis is that of the text: the
bar is the uncertainty with the scale and the baseline counted once for the five pairs.
"""

import _a1_06 as k
from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

RES = k.readers()
assert [round(r["d"]) for r in RES] == [181, 240, 304, 356, 414, 508, 614, 721, 832, 999]
assert round(min(r["d"] / r["d_map"] for r in RES), 3) == 0.985 and round(max(r["d"] / r["d_map"] for r in RES), 3) == 1.052
assert all(0.01 < r["u_d"] / r["d_map"] < 0.04 for r in RES)
assert sum(abs(r["d"] - r["d_map"]) < r["u_d"] for r in RES) == 8
assert round(min(r["d0"] / r["d_map"] for r in RES), 2) == 1.02 and round(max(r["d0"] / r["d_map"] for r in RES), 2) == 1.36

ALT = ("A graph of simulated results, not measurements: the distance of a tower found by ten readers, divided by the "
       "distance on the map, against the map distance from 180 to 950 metres. With the correction for the hill the "
       "ten dots lie between 0.985 and 1.052, with error bars of 1 to 4 percent, and eight of the ten bars reach the "
       "line at 1. Without the correction the hollow circles lie higher, from 1.02 to 1.36, most of all where the "
       "hill is close.")


@figure("a1-06-lab-readers", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def lab_readers(c):
    x0, x1, y0, y1 = 0.0, 1050.0, 0.9, 1.4
    ph.plot_frame(c, x0, x1, y0, y1, x="", y=r"d/d_\mathrm{map}", xticks=[0, 200, 400, 600, 800, 1000],
                  yticks=[0.9, 1.0, 1.1, 1.2, 1.3, 1.4], yticklabels=["0.9", "1.0", "1.1", "1.2", "1.3", "1.4"])
    c.text(((x0 + x1) / 2, y0), "distance on the map (m)", pos="below", gap=13)
    c.path([(x0, 1.0), (x1, 1.0)], color="muted", width=0.6, dash="dashed")
    xs = [r["d_map"] for r in RES]
    ph.errorbars(c, xs, [r["d"] / r["d_map"] for r in RES], yerr=[r["u_d"] / r["d_map"] for r in RES], r=1.8)
    for r in RES:
        c.point((r["d_map"], r["d0"] / r["d_map"]), r=1.9, hollow=True)
    c.point((40, 1.27), r=1.9, hollow=True)
    c.text((40, 1.27), "without the correction for the hill", pos="right", gap=4)
    c.point((40, 1.22), r=1.8)
    c.text((40, 1.22), "with the correction", pos="right", gap=4)
