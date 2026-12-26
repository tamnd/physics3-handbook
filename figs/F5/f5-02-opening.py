"""F5, Chapter 2, fig:flt-opening. The drift of the clock of the Patriot battery at Dhahran and the shift of its
range gate.

The dots are the table of Appendix II of the GAO report (gao1992): the inaccuracy of the time, in seconds, and the
shift of the range gate, in metres, after 0 to 100 hours of continuous running. The line of panel (a) is Drift of
examples/F5/floats: the count of tenths of a second times what chopping 1/10 after 23 binary digits drops,
0.1 × 2^-20 s. The marks of panel (b) are the 20 percent shift seen after 8 hours and the 50 percent at which the
system no longer tracked a Scud, after about 20 hours, both from the text of the report.
"""

from _f5_02 import GAO_ERR, GAO_HOURS, GAO_SHIFT, drift

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

for h, e in zip(GAO_HOURS, GAO_ERR):
    assert abs(drift(h) - e) <= 0.00005

ALT = ("Two graphs against the hours of continuous running, from 0 to 100. (a) The error of the clock in seconds, from "
       "0 to 0.4: seven dots lie on a straight line from 0 at 0 hours to 0.343 at 100 hours, and the line is labelled chopped 1/10. (b) The shift of the "
       "range gate in metres, from 0 to 800: seven dots on a straight line from 0 to 687 at 100 hours. The dot at 8 "
       "hours is joined by a short line to the label 20 percent, and the dot at 20 hours to the label 50 percent, no tracking.")


@figure("f5-02-opening", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def opening(a, b):
    f = ph.Frame(a, (-4, 108), (-0.02, 0.42), box=(0, 0, 2.3, 1.7))
    f.axes("\\text{running time}", "\\text{error}", "h", "s", xticks=[0, 20, 40, 60, 80, 100],
           yticks=[0, 0.1, 0.2, 0.3, 0.4], yticklabels=["0", "0.1", "0.2", "0.3", "0.4"], grid=False, xat=-0.02)
    f.curve(lambda h: drift(h), 0, 104, color="accent", width=style.VECTOR)
    for h, e in zip(GAO_HOURS, GAO_ERR):
        f.point(h, e, r=1.8)
    a.text(f(100, 0.3433), "0.343 s", pos="above left")
    a.text(f(62, 0.12), "chopped 1/10", pos="below right", color="accent")
    a.caption = "error of the clock"

    g = ph.Frame(b, (-4, 108), (-30, 840), box=(0, 0, 2.3, 1.7))
    g.axes("\\text{running time}", "\\text{shift}", "h", "m", xticks=[0, 20, 40, 60, 80, 100],
           yticks=[0, 200, 400, 600, 800], grid=False, xat=-30)
    b.path(g.pts(GAO_HOURS, GAO_SHIFT), color="ink", width=style.VECTOR)
    for h, s in zip(GAO_HOURS, GAO_SHIFT):
        g.point(h, s, r=1.8)
    g.point(8, 55, r=2.2, color="accent")
    g.point(20, 137, r=2.2, color="accent")
    b.segment(g(10, 55), g(37, 55), color="accent", width=style.AXIS)
    b.segment(g(22, 137), g(37, 150), color="accent", width=style.AXIS)
    b.text(g(37, 55), "20\\%", pos="right", color="accent")
    b.text(g(37, 150), "50\\%, no tracking", pos="right", color="accent")
    b.text(g(100, 687), "687 m", pos="above left")
    b.caption = "shift of the range gate"
