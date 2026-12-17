"""M1, Chapter 5, fig:opening-cart-momenta. The momenta of two toy cars and their sum against time."""

from phb.figlib import FULL, figure, tint

from _m1_05 import (CAR_MA, CAR_MB, CAR_TC, Frame, car_record, cart, ground, p_and_sigma)

ALT = ("A graph of momentum against time for two toy cars. Car A starts with 0.12 kg m/s and car B with zero. "
       "At 0.3 s they collide and stick; after that each carries about 0.06 kg m/s. The sum of the two momenta "
       "stays near 0.12 kg m/s at all times, flat within its error bars.")


@figure("m1-05-opening-cart-momenta", size=(FULL, 3.5), alt=ALT)
def opening(c):
    # the two cars, before and after, over the graph
    ground(c, 0.3, 4.6, 6.0)
    cart(c, 0.5, 6.0, w=1.3, h=0.45, color="series1", label="A")
    cart(c, 2.9, 6.0, w=1.3, h=0.45, color="series2", label="B")
    c.arrow((0.6, 6.95), (1.7, 6.95), color="series1", label="v_0", pos="above")
    c.text((2.45, 7.45), "before", size="footnotesize")
    ground(c, 5.6, 10.0, 6.0)
    cart(c, 6.4, 6.0, w=1.3, h=0.45, color="series1", label="A")
    c.rounded_rect(7.7, 6.25, 7.82, 6.55, 0.03, color="muted", fill=tint("muted", 0.5))
    cart(c, 7.82, 6.0, w=1.3, h=0.45, color="series2", label="B")
    c.arrow((7.2, 6.95), (7.8, 6.95), color="ink", label="v", pos="above")
    c.text((9.6, 7.45), "after", size="footnotesize")

    f = Frame(c, (0, 0.62), (-0.01, 0.14), (0.8, 0.3, 10.2, 5.2))
    f.axes(ylabel="p\\,(\\mathrm{kg\\,m/s})", xticks=[0.1 * i for i in range(7)],
           yticks=[0, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12], grid=True)
    c.segment(f(CAR_TC, 0), f(CAR_TC, 0.14), color="muted", dash="dashed")
    c.text(f(CAR_TC, 0.14), "collision", pos="above", size="footnotesize")
    for t, va, vb in car_record():
        pa, sa = p_and_sigma(CAR_MA, va)
        pb, sb = p_and_sigma(CAR_MB, vb)
        P, sP = pa + pb, (sa * sa + sb * sb) ** 0.5
        f.errbar(t, pa, sa, color="series1")
        f.errbar(t, pb, sb, color="series2")
        f.errbar(t + 0.008, P, sP, color="series3")
        c.point(f(t, pa), color="series1", hollow=True, r=2.0)
        c.point(f(t, pb), color="series2", r=1.8)
        c.point(f(t + 0.008, P), color="series3", r=2.2)
    c.label(f(0.36, 0.134), "P = p_A + p_B", pos="right", color="series3")
    c.label(f(0.12, 0.108), "p_A", pos="below", color="series1")
    c.label(f(0.12, 0.004), "p_B", pos="above", color="series2")
    c.label(f(0.5, 0.066), "p_A", pos="above", color="series1")
    c.label(f(0.5, 0.054), "p_B", pos="below", color="series2")
