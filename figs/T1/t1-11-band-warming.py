"""T1, Chapter 11, fig:mxr-band-warming. The warming of a band of rubber stretched fast, against the stretch.

The rise of the temperature W/(rho c) of eq:mxr-band-work, from warming() of _t1_11, with mu = 0.40 MPa and
rho c = 920 x 1880 = 1.73e6 J/(m3 K), for lam from 1 to 5. The dots mark lam = 2 and 4. Asserted: rho c and the two
rises, 0.23 K and 1.56 K, as in ex:mxr-band-twice.
"""

from _t1_11 import C_R, RHO_R, warming

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

assert round(RHO_R * C_R / 1e6, 2) == 1.73
D2, D4 = warming(2.0), warming(4.0)
assert round(D2, 2) == 0.23 and round(D4, 2) == 1.56

ALT = ("A graph of the warming of a band of natural rubber in kelvin, from 0 to 3, against the stretch, from 1 "
       "to 5 times its natural length. The curve starts flat at zero and bends upward, to about 2.6 kelvin at 5 "
       "times. Two dots mark 0.23 kelvin at twice the length and 1.56 kelvin at four times.")


@figure("t1-11-band-warming", size=(WIDE, 2.4), alt=ALT)
def band_warming(c):
    f = ph.Frame(c, (1, 5), (0, 3), box=(0, 0, 3.0, 1.8))
    f.axes(r"\lambda", r"\Delta T", "", r"\mathrm{K}", xticks=[1, 2, 3, 4, 5], yticks=[0, 1, 2, 3], grid=True,
           over=0.12)
    f.curve(warming, 1, 5, color="series5")
    f.point(2, D2, r"0.23\,\mathrm{K}", pos="above left", color="series5", r=1.9)
    f.point(4, D4, r"1.56\,\mathrm{K}", pos="above left", color="series5", r=1.9)
