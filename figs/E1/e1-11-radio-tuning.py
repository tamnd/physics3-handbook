"""E1, Chapter 11, fig:lac-radio-tuning. The frequency f = 1/(2 pi sqrt(LC)) of an LC circuit against C, for the coil
of ex:lac-radio, L = 1.0 mH (dashed), and for L = 0.246 mH (solid). The shaded band is the medium-wave broadcast band
of ITU Region 3, 531 to 1602 kHz [@itu1975]. With 0.246 mH, a tuning capacitor from 40.1 pF to 365 pF covers the
band. The dot is 1.0 mH with 100 pF: 503 kHz."""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def freq(L, C):
    return 1 / (2 * math.pi * math.sqrt(L * C)) / 1e3        # kHz


LR = 1 / ((2 * math.pi * 531e3) ** 2 * 365e-12)
CMIN = 1 / ((2 * math.pi * 1602e3) ** 2 * LR)
assert round(LR * 1e3, 3) == 0.246 and round(CMIN * 1e12, 1) == 40.1 and round(freq(1e-3, 100e-12)) == 503

ALT = ("A graph of frequency in kilohertz against capacitance in picofarads from 0 to 400. A shaded horizontal band "
       "from 531 to 1602 kilohertz marks the medium-wave band. Two falling curves show the frequency of an LC "
       "circuit: a solid one for a coil of 0.246 millihenry that crosses the whole band as the capacitance goes from "
       "40 to 365 picofarads, and a dashed one for 1 millihenry that is below the band at 100 picofarads, at 503 "
       "kilohertz.")


@figure("e1-11-radio-tuning", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def radio_tuning(c):
    f = ph.Frame(c, (0, 400), (0, 2500), box=(0, 0, 3.6, 2.3))
    f.axes("C", "f", xunit="pF", yunit="kHz", xticks=[0, 100, 200, 300, 400], yticks=[0, 500, 1000, 1500, 2000, 2500])
    c.region([f(0, 531), f(400, 531), f(400, 1602), f(0, 1602)], color="accent", k=0.88)
    c.text(f(300, 1602), "medium wave", pos="below", size="small")
    f.curve(lambda C: freq(LR, C * 1e-12), 20, 400, color="accent")
    f.curve(lambda C: freq(1e-3, C * 1e-12), 20, 400, color="ink", width=style.VECTOR, dash="dashed")
    f.point(CMIN * 1e12, 1602, r"40.1\ \mathrm{pF}", pos="right", r=2.2, color="accent", lcolor="ink")
    f.point(365, 531, r"365\ \mathrm{pF}", pos="above right", r=2.2, color="accent", lcolor="ink")
    f.point(100, freq(1e-3, 100e-12), r"503\ \mathrm{kHz}", pos="below left", r=2.2)
    c.label(f(30, 2350), r"0.246\ \mathrm{mH}", pos="right", color="accent")
    c.label(f(60, 700), r"1.0\ \mathrm{mH}", pos="below left")
