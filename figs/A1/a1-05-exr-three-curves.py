"""A1, Chapter 5, fig:spc-exr-three-curves (exr:spc-three-curves). The spectra of three stars A, B and C, taken as
black bodies at 9000, 6000 and 4000 K (eq:spc-planck), each scaled so that its peak has the height 1, against the
wavelength from 0 to 2000 nm, with a grid every 100 nm so that the peaks can be read. The visible band, 400 to 700
nm, is a strip of colour along the axis. The temperatures are not printed: the exercise finds them.

The program checks the peaks that the solution reads: 322, 483 and 724 nm (eq:spc-wien).
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _a1_05 as s

STARS = (("A", 9000.0, "series3"), ("B", 6000.0, "series1"), ("C", 4000.0, "series2"))
PEAK = {n: s.peak_nm(t) for n, t, _ in STARS}
assert [round(PEAK[n]) for n in "ABC"] == [322, 483, 724]


def rel(nm: float, t: float) -> float:
    """The spectrum of a black body at t, scaled to 1 at its peak."""
    return s.exitance(max(nm, 30.0) * 1e-9, t) / s.exitance(s.peak_nm(t) * 1e-9, t)


XR, YR = (0.0, 2000.0), (0.0, 1.15)

ALT = ("Three smooth humped curves labelled A, B and C against the wavelength from 0 to 2000 nanometres, each scaled "
       "to the same peak height of 1, with a grid line every 100 nanometres. A strip of colour along the axis marks "
       "the visible band from 400 to 700 nanometres. Curve A peaks near 320 nanometres, in the ultraviolet, curve B "
       "near 480 nanometres, inside the visible band, and curve C near 720 nanometres, just beyond the red end. The "
       "curve whose peak lies at the longer wavelength is also the broader one.")


@figure("a1-05-exr-three-curves", size=(FULL, 2.4), aspect="auto", alt=ALT)
def three_curves(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 9.0, 3.2))
    for x in range(100, 2000, 100):
        c.segment(f(x, 0), f(x, 1.0), color="light", width=style.CONSTR)
    f.axes(r"\lambda", "", "nm", "", xticks=[0, 400, 800, 1200, 1600, 2000], yticks=[0, 0.5, 1.0])
    c.text(f(0, YR[1]), "relative power", pos="above right", gap=6)
    s.colour_strip(c, f, 0.0, 0.04, lo=400, hi=700, step=2.0)
    for name, t, col in STARS:
        f.curve(lambda x, t=t: rel(x, t), 60, 2000, color=col, n=600)
        c.label(f(PEAK[name], 1.0), rf"\mathrm{{{name}}}", pos="above", gap=2, color=col)
