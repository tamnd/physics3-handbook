"""A1, Chapter 8, fig:hrd-light-curve. The light of the binary of ex:hrd-sb-masses and ex:hrd-eclipse-radii: circular
orbits seen edge on (impact parameter 0), radii 1.80 and 1.40 R_sun, relative speed v = K1 + K2 = 189 km/s, P = 5 d.
The temperatures 8600 K and 6900 K (EX_T1, EX_T2 of _a1_08) give the shares 0.80 and 0.20 of the light by L ~ R^2 T^4.
The darkening of the limb is neglected, so the light falls with the area covered (overlap of _a1_08).

The deep dip: the small cool star passes in front of the large hot one and covers (1.4/1.8)^2 = 0.605 of its disk, a
depth 0.484. The shallow dip: the small star passes behind the large one and is hidden, a depth 0.200. The contacts
are at d = R1 + R2 (1 and 4) and d = R1 - R2 (2 and 3), d = v |t - t_mid|: t14 = 2 (R1 + R2)/v = 6.54 h and
t23 = 2 (R1 - R2)/v = 0.82 h, as in ex:hrd-eclipse-radii.

(a) The light over one period, from -30 h to 90 h, with the disks at mid-eclipse beside each dip. The time axis is
that of fig:hrd-velocity-curves and of the moving figure hrd-binary: the stars cross the line of sight at t = 0,
star 1 in front, so the shallow dip comes at 0 h, and at t = P/2, star 2 in front, so the deep dip comes at 60 h.
(b) The deep dip from -5 h to 5 h, with dashed lines at the four contacts and the disks at each.
The drawing has one scale in both directions (aspect "equal"), so that the disks come out round.
"""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph
from phb.figlib.tikz import tint

import _a1_08 as t

R1, R2 = t.EX_R1, t.EX_R2
S1, S2 = t.ex_shares()
V = (t.EX_K1 + t.EX_K2) * 3600 / 6.957e5          # R_sun per hour
T14, T23 = 2 * (R1 + R2) / V, 2 * (R1 - R2) / V
assert abs(T14 - 6.54) < 0.01 and abs(T23 - 0.82) < 0.01
assert abs(1 - t.eclipse_light(0, R1, R2, S1) - 0.484) < 0.001
assert abs(1 - t.eclipse_light(0, R2, R1, S2) - 0.200) < 0.001
PERIOD = t.EX_P * 24
MID1, MID2 = PERIOD / 2, 0.0          # the deep and the shallow dip (h)
T0 = -PERIOD / 4
HOT, COOL = tint("series1", 0.55), tint("series2", 0.55)


def light(h: float) -> float:
    """The light at the time h (hours) of panel (a)."""
    d1 = abs(h - MID1) * V
    d2 = abs(h - MID2) * V
    return t.eclipse_light(d1, R1, R2, S1) + t.eclipse_light(d2, R2, R1, S2) - 1.0


def disks(c, centre, scale: float, dx: float, cool_front: bool):
    """The hot star at centre and the cool star dx (R_sun) to its right, drawn at `scale` units per R_sun."""
    hot = dict(c=centre, r=R1 * scale)
    cool = dict(c=centre + np.array((dx * scale, 0.0)), r=R2 * scale)
    if cool_front:
        c.circle(hot["c"], hot["r"], color="ink", width=style.CTRL, fill=HOT)
        c.circle(cool["c"], cool["r"], color="ink", width=style.CTRL, fill=COOL)
    else:
        c.circle(cool["c"], cool["r"], color="ink", width=style.CTRL, fill=COOL)
        c.circle(hot["c"], hot["r"], color="ink", width=style.CTRL, fill=HOT)
        c.circle(cool["c"], cool["r"], color="muted", width=style.CTRL, dash="dashed")


ALT = ("Two panels. (a) The light of the pair against time in hours over one period of 120 hours, from minus 30 "
       "to 90 hours. The light stays at 1 except for two narrow dips: a shallow one at 0 hours down to 0.80, and "
       "a deep one at 60 hours down to about 0.52; both have flat bottoms. Beside the deep dip, a small "
       "orange-tinted disk sits in front of the middle of a large blue-tinted disk; beside the shallow dip, the "
       "small disk is hidden behind the large one, drawn dashed. (b) The deep dip from minus 5 to plus 5 hours. "
       "The light falls from 1 at contact 1, at minus 3.27 hours, to 0.52 at contact 2, stays flat until contact "
       "3, and rises again to 1 at contact 4, at plus 3.27 hours. Above it, four sketches of the two disks show "
       "the small disk touching the large one from outside at 1, from inside at 2 and 3, and from outside at 4. "
       "Braces mark t 1 4 between contacts 1 and 4 and t 2 3 between 2 and 3.")


@figure("a1-08-light-curve", size=(5.3, 3.4), aspect="equal", alt=ALT)
def light_curve(c):
    fa = ph.Frame(c, (T0, T0 + PERIOD), (0.3, 1.1), box=(0.0, 0.0, 2.3, 1.7))
    fa.axes("t", r"\mathrm{light}", "h", "", xticks=[-30, 0, 30, 60, 90], yticks=[0.5, 0.75, 1.0],
            yticklabels=["0.5", "0.75", "1"], grid=False, over=(0.15, 0.12))
    hs = np.linspace(T0, T0 + PERIOD, 4801)
    c.path(fa.pts(hs, [light(h) for h in hs]), color="ink", width=style.CURVE)
    disks(c, fa(MID1 + 16, 0.7), 0.1, 0.0, True)
    disks(c, fa(MID2 + 16, 0.7), 0.1, 0.0, False)
    c.label((1.15, -0.5), r"\mathrm{(a)}", pos="center")
    fb = ph.Frame(c, (-5.0, 5.0), (0.3, 1.1), box=(3.0, 0.0, 5.3, 1.7))
    fb.axes("t", "", "h", "", xticks=[-4, -2, 0, 2, 4], yticks=[0.5, 0.75, 1.0],
            yticklabels=["", "", ""], grid=False, over=(0.15, 0.12))
    hs = np.linspace(-5, 5, 801)
    c.path(fb.pts(hs, [t.eclipse_light(abs(h) * V, R1, R2, S1) for h in hs]), color="ink", width=style.CURVE)
    contacts = [(-T14 / 2, R1 + R2), (-T23 / 2, R1 - R2), (T23 / 2, -(R1 - R2)), (T14 / 2, -(R1 + R2))]
    for k, (h, dx) in enumerate(contacts):
        c.path([fb(h, 0.3 if k in (0, 3) else 0.52), fb(h, 1.1)], color="muted", width=style.CTRL, dash="dashed")
        c.label(fb(h, 1.1), str(k + 1), pos="above", gap=1.5, size="footnotesize")
        cx = 3.0 + 0.2 + k * 0.62
        disks(c, np.array((cx, 2.3)), 0.075, -dx, True)
        c.label(np.array((cx, 2.3 + 0.2)), str(k + 1), pos="above", gap=1.5, size="footnotesize")
    c.label((4.15, -0.5), r"\mathrm{(b)}", pos="center")
    c.brace(fb(T14 / 2, 0.42), fb(-T14 / 2, 0.42), r"t_{14}")
    c.brace(fb(-T23 / 2, 0.58), fb(T23 / 2, 0.58), r"t_{23}")
