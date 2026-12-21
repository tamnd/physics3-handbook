"""M1, Chapter 5, fig:cart-lab-momentum-table. The total momentum before and after the five runs of the sample
record of the lab, with error bars."""

from phb.figlib import FULL, figure

from _m1_05 import LAB_RUNS, Frame, lab_p

ALT = ("A simulated record, not a measurement. "
       "The total momentum of the two cars before and after each of five runs, between 0.09 and 0.15 kg m/s, with "
       "error bars. Runs 1 to 3 stick and runs 4 and 5 bounce. In each run the point before and the point after "
       "agree within their error bars.")


@figure("m1-05-cart-lab-momentum-table", size=(FULL, 2.4), aspect="auto", alt=ALT)
def table(c):
    f = Frame(c, (0.4, 5.6), (0.08, 0.16), (0, 0, 9.0, 3.6))
    f.axes(xlabel="\\text{run}", ylabel="p_\\text{tot}\\,(\\mathrm{kg\\,m/s})", xticks=[1, 2, 3, 4, 5],
           yticks=[0.09, 0.10, 0.11, 0.12, 0.13, 0.14, 0.15], xat=0.08, yat=0.4,
           yticklabels=["", "0.10", "", "0.12", "", "0.14", ""])
    c.segment(f(3.5, 0.08), f(3.5, 0.16), color="muted", dash="dashed")
    c.text(f(2.0, 0.155), "stick")
    c.text(f(4.5, 0.155), "bounce")
    for i, run in enumerate(LAB_RUNS, start=1):
        pb, sb, pa, sa = lab_p(run)
        f.errbar(i - 0.12, pb, sb, color="series1")
        f.errbar(i + 0.12, pa, sa, color="series2")
        c.point(f(i - 0.12, pb), color="series1", hollow=True, r=2.2)
        c.point(f(i + 0.12, pa), color="series2", r=2.2)
    c.point(f(0.7, 0.087), color="series1", hollow=True, r=2.2)
    c.text(f(0.75, 0.087), "before", pos="right")
    c.point(f(1.7, 0.087), color="series2", r=2.2)
    c.text(f(1.75, 0.087), "after", pos="right")
