"""E2, Chapter 7, fig:nse-amp-density. The voltage noise e_n of the OPA2134 against the frequency, on log scales from
1 Hz to 100 kHz: five dots read by eye from the curve of the data sheet [ti2024opa2134] (_e2_07.OPA_DOTS), and the
line 8 sqrt(1 + 90 Hz / f) nV/sqrt Hz of eq:nse-flicker with the corner EN_CORNER = 90 Hz. The strip from 400 Hz to
1.6 kHz is the band of the two labs of the chapter.
"""

import math

from _e2_02 import log_ticks
from _e2_07lab import EN_CORNER, OPA, OPA_DOTS

from phb.figlib import FILL, FULL, figure, style, tint
from phb.figlib import physics as ph

EN = OPA[0] / 1e-9                           # nV/sqrt Hz


def model(f: float) -> float:
    return EN * math.sqrt(1 + EN_CORNER / f)


assert abs(model(1) - 76.3) < 0.1 and abs(model(10) - 25.3) < 0.1 and abs(model(100) - 11.0) < 0.1
assert all(abs(math.log10(model(f) / v)) < 0.04 for f, v in OPA_DOTS)
NAMES = {0: r"1\ \mathrm{Hz}", 1: r"10\ \mathrm{Hz}", 2: r"100\ \mathrm{Hz}", 3: r"1\ \mathrm{kHz}",
         4: r"10\ \mathrm{kHz}", 5: r"100\ \mathrm{kHz}"}

ALT = ("A graph of the voltage noise of the OPA2134, in nanovolts per root hertz on a logarithmic scale from 1 to "
       "100, against the frequency from 1 hertz to 100 kilohertz, also logarithmic. Five dots read from the data "
       "sheet lie at about 80 at 1 hertz, 25 at 10 hertz, 12 at 100 hertz and 8 at 1 and 10 kilohertz. A curve "
       "passes close to them: flat at 8 above 1 kilohertz and rising towards low frequencies, with its corner at 90 "
       "hertz. A shaded strip from 400 hertz to 1.6 kilohertz marks the band of the labs.")


@figure("e2-07-amp-density", size=(FULL, 2.2), alt=ALT)
def density(c):
    f = ph.Frame(c, (0, 5), (0, 2), box=(0, 0, 3.9, 1.75))
    lo, hi = math.log10(400), math.log10(1600)
    c.path([f(lo, 0), f(hi, 0), f(hi, 2), f(lo, 2)], color=None, closed=True, fill=tint("accent", 0.85), layer=FILL)
    f.axes("f", r"e_\mathrm{n}", "", r"nV/\sqrt{Hz}", xticks=[], yticks=[0, 1, 2], yticklabels=["1", "10", "100"],
           grid=False)
    log_ticks(c, f, 0, 5, 0, NAMES)
    f.curve(lambda lg: math.log10(EN), 0, 5, n=2, color="ink", width=style.CTRL, dash="dashed")
    f.curve(lambda lg: math.log10(model(10 ** lg)), 0, 5, n=300, color="accent", width=style.CURVE)
    for fr, v in OPA_DOTS:
        c.point(f(math.log10(fr), math.log10(v)))
    c.label(f(2.0, math.log10(model(100)) + 0.05), r"f_\mathrm{c} = 90\ \mathrm{Hz}", pos="above right",
            size="footnotesize")
    c.label(f(4.95, math.log10(EN)), r"8\ \mathrm{nV}/\sqrt{\mathrm{Hz}}", pos="above left", size="footnotesize")
    c.text(f((lo + hi) / 2, 1.85), "labs", pos="center", size="footnotesize")
    c.text(f(0.15, 0.3), "dots: data sheet", pos="right", size="footnotesize", color="muted")
