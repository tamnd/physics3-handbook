"""T1, Chapter 11, fig:mxr-band-tension. The tension of an ideal rubber held at a fixed length, against T.

The law of eq:mxr-band-law, f/A0 = mu (lam - 1/lam^2), with mu proportional to T and mu = 0.40 MPa at 295 K, from
tension() of _t1_11, for lam = 1.5, 2 and 3. The solid lines run from 290 K to 340 K, the range of a room and a hair
dryer, and the dashed lines carry them back to 0 K. Asserted: the three tensions at 295 K, 0.422, 0.700 and
1.156 MPa, and their rise from 290 K to 340 K, 17 per cent of the tension at 295 K.
"""

from _t1_11 import tension

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

LAMS = (1.5, 2.0, 3.0)
COLS = ("series1", "series3", "series5")
assert [round(tension(x) / 1e6, 3) for x in LAMS] == [0.422, 0.700, 1.156]
assert all(round((tension(x, 340) - tension(x, 290)) / tension(x), 2) == 0.17 for x in LAMS)

ALT = ("A graph of the tension for each square metre of the unstretched cross-section, in megapascals, against "
       "the temperature in kelvin, from 0 to 360. Three straight lines rise from the origin, for a band held at "
       "1.5, 2 and 3 times its length. At 295 kelvin they reach 0.42, 0.70 and 1.16. They are solid from 290 to "
       "340 kelvin and dashed below.")


@figure("t1-11-band-tension", size=(WIDE, 2.4), alt=ALT)
def band_tension(c):
    f = ph.Frame(c, (0, 360), (0, 1.5), box=(0, 0, 3.0, 1.8))
    f.axes("T", r"f/A_0", r"\mathrm{K}", r"\mathrm{MPa}", xticks=[0, 60, 120, 180, 240, 300, 360],
           yticks=[0, 0.5, 1.0, 1.5], grid=True, over=0.12)
    for lam, col in zip(LAMS, COLS):
        f.curve(lambda t: tension(lam, t) / 1e6, 0, 290, color=col, dash="dashed")
        f.curve(lambda t: tension(lam, t) / 1e6, 290, 340, color=col)
        c.label(f(340, tension(lam, 340) / 1e6), rf"\lambda = {lam:g}", pos="right", gap=4, color=col)
