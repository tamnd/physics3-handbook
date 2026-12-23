"""T1, Chapter 13, fig:rgs-isenthalps. Lines of constant enthalpy of nitrogen, with the inversion curve.

nitrogen-isobars.csv of data/T1/nist-webbook-real-gases [@lemmon2026], 21 isobars from 1 to 400 bar. The arrow is a
throttle from 200 bar and 300 K to 1 bar. Asserted: it ends at 269 K, and the inversion curve has the ends 141 and
489 K at 200 bar, 234 and 326 K at 380 bar, and none at 400 bar.
"""

from _t1_13 import Isobars

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

N = Isobars()
PS = sorted(N.p)
assert round(N.t_of(0.1, N.h(20.0, 300))) == 269
assert [round(t) for t in N.ends(20.0)] == [141, 489] and [round(t) for t in N.ends(38.0)] == [234, 326]
assert not N.ends(40.0)

ALT = ("Temperature against pressure for nitrogen, from 100 to 700 kelvin and from 0 to 400 bar, with eleven lines of "
       "constant enthalpy. The lines in the middle rise from the left, reach a peak and fall a little. A thick curve "
       "through the peaks starts at 607 kelvin on the left, bends to its tip near 280 kelvin and 390 bar, and comes "
       "back to 100 kelvin. The area inside it is shaded. An arrow from 300 kelvin at 200 bar follows a line down to "
       "269 kelvin at 1 bar.")


@figure("t1-13-isenthalps", size=(4.8, 3.1), alt=ALT)
def isenthalps(c):
    f = ph.Frame(c, (0, 400), (100, 700), box=(0, 0, 3.6, 2.5))
    f.axes("p", "T", r"\mathrm{bar}", r"\mathrm{K}", xticks=[0, 100, 200, 300, 400],
           yticks=[100, 200, 300, 400, 500, 600, 700], over=0.12)
    low = [(10 * p, N.ends(p)[0]) for p in PS if 2 <= p <= 38]
    high = [(10 * p, N.ends(p)[-1]) for p in PS if p <= 38]
    # the tip between the isobars of 360 and 380 bar, a fourth-degree curve through their four ends and (386, 280)
    tip = [
        (np.float64(366.1), 349), (np.float64(369.5), 345), (np.float64(373.1), 340), (np.float64(376.0), 335), (np.float64(380.0), 326), (np.float64(381.9), 320), (np.float64(383.5), 313), (np.float64(384.8), 304), (np.float64(385.6), 295),
        (386, 280),
        (np.float64(385.8), 265), (np.float64(385.4), 256), (np.float64(384.2), 247), (np.float64(382.4), 240), (np.float64(380.0), 234), (np.float64(377.8), 230), (np.float64(375.1), 226), (np.float64(370.8), 221), (np.float64(366.6), 217)]
    rim = [*high[:-1], *tip, *reversed(low[:-1])]
    c.polygon([f(0, 100), f(0, 608), *(f(*q) for q in rim), f(20, 100)], fill=tint("series5", 0.88), color=None)
    for t in (150, 200, 250, 350, 400, 450, 500, 550, 600, 650):
        d = [(10 * p, N.t_of(p, N.h(20.0, t))) for p in PS]
        d = [q for q in d if q[1] is not None]
        f.curve(([q[0] for q in d], [q[1] for q in d]), color="muted", width=style.CTRL)
    d = [(10 * p, N.t_of(p, N.h(20.0, 300))) for p in PS]
    f.curve(([q[0] for q in d], [q[1] for q in d]), color="muted", width=style.CTRL)
    f.curve(([q[0] for q in rim], [q[1] for q in rim]), color="series5", width=style.CURVE)
    c.path([f(*q) for q in reversed(d) if q[0] <= 200], color="series1", width=style.CURVE, arrow="->")
    f.point(200, 300, color="series1", r=2.2)
    c.text(f(95, 425), "cools", pos="center")
    c.text(f(330, 573), "warms", pos="center")
