"""M2, Chapter 9, fig:fou-exr-lines. The one-sided amplitude spectrum of a periodic voltage for exr:fou-read-lines:
the mean 0.5 V at f = 0 and the harmonics 2.0, 1.0 and 0.5 V at 400, 800 and 1200 Hz, each bar with its value."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Four bars on a frequency axis from 0 to 1.6 kilohertz. At 0 a bar of 0.5 volts, the mean. At 400 hertz a bar "
       "of 2.0 volts, at 800 hertz 1.0 volt and at 1200 hertz 0.5 volts. Each bar has its value written on top.")

LINES = ((0, 0.5), (400, 2.0), (800, 1.0), (1200, 0.5))


@figure("m2-09-exr-lines", size=(FULL, 2.2), alt=ALT)
def exr_lines(c):
    fr = ph.Frame(c, (-60, 1600), (0, 2.4), box=(0, 0, 8.0, 3.0))
    fr.axes("f", "\\text{amplitude}", "Hz", "V", xticks=[0, 400, 800, 1200, 1600], yticks=[0, 1, 2], grid=True)
    for f, v in LINES:
        c.segment(fr(f, 0), fr(f, v), color="accent", width=style.VECTOR * 2.2)
        c.label(fr(f, v), f"{v:.1f}", pos="above", gap=2)
