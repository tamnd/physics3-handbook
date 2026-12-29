"""E4, Chapter 3, fig:fim-working-point. The working points of a rod, a sphere and a disc of one magnet material.

The second quadrant as in fig:fim-second-quadrant (the frame and the numbers of _e4_03c): H in MA/m from -2 to 0
across, B in T from 0 to 1.45 up. The line of B (ink) is eq:fim-recoil with B_r = 1.3 T and mu_rec = 1.05. The loop of
mu0 M with its knee near H_cJ = -1.5e6 A/m is drawn faintly (thin grey). The load lines (accent) are eq:fim-load-line,
B = -mu0 (1 - N)/N H, straight lines through the origin, drawn to the edge of the plot:
  a rod 3 mm across and 30 mm long, N_c = 1 - 15/sqrt(15^2 + 1.5^2) = 0.0050 (eq:fim-cylinder-centre), so steep that
  it runs almost up the axis of B; it meets the line of B at B = 1.29 T, H = -5.13e3 A/m;
  a sphere, N_d = 1/3, the load line B = -2 mu0 H, meeting it at B = 0.852 T, H = -3.39e5 A/m (ex:fim-ndfeb-sphere);
  a disc 10 mm across and 3 mm thick, N_c = 1 - 1.5/5.220 = 0.713, slope -0.403 mu0, meeting it at B = 0.361 T,
  H = -7.12e5 A/m (ex:fim-disc-working-point).
Each working point is a dot labelled with its B. Asserted: these numbers, and that each point lies on both lines.
"""

import numpy as np

from _e4_03c import BR, HCB, HCJ, MU0, Quad, b_line, mu0m, n_centre, working
from phb.figlib import FULL, figure, style

H0, B1 = -2.0, 1.6
MAGNETS = [("rod", n_centre(3.0, 30.0), "N_\\mathrm{c}", "{:.4f}"),
           ("sphere", 1 / 3, "N_\\mathrm{d}", None),
           ("disc", n_centre(10.0, 3.0), "N_\\mathrm{c}", "{:.3f}")]
POINTS = [working(n) for _, n, _, _ in MAGNETS]
assert [f"{n:.4f}" for _, n, _, _ in MAGNETS[:2]] == ["0.0050", "0.3333"] and f"{MAGNETS[2][1]:.3f}" == "0.713"
assert [f"{b:.3g}" for _, b in POINTS] == ["1.29", "0.852", "0.361"]
assert abs(POINTS[0][0] + 5.13e3) < 0.005e3 and abs(POINTS[1][0] + 3.39e5) < 0.005e5
assert abs(POINTS[2][0] + 7.12e5) < 0.005e5
for (_, n, _, _), (h, b) in zip(MAGNETS, POINTS):
    assert abs(b - b_line(h)) < 1e-12 and abs(b + MU0 * (1 - n) / n * h) < 1e-12

ALT = ("A plot of the second quadrant: H in MA/m across, from minus 2 on the left to 0 on the right, and B in tesla "
       "up, from 0 to 1.6, with the vertical axis on the right at H = 0. A straight ink line, the line of B, falls "
       "from 1.3 on the vertical axis to the horizontal axis near minus 1 MA/m. A thin grey curve, the loop of mu "
       "zero M, runs almost flat at about 1.3 to the left and drops at a knee near minus 1.5 MA/m. Three straight "
       "accent lines, the load lines, start at the origin and rise to the left. The load line of the rod, N c = "
       "0.0050, is so steep that it runs almost up the vertical axis, and it meets the line of B at a dot marked "
       "1.29 T. The load line of the sphere, N d = 1/3, is less steep and meets it at a dot marked 0.852 T. The "
       "load line of the disc, N c = 0.713, is shallow and meets it far down, at a dot marked 0.361 T.")


@figure("e4-03-working-point", size=(FULL, 2.9), alt=ALT)
def working_point(c):
    q = Quad(c, H0, B1, 4.0, 2.3)
    q.axes((-2, -1.5, -1, -0.5), (0.5, 1.0), "B\\;(\\mathrm{T})")
    # the loop of mu0 M, faint
    hs = np.concatenate([np.linspace(HCJ, HCJ + 0.42e6, 120), np.linspace(HCJ + 0.42e6, 0, 60)[1:]])
    c.path(np.array([q(h, mu0m(h)) for h in hs]), color="muted", width=style.CONSTR)
    c.label(q(-1.75e6, mu0m(-1.2e6)), "\\mu_0M", pos="center", color="muted")
    # the line of B
    c.path([q(HCB, 0), q(0, BR)], color="ink", width=style.CURVE)
    c.label(q(-0.8e6, b_line(-0.8e6)), "B", pos="below right", gap=3)
    # the load lines, to the top or the left edge of the plot, with the working points
    for (name, n, sym, form), (h, b) in zip(MAGNETS, POINTS):
        k = MU0 * (1 - n) / n                     # B = -k H
        hend = max(H0 * 1e6, -B1 / k)
        c.path([q(0, 0), q(hend, -k * hend)], color="accent", width=style.VECTOR)
        c.point(q(h, b), r=2.0)
        value = "\\tfrac13" if form is None else form.format(n)
        words = f"{name}, ${sym} = {value}$"
        if name == "rod":
            c.label(q(h, b), f"{b:.3g}\\ \\mathrm{{T}}", pos="right", gap=3)
            c.text(q(0, 1.47), words, pos="right", gap=3, color="accent")
        elif name == "sphere":
            c.label(q(h, b) + (0.12, -0.08), f"{b:.3g}\\ \\mathrm{{T}}", pos="right", gap=0)
            hb = -1.12 / k
            c.text(q(hb, 1.12) - (0.05, 0), words, pos="left", gap=3, color="accent")
        else:
            c.label(q(h, b) + (0.27, 0), f"{b:.3g}\\ \\mathrm{{T}}", pos="right", gap=0)
            c.text(q(-1.3e6, k * 1.3e6), words, pos="above right", gap=3, color="accent")
