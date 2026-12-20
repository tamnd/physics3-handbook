"""M2, Chapter 4, fig:cpl-determinant. D = det(K - omega^2 M) = (k + k_c - m omega^2)^2 - k_c^2 against omega^2 for
m = 0.5 kg, k = 50 N/m and k_c = 5, 10, 20 N/m. Every curve is zero at omega^2 = k/m = 100 s^-2, and again at
(k + 2k_c)/m = 120, 140, 180 s^-2."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the determinant D, in newtons squared per metre squared, against omega squared from 60 to 200 "
       "per second squared, for three coupling springs. Each curve is a parabola that opens upward. All three "
       "cross zero at 100 per second squared. The second zero is at 120 for k c equal to 5 newtons per metre, at "
       "140 for 10, and at 180 for 20. The stronger the coupling, the deeper the dip between the zeros.")

M, K = 0.5, 50.0


@figure("m2-04-determinant", size=(FULL, 2.6), alt=ALT)
def determinant(c):
    c.view(0, 10.6, 0, 5.2)
    f = ph.Frame(c, (60, 200), (-700, 1500), box=(1.3, 0.5, 8.6, 4.6))
    f.axes(r"\omega^2", "D", "s^{-2}", "N^2/m^2", xticks=[60, 80, 100, 120, 140, 160, 180, 200],
           yticks=[-500, 0, 500, 1000, 1500], xat=-700)
    c.path([f(60, 0), f(200, 0)], color="muted", width=0.5)
    for i, kc in enumerate((5.0, 10.0, 20.0)):
        def d(w2, kc=kc):
            return (K + kc - M * w2) ** 2 - kc ** 2
        col, dash = f"series{i + 1}", style.SERIES_DASH[i]
        hi = (K + kc + (1500 + kc ** 2) ** 0.5) / M
        pts = f.curve(d, 60, min(200, hi), color=col, dash=dash, width=1.0)
        for z in (K / M, (K + 2 * kc) / M):
            f.point(z, 0, r=1.9, color=col)
        if kc < 15:
            at, pos = ((K + kc + (1000 + kc ** 2) ** 0.5) / M, 1000), ("left" if kc < 7 else "below right")
        else:
            at, pos = ((K + kc) / M, -kc ** 2), "below"
        c.label(f(*at), rf"k_\mathrm{{c}} = {kc:.0f}\ \mathrm{{N/m}}", pos=pos, color=col)
        del pts
