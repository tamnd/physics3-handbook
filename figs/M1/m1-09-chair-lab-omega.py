"""M1, Chapter 9, fig:chair-lab-omega. The record of run B2 of the sample record of lab:swivel-chair (_m1_09.py), one
dot each 0.01 s, the pull from 4.0 s to 4.4 s, and the two line fits over 2 s: omega_1 = 1.88 rad/s at 4.0 s, omega_2 =
4.43 rad/s at 4.4 s, k = 2.36."""

from phb.figlib import FULL, MARK, figure, style, tint

from _m1_09 import AFTER, BEFORE, RUNS, T_MOVE, T_PULL, Frame, chair_record, fit_line, ratio

RUN = RUNS[4]
T, W = chair_record(RUN["mb"], RUN["omega0"], RUN["seed"], q=RUN["q"], r_out=RUN["r_out"], r_in=RUN["r_in"])
W1, W2, K = ratio(T, W)
assert (round(W1, 2), round(W2, 2), round(K, 2)) == (1.88, 4.43, 2.36)

ALT = ("A simulated record, not a measurement. "
       "A graph of the spin rate from the gyroscope against time, 0 to 7 seconds, one dot each hundredth of a "
       "second. The dots lie near 2.0 radians per second and fall slowly to 1.9 at 4.0 seconds. In a grey band "
       "from 4.0 to 4.4 seconds they rise to 4.4, and then fall slowly to 4.1 at 7 seconds. Two straight black "
       "lines fit the dots before and after the band; open circles mark omega 1 = 1.88 and omega 2 = 4.43.")


@figure("m1-09-chair-lab-omega", size=(FULL, 2.5), alt=ALT)
def omega(c):
    f = Frame(c, (0, 7), (0, 5), (0, 0, 8.0, 3.6))
    f.axes(xlabel=r"t\ (\mathrm{s})", ylabel=r"\omega_z\ (\mathrm{rad/s})", xticks=[0, 1, 2, 3, 4, 5, 6, 7],
           yticks=[0, 1, 2, 3, 4, 5])
    c.path([f(T_PULL, 0), f(T_PULL + T_MOVE, 0), f(T_PULL + T_MOVE, 5), f(T_PULL, 5)], color=None, closed=True,
           fill=tint("muted", 0.85), layer=0)
    for t, w in zip(T, W):
        c.point(f(t, w), r=0.55, color="accent")
    for (t0, t1), te in ((BEFORE, T_PULL), (AFTER, T_PULL + T_MOVE)):
        a0, a1 = fit_line(T, W, t0, t1)
        lo, hi = (t0, te) if te > t0 else (te, t1)
        c.path([f(lo, a0 + a1 * lo), f(hi, a0 + a1 * hi)], color="ink", width=style.VECTOR, layer=MARK)
    c.point(f(T_PULL, W1), hollow=True, r=2.6)
    c.point(f(T_PULL + T_MOVE, W2), hollow=True, r=2.6)
    c.label(f(T_PULL, W1), r"\omega_1 = 1.88", pos="below left", size="footnotesize")
    c.label(f(T_PULL + T_MOVE, W2), r"\omega_2 = 4.43", pos="above right", size="footnotesize")
