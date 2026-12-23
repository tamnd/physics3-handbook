"""F2, Chapter 12, fig:sys-exr-temp. Michelson's values of 1879 against the temperature of each set.

Panel (a): the 100 values in air, as printed [@michelson1880, pp. 135 to 138; data/F2/michelson-1879], against the
temperature in degrees Fahrenheit, with the straight line of least squares through them. Panel (b): the same values
less the mean of their day, against the temperature less the mean temperature of that day, with the line through the
origin that fits them. The slope falls from 2.42 to 0.34 km/s per degree.
"""

from _f2_12 import MI_TF, MI_V, MT_A, MT_B, MT_BW, MT_TD, MT_VD

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert 55 < MI_TF.min() and MI_TF.max() < 93 and 299600 <= MI_V.min() and MI_V.max() < 300100
assert -13 < MT_TD.min() and MT_TD.max() < 12 and -200 < MT_VD.min() and MT_VD.max() < 200
assert round(MT_A + MT_B * 58) == 299808 and round(MT_A + MT_B * 90) == 299885

ALT = ("Two scatter plots. (a) 100 dots of Michelson's speed of light in air, from 299 620 to 300 070 kilometres per "
       "second, against the temperature from 58 to 90 degrees Fahrenheit. A straight line rises from 299 808 at 58 "
       "degrees to 299 885 at 90 degrees. (b) The same 100 values less the mean of their day, from minus 187 to plus "
       "172, against the temperature less the mean of the day, from minus 12 to plus 10 degrees. A line through the "
       "origin is almost flat.")


@figure("f2-12-exr-temp", size=(FULL, 2.9), panels=2, share=False, aspect="auto", alt=ALT)
def exr_temp(a, b):
    f = ph.Frame(a, (55, 93), (299600, 300100), box=(0, 0, 2.3, 2.3))
    f.axes(r"T", "V", r"{}^\circ\mathrm{F}", r"\mathrm{km/s}", xticks=(60, 70, 80, 90),
           yticks=(299600, 299700, 299800, 299900, 300000, 300100),
           yticklabels=("299\\,600", "299\\,700", "299\\,800", "299\\,900", "300\\,000", "300\\,100"),
           grid=False, over=0.1)
    for t, v in zip(MI_TF, MI_V):
        f.point(float(t), float(v), color="accent", r=1.3)
    a.segment(f(58, MT_A + MT_B * 58), f(90, MT_A + MT_B * 90), color="ink", width=style.CTRL)
    g = ph.Frame(b, (-14, 12), (-200, 200), box=(0, 0, 2.3, 2.3))
    g.axes(r"T - \bar{T}_\text{day}", r"V - \bar{V}_\text{day}", r"{}^\circ\mathrm{F}", r"\mathrm{km/s}",
           xticks=(-10, -5, 0, 5, 10), yticks=(-200, -100, 0, 100, 200), grid=False, over=0.1)
    for t, v in zip(MT_TD, MT_VD):
        g.point(float(t), float(v), color="accent", r=1.3)
    b.segment(g(-13, MT_BW * -13), g(11, MT_BW * 11), color="ink", width=style.CTRL)
