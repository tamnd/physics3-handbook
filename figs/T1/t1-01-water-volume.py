"""T1, Chapter 1, fig:tem-water-volume. The volume of one gram of water at one standard atmosphere, 0 to 12 °C.

V = 1/rho with the density of Tanaka and others (2001) from _t1_01, in cm^3. The minimum is at 3.98 °C, where
V = 1.000025 cm^3; at 0 °C V = 1.000157 cm^3, and the same volume comes back at 8.14 °C (the dashed line). All
asserted, with V = 1.000500 cm^3 at 12 °C.
"""

from _t1_01 import water_rho

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def vol(t):
    return 1 / water_rho(t)


TS = [0.01 * k for k in range(1201)]
TMIN = min(TS, key=vol)
lo, hi = 4.0, 12.0
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if vol(mid) < vol(0.0) else (lo, mid)
assert round(TMIN, 2) == 3.98 and round(vol(TMIN), 6) == 1.000025 and round(vol(0.0), 6) == 1.000157
assert round(lo, 2) == 8.14 and round(vol(12.0), 6) == 1.0005

ALT = ("A graph of the volume of one gram of water in cubic centimetres, from 1.0000 to 1.0005, against the "
       "temperature from 0 to 12 degrees Celsius. The curve falls from 1.00016 at 0 degrees to a minimum of 1.00003 "
       "at 3.98 degrees, and rises again to 1.0005 at 12 degrees. A dashed level line joins the points at 0 and "
       "near 8 degrees, which have the same volume.")


@figure("t1-01-water-volume", size=(WIDE, 2.4), alt=ALT)
def water_volume(c):
    f = ph.Frame(c, (0, 12), (1.0, 1.0005), box=(0, 0, 3.2, 2.0))
    f.axes(r"\theta", "V", r"^\circ C", "cm^3", xticks=[0, 2, 4, 6, 8, 10, 12],
           yticks=[1.0, 1.0001, 1.0002, 1.0003, 1.0004, 1.0005],
           yticklabels=["1.0000", "1.0001", "1.0002", "1.0003", "1.0004", "1.0005"], over=0.15)
    f.curve(vol, 0, 12, color="accent")
    c.path([f(0, vol(0)), f(lo, vol(0))], color="muted", width=style.CTRL, dash="dashed")
    f.point(0, vol(0), r=2.0)
    f.point(lo, vol(0), r=2.0)
    f.point(TMIN, vol(TMIN), color="accent", r=2.2)
    c.label(f(TMIN, vol(TMIN)), r"3.98\,^\circ\mathrm{C}", pos="below", gap=3)
