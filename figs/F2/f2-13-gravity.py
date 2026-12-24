"""F2, Chapter 13, fig:rpt-gravity. Normal gravity against latitude, and the sizes that matter in a comparison.

(a) The normal gravity gamma_0 on the WGS 84 ellipsoid (gamma0(), eq:rpt-somigliana) from the equator to the pole,
with dots at Hanoi and Oslo, the places of the data set normal-gravity, and a hollow dot at PHI_SIM, where gamma_0 is
the 9.8100 m/s^2 of the simulated readings. (b) Six sizes in m/s^2 on a logarithmic axis, as bars from 10^-7: the
change from the equator to the pole, the expanded uncertainty of the lab, the change over 1 km of height, the rms
gravity disturbance on land (HD_RMS), the change over 10 m of height, and the second-order term at 1 km.
"""

import math

from _f2_13b import FB_UX, HD_RMS, NG_0, NG_90, NG_Q1K, PHI_SIM, gamma0, grad

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

PLACES = ((21.03, r"\text{Hanoi}", "below right"), (59.91, r"\text{Oslo}", "below right"))
assert f"{gamma0(21.03):.6f}" == "9.786978" and f"{gamma0(59.91):.6f}" == "9.819106"
SIZES = ((NG_90 - NG_0, r"\text{equator to pole}", "muted"),
         (FB_UX, r"U \text{ of the lab}", "accent"),
         (grad(45) * 1000, r"1\ \mathrm{km} \text{ of height}", "muted"),
         (HD_RMS, r"\text{disturbance, rms on land}", "muted"),
         (grad(45) * 10, r"10\ \mathrm{m} \text{ of height}", "muted"),
         (NG_Q1K, r"\text{second order at } 1\ \mathrm{km}", "muted"))
LOGS = [math.log10(v) for v, _, _ in SIZES]
assert [f"{v:.2g}" for v, _, _ in SIZES] == ["0.052", "0.029", "0.0031", "0.00048", "3.1e-05", "7.2e-07"]
assert all(-7 < x < -1 for x in LOGS) and LOGS == sorted(LOGS, reverse=True)

ALT = ("Two panels. (a) Normal gravity in m/s^2, marked 9.78, 9.80 and 9.82, against latitude in degrees, from 0 to "
       "90: a curve that rises slowly from 9.780 at 0, more steeply in the middle, and flattens to 9.832 at 90. Dots on "
       "the curve mark Hanoi at 21 degrees and Oslo at 60 degrees, and a hollow dot marks the simulation at 49.2 "
       "degrees and 9.810. (b) Six horizontal bars on a logarithmic axis of size in m/s^2, marked from 10^-7 to "
       "10^-1, from the top: equator to pole, 0.052; U of the lab, 0.029, in colour; 1 km of height, 0.0031; "
       "disturbance, rms on land, 0.00048; 10 m of height, 0.000031; second order at 1 km, 0.00000072.")


@figure("f2-13-gravity", size=(FULL, 2.5), panels=2, share=False, ratios=(1, 1.5), alt=ALT)
def gravity(a, b):
    f = ph.Frame(a, (0, 90), (9.776, 9.836), box=(0, 0, 1.9, 1.7))
    f.axes(r"\varphi", r"\gamma_0", r"{}^\circ", "m/s^2", xticks=(0, 30, 60, 90), yticks=(9.78, 9.80, 9.82),
           grid=True, over=0.1)
    f.curve(gamma0, 0, 90, color="accent", width=style.CURVE)
    for phi, name, pos in PLACES:
        f.point(phi, gamma0(phi), color="ink", r=2.0)
        a.label(f(phi, gamma0(phi)), name, pos=pos, gap=2.5)
    f.point(PHI_SIM, gamma0(PHI_SIM), color="ink", r=2.2, hollow=True)
    a.label(f(PHI_SIM, gamma0(PHI_SIM)), r"\text{simulation}", pos="above left", gap=3)

    x0, w = 1.6, 2.0
    g = ph.Frame(b, (-7, -1), (0, 6), box=(x0, 0, x0 + w, 2.3))
    g.axes(r"\text{size}", "", "m/s^2", "", xticks=range(-7, 0, 2), yticks=(),
           xticklabels=[f"10^{{{k}}}" for k in range(-7, 0, 2)], grid=False, over=(0.1, 0.0))
    for i, ((v, name, col), x) in enumerate(zip(SIZES, LOGS)):
        y = 5.5 - i
        b.polygon([g(-7, y - 0.3), g(x, y - 0.3), g(x, y + 0.3), g(-7, y + 0.3)], color=col, width=style.CONSTR,
                  fill=tint(col, 0.55 if col == "accent" else 0.75))
        b.label(g(-7, y), name, pos="left", gap=3)
