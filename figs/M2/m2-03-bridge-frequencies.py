"""M2, Chapter 3, fig:rsn-bridge-frequencies. The frequencies of the two bridges and of what pushed them.

Top row, the Millennium Bridge [@dallard2001]: the lateral modes that swayed, a little under 0.5 Hz (centre, first),
about 0.8 Hz (south, first) and 1.0 Hz (centre, second); the sideways push of walkers, at half the rate of their
steps, near 1 Hz; their vertical push, one per step, near 2.0 Hz. Dallard et al. found that any bridge with a
lateral mode below about 1.3 Hz can sway in this way.
Bottom row, the Tacoma Narrows bridge on 7 November 1940 [@fuller2000; @billah1991]: the vertical motion in eight or
nine segments at 36 a minute (0.60 Hz), the twisting at 14 a minute (0.23 Hz) and then 12 a minute (0.20 Hz), and the
rate at which the wind of that morning shed vortices from the deck, about 1 Hz by the estimate of Billah and Scanlan.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

MB_MODES = ((0.49, "centre 1"), (0.8, "south"), (1.0, "centre 2"))
TN = {"vertical": 36 / 60, "twist": 12 / 60, "twist_first": 14 / 60, "vortex": 1.0}
assert round(TN["vertical"], 2) == 0.60 and round(TN["twist"], 2) == 0.20

ALT = ("Two rows on one frequency axis from 0 to 2.4 hertz. In the row of the Millennium Bridge, dots mark its "
       "sideways modes at 0.49, 0.8 and 1.0 hertz, and a shaded band below 1.3 hertz marks the bridges that can sway"
       " like it. Hollow dots mark the sideways push of walkers near 1 hertz and their vertical push near 2 hertz. "
       "In the row of the Tacoma Narrows bridge, dots mark the twisting at 0.20 and 0.23 hertz and the vertical "
       "motion at 0.60 hertz. A hollow dot marks the vortices of the wind near 1 hertz, far from the twisting.")


@figure("m2-03-bridge-frequencies", size=(FULL, 2.2), alt=ALT)
def bridge_frequencies(c):
    f = ph.Frame(c, (0, 2.4), (0, 2), box=(0, 0, 9.0, 3.2))
    f.axes(r"f", "", xunit="Hz", xticks=[0, 0.5, 1.0, 1.5, 2.0], yticks=[], grid=False, over=0.25)
    y1, y2 = 1.45, 0.55
    c.region([f(0, y1 - 0.32), f(1.3, y1 - 0.32), f(1.3, y1 + 0.32), f(0, y1 + 0.32)], color="series1", k=0.85)
    c.text(f(1.3, y1 + 0.32), "below 1.3 Hz", pos="above left", color="series1")
    c.text(f(0.02, y1 + 0.5), "Millennium Bridge, sideways", pos="right")
    c.text(f(0.02, y2 + 0.5), "Tacoma Narrows bridge", pos="right")
    for i, (fr, name) in enumerate(MB_MODES):
        f.point(fr, y1, color="series1", r=2.4)
        up = name.startswith("south")
        c.text(f(fr, y1 + 0.05 if up else y1 - 0.05), name, pos="above" if up else "below", color="series1")
    f.point(1.0, y1 + 0.16, color="series2", r=2.4, hollow=True)
    c.text(f(1.04, y1 + 0.16), "walkers, sideways", pos="right", color="series2")
    f.point(2.0, y1, color="series2", r=2.4, hollow=True)
    c.text(f(2.0, y1 - 0.05), "walkers, vertical", pos="below", color="series2")
    f.point(TN["twist"], y2, color="series1", r=2.4)
    f.point(TN["twist_first"], y2, color="series1", r=2.4)
    c.text(f(0.215, y2 - 0.05), "twist", pos="below", color="series1")
    f.point(TN["vertical"], y2, color="series1", r=2.4)
    c.text(f(TN["vertical"], y2 - 0.05), "vertical", pos="below", color="series1")
    f.point(TN["vortex"], y2, color="series2", r=2.4, hollow=True)
    c.text(f(TN["vortex"], y2 - 0.05), "vortices of the wind", pos="below", color="series2")
    for y in (y1, y2):
        c.segment(f(0, y), f(2.4, y), color="light", width=style.GRID)
