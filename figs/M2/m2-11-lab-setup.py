"""M2, Chapter 11, fig:wsp-lab-setup. The set-up of lab:wsp-doppler-swing, to scale in metres, for run 2 of the
simulated readings (T = 1.46 s, see _m2_11f). (a) From above: you turn on the spot at O, and the phone moves on a
circle of radius r = 1.40 m; the recording phone L is D = 4.0 m from O. The two lines from L touch the circle at the
points where the phone moves straight toward L (largest frequency) and straight away from it (smallest frequency).
(b) From the side: a person 1.75 m tall holds the cord with straight arms; arms and cord make one straight line of
length ELL = 1.50 m from the middle of the chest, at the angle theta_c = 20.7 degrees below the horizontal. The recording
phone stands on a box at the height of the circle."""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

from _m2_11f import D_LIS, ELL, RUNS, droop, radius

ALT = ("Two drawings of the lab to scale. Left, from above: you stand at the point O and turn on the spot, and the "
       "phone moves round you on a circle of radius r, 1.4 metres. The recording phone L is 4.0 metres from O. Two "
       "lines from L touch the circle. At the lower point the phone moves straight toward L, and L hears the largest "
       "frequency; at the upper point it moves straight away, and L hears the smallest frequency. Right, from the "
       "side: a person holds the cord with straight arms, and the arms and the cord make one straight line, 1.5 "
       "metres long, that slopes down at the angle theta c. The phone in its pouch is at the end, below the height of "
       "the head. The recording phone stands on a box 4.0 metres away, at the height of the phone.")

TM = RUNS[1]["Tm"]
R = radius(TM)
PHI = droop(TM)
H = 1.75


def phone(c, p, w=0.08, h=0.16, fill="accent"):
    x, y = p
    c.polygon([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)],
              fill=tint(fill, 0.55), color="ink", width=style.CTRL)


@figure("m2-11-lab-setup", size=(FULL, 2.7), panels=2, share=False, ratios=(1, 1.05), alt=ALT)
def setup(a, b):
    # (a) from above
    O, L = np.array([0.0, 0.0]), np.array([D_LIS, 0.0])
    a.circle(O, R, color="muted", width=style.CTRL)
    a.circle(O, 0.18, color="ink", width=style.CTRL, fill=tint("ink", 0.85))
    a.label(O + (0, -0.18), "O", pos="below", gap=3)
    al = math.acos(R / D_LIS)
    up, lo = R * np.array([math.cos(al), math.sin(al)]), R * np.array([math.cos(al), -math.sin(al)])
    for p in (up, lo):
        a.path([p, L], color="ink", width=style.CONSTR, dash="dashed")
        phone(a, p, 0.1, 0.1)
    # the phone moves the positive way round: away from L at the upper point, toward L at the lower one
    t_up, t_lo = np.array([-math.sin(al), math.cos(al)]), np.array([math.sin(al), math.cos(al)])
    a.arrow(up, up + 0.9 * t_up, color="accent", width=1.2)
    a.arrow(lo, lo + 0.9 * t_lo, color="accent", width=1.2)
    assert float(t_lo @ (L - lo)) > 0 and float(t_up @ (L - up)) < 0
    a.label(up + 0.9 * t_up, "f'_\\mathrm{min}", pos="above left", gap=2)
    a.label(lo, "f'_\\mathrm{max}", pos="below", gap=6)
    phone(a, L, 0.1, 0.16, fill="ink")
    a.label(L, "L", pos="right", gap=6)
    a.path([O, R * np.array([math.cos(2.4), math.sin(2.4)])], color="ink", width=style.CTRL)
    a.label(0.55 * R * np.array([math.cos(2.4), math.sin(2.4)]), "r", pos="above right", gap=2)
    ph.dimension(a, O + (0, -2.05), L + (0, -2.05), "D = 4.0\\ \\mathrm{m}")
    a.caption = "from above"
    # (b) from the side
    ph.ground(b, -0.6, 4.4, 0.0)
    sh = np.array([0.0, 0.73 * H])
    u = np.array([math.cos(PHI), -math.sin(PHI)])
    hand = ph.person(b, (0, 0), h=H, arm=-math.degrees(PHI))
    assert abs(np.linalg.norm(hand - sh) - 0.32 * H) < 1e-9
    end = sh + ELL * u
    b.path([hand, end], color="ink", width=style.CTRL)
    phone(b, end + (0, -0.08))
    b.path([sh, sh + (1.0, 0)], color="muted", width=style.CONSTR, dash="dashed")
    b.angle(sh, sh + u, sh + (1, 0), r=24, label="\\theta_\\mathrm{c}")
    ph.dimension(b, sh, end, None, offset=0.3)
    nrm = np.array([math.sin(PHI), math.cos(PHI)])
    b.label((sh + end) / 2 + 0.3 * nrm, "\\ell = 1.50\\ \\mathrm{m}", pos="above right", gap=3)
    yb = end[1] - 0.08
    b.polygon([(D_LIS - 0.2, 0), (D_LIS + 0.2, 0), (D_LIS + 0.2, yb - 0.1), (D_LIS - 0.2, yb - 0.1)],
              fill=tint("muted", 0.8), color="ink", width=style.CTRL)
    phone(b, (D_LIS, yb), fill="ink")
    b.label((D_LIS, yb + 0.08), "L", pos="above", gap=3)
    b.text((D_LIS, (yb - 0.1) / 2), "box", pos="center")
    ph.dimension(b, (0, -0.4), (D_LIS, -0.4), "4.0\\ \\mathrm{m}", offset=-1e-6, ext=False)
    b.caption = "from the side"
    assert abs(R - 1.403) < 0.005 and abs(math.degrees(PHI) - 20.7) < 0.05
