"""M1, Chapter 5, fig:airbag-curves. Two force-time curves with the same area: a head stopped by a hard
steering wheel and by an airbag."""

from phb.figlib import WIDE, figure, tint

from _m1_05 import HEAD_J, HEAD_T1, HEAD_T2, Frame, half_sine

ALT = ("Two force-time curves that stop the same head. The steering wheel gives a tall narrow pulse, up to "
       "about 18 kN in 6 ms. The airbag gives a low wide pulse, up to about 1.8 kN over 60 ms. The two shaded "
       "areas are equal: both are the same impulse, 69 N s.")


@figure("m1-05-airbag-curves", size=(WIDE, 2.5), alt=ALT)
def airbag(c):
    hard, soft = half_sine(HEAD_J, HEAD_T1), half_sine(HEAD_J, HEAD_T2)
    assert abs(hard(HEAD_T1 / 2) - 18181) < 1 and abs(soft(HEAD_T2 / 2) - 1818) < 1
    f = Frame(c, (0, 70), (0, 20), (0.6, 0.3, 8.4, 4.6))
    f.axes(xlabel="t\\,(\\mathrm{ms})", ylabel="F\\,(\\mathrm{kN})", xticks=[0, 10, 20, 30, 40, 50, 60, 70],
           yticks=[0, 5, 10, 15, 20], grid=True)
    for F, tau, col, dash in ((hard, HEAD_T1, "series2", "solid"), (soft, HEAD_T2, "series1", "dashed")):
        pts = f.fn(lambda t: F(t / 1000) / 1000, 0, tau * 1000)
        c.path(pts + [f(0, 0)], color=None, closed=True, fill=tint(col, 0.8))
        c.curve(pts, color=col, dash=dash)
    c.text(f(5, 17), "steering wheel", pos="right", color="series2", size="footnotesize")
    c.text(f(30, 2.6), "airbag", pos="above", color="series1", size="footnotesize")
