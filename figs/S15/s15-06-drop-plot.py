"""S15, Chapter 6, fig:imp-drop-plot (lab:imp-drop, tbl:imp-drop): SIMULATED readings. Drop 1 of each kind of
the table (TR_BARE and TR_PAD of _s15_06d.py): the z reading of phyphox "Acceleration with g" every 5 ms against
the time. The reading is g while the hand holds the box, 0 in free fall, a peak in the stop, and g again at rest.
No padding (ink): a peak of about 110 m/s^2 about 50 ms wide; padding (accent): a peak of about 60 m/s^2 about
100 ms wide. The dashed lines mark g and 8g, the top of the range of some phones.
"""

from _s15_06d import G, G8, TR_BARE, TR_PAD

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert 100 < TR_BARE["peak"] < 120 and 55 < TR_PAD["peak"] < 70

ALT = ("A graph of simulated readings: the reading of the phone in metres per second squared, "
       "from minus 10 to 130, against the time "
       "t in seconds, from 0 to 0.6. Two traces lie on top of each other at about 10 until 0.1 seconds and at "
       "zero until about 0.42 seconds. Then one trace, marked no padding, rises to a narrow peak of about 110 and "
       "falls back to about 10 by 0.47 seconds. The other trace, marked padding, rises to a lower, wider peak of "
       "about 60 and comes back to about 10 by 0.52 seconds. Both stay at about 10 to the end. Dashed lines "
       "across the graph at about 10 and about 78 are marked g and 8g.")


@figure("s15-06-drop-plot", size=(5.0, 2.2), alt=ALT)
def drop_plot(c):
    f = ph.Frame(c, (0, 0.6), (-10, 130), box=(0.0, 0.0, 4.2, 1.75))
    f.axes("t", r"\text{reading}", "s", "m/s^2", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6],
           xticklabels=["0", "0.1", "0.2", "0.3", "0.4", "0.5", "0.6"], yticks=[0, 40, 80, 120], grid=False,
           over=(0.2, 0.12))
    for y, name in ((G, "g"), (G8, "8g")):
        c.path([tuple(f(0, y)), tuple(f(0.6, y))], color="muted", width=style.CONSTR, dash="dashed")
        c.label(f(0.6, y), name, pos="right")
    c.path([tuple(p) for p in f.pts(TR_PAD["ts"], TR_PAD["rs"])], color="accent", width=style.CURVE)
    c.path([tuple(p) for p in f.pts(TR_BARE["ts"], TR_BARE["rs"])], color="ink", width=style.CURVE)
    c.text(f(0.468, 104), "no padding", pos="right")
    c.text(f(0.53, 42), "padding", pos="right")
