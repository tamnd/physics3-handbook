"""M1, Chapter 3, fig:car-braking-fbd, fig:lift-scale-fbd, fig:relativity-error. The free-body diagrams of the
worked examples of section 3.3, the second law, and the size of its error at high speeds."""

from __future__ import annotations

import numpy as np
from _m1_03 import CAR_F, CAR_M, G, LIFT_FN, LIFT_M, Frame, block, fbd, ground

from phb.figlib import FULL, WIDE, figure, style, tint

ALT_CAR = ("A car that brakes moves to the right with its acceleration to the left; its free-body diagram has "
           "the weight, the normal force and the friction of the road.")
ALT_REL = ("Log-log plot of the relative error of F = ma against v/c, for a force across the motion and along "
           "it, with marks for a car, a satellite and the Earth.")
ALT_STATE = ("Height against time for three balls thrown up from 1.5 metres with speeds of 0, 4 and 8 metres per "
             "second; the three curves start at the same point with different slopes, shown by dashed tangents.")
ALT_LIFT = ("A person on a scale in a lift that speeds up going up; the free-body diagram has the weight of 589 "
            "newtons down and the normal force of 679 newtons up.")


@figure("m1-03-car-braking-fbd", size=(FULL, 2.2), panels=2, ratios=(1.5, 1), share=False, alt=ALT_CAR)
def car_braking(a, b):
    """M1, Chapter 3, fig:car-braking-fbd. 1200 kg, f = 6.0 kN, F_g = F_N = 11.8 kN."""
    fg = CAR_M * G / 1000
    f = CAR_F / 1000
    assert abs(fg - 11.772) < 1e-9 and abs(f - 6.0) < 1e-9
    # (a) the car on the road
    ground(a, -0.3, 3.6, 0)
    body = [(0.0, 0.2), (2.4, 0.2), (2.4, 0.6), (1.8, 0.65), (1.45, 1.0), (0.6, 1.0), (0.35, 0.65), (0.0, 0.6)]
    a.polygon(body, fill=tint("accent", 0.8), color="ink", width=0.8)
    for x in (0.5, 1.9):
        a.circle((x, 0.2), 0.2, color="ink", width=0.8, fill="white")
    a.arrow((1.0, 1.3), (2.0, 1.3), width=1.0, label=r"\mathbf{v}", pos="right")
    a.arrow((2.0, 1.65), (1.3, 1.65), color="accent", width=1.0, label=r"\mathbf{a}", pos="left")
    a.caption = "the car"
    # (b) the free-body diagram, 0.1 drawing units per kN
    k = 0.1
    fbd(b, (0, 0), [((0, -k * fg), r"\mathbf{F}_g", "right"), ((0, k * fg), r"\mathbf{F}_N", "right"),
                    ((-k * f, 0), r"\mathbf{F}_f", "above", "accent")])
    b.label((0, -k * fg), r"11.8\ \text{kN}", pos="left", size="footnotesize")
    b.label((0, k * fg), r"11.8\ \text{kN}", pos="left", size="footnotesize")
    b.label((-k * f, 0), r"6.0\ \text{kN}", pos="below", size="footnotesize")
    b.view(-1.4, 1.0, -1.45, 1.45)
    b.caption = "free-body diagram"


@figure("m1-03-lift-scale-fbd", size=(WIDE, 2.6), panels=2, share=False, alt=ALT_LIFT)
def lift_scale(a, b):
    """M1, Chapter 3, fig:lift-scale-fbd. 60 kg, a = 1.5 m/s^2 up: F_g = 589 N, F_N = 679 N."""
    fg = LIFT_M * G
    assert round(fg) == 589 and round(LIFT_FN) == 679 and round(LIFT_FN - fg) == 90
    # (a) the lift, the scale and the person
    a.polygon([(0, 0), (1.6, 0), (1.6, 2.4), (0, 2.4)], color="ink", width=1.0)
    a.segment((0.8, 2.4), (0.8, 2.9), color="ink", width=0.6)
    block(a, 0.45, 0.0, 0.7, 0.12, fill="muted", k=0.6)
    # a simple person: head and body
    a.circle((0.8, 1.75), 0.15, color="ink", width=0.8, fill=tint("accent", 0.8))
    a.polygon([(0.62, 0.12), (0.98, 0.12), (0.98, 1.55), (0.62, 1.55)], fill=tint("accent", 0.8), color="ink",
              width=0.8)
    a.arrow((1.95, 0.9), (1.95, 1.6), color="accent", width=1.0, label=r"\mathbf{a}", pos="right")
    a.caption = "person on a scale"
    # (b) the free-body diagram, 0.002 drawing units per N
    k = 0.002
    fbd(b, (0, 0), [((0, -k * fg), r"\mathbf{F}_g", "right"), ((0, k * LIFT_FN), r"\mathbf{F}_N", "right")])
    b.label((0, -k * fg), r"589\ \text{N}", pos="left", size="footnotesize")
    b.label((0, k * LIFT_FN), r"679\ \text{N}", pos="left", size="footnotesize")
    b.view(-1.0, 1.0, -1.5, 1.6)
    b.caption = "free-body diagram"


@figure("m1-03-relativity-error", size=(WIDE, 2.4), alt=ALT_REL)
def relativity_error(c):
    """M1, Chapter 3, fig:relativity-error. F = dp/dt with p = gamma m v: the force is gamma m a across the motion
    and gamma^3 m a along it, so F = ma is off by gamma - 1 and gamma^3 - 1."""
    light = 299792458.0
    beta = np.logspace(-8, np.log10(0.9), 400)
    gam = 1 / np.sqrt(1 - beta**2)
    g01 = 1 / np.sqrt(1 - 0.01)
    assert abs(g01 - 1.005) < 1e-3 and abs(g01**3 - 1 - 0.0152) < 1e-3
    # gamma - 1 by its series at small beta, to avoid the rounding of 1/sqrt(1 - b^2) - 1
    across = np.where(beta < 1e-3, beta**2 / 2, gam - 1)
    along = np.where(beta < 1e-3, 1.5 * beta**2, gam**3 - 1)
    f = Frame(c, (1e-8, 1), (1e-17, 100), (0, 0, 8.4, 4.4), logx=True, logy=True)
    xt = [10.0**k for k in range(-8, 1, 2)]
    yt = [10.0**k for k in range(-16, 1, 4)]
    f.axes(xlabel="v/c", ylabel=r"\text{relative error of}\ F = ma", xticks=xt, yticks=yt,
           xticklabels=[f"10^{{{k}}}" if k else "1" for k in range(-8, 1, 2)],
           yticklabels=[f"10^{{{k}}}" if k else "1" for k in range(-16, 1, 4)])
    f.vline(0.1, color="muted", width=style.CONSTR, dash="dashed")
    f.curve(beta, across, color="series1")
    f.curve(beta, along, color="series2", dash="dashed")
    c.text(f(1.5e-8, 3e-9), "along the motion", pos="right", color="series2")
    c.text(f(1e-5, 2e-13), "across the motion", pos="right", color="series1")
    for v, name in ((30.0, "car"), (7.7e3, "satellite"), (2.98e4, "Earth")):
        b = v / light
        f.mark(b, b**2 / 2)
        c.text(f(b, b**2 / 2), name, pos="below right")


@figure("m1-03-initial-state", size=(WIDE, 2.6), alt=ALT_STATE)
def initial_state(c):
    """M1, Chapter 3, fig:initial-state. x(t) = x0 + v0 t - g t^2 / 2 with x0 = 1.5 m and v0 = 0, 4, 8 m/s, until
    the ball reaches the ground x = 0; the dashed lines are the tangents x0 + v0 t at t = 0."""
    x0 = 1.5
    v0s = (0.0, 4.0, 8.0)
    land = [(v + np.sqrt(v**2 + 2 * G * x0)) / G for v in v0s]
    assert np.allclose(land, [0.553, 1.095, 1.801], atol=5e-4)
    assert abs(x0 + 8.0**2 / (2 * G) - 4.762) < 5e-4
    f = Frame(c, (0, 2.0), (0, 5.4), (0, 0, 7.4, 4.4))
    f.axes(xlabel=r"t\,(\mathrm{s})", ylabel=r"x\,(\mathrm{m})", xticks=[0.5, 1.0, 1.5, 2.0],
           yticks=[1, 2, 3, 4, 5], zero="0")
    for k, (v, tl) in enumerate(zip(v0s, land)):
        color = f"series{k + 1}"
        t = np.linspace(0, tl, 200)
        f.curve(t, x0 + v * t - G * t**2 / 2, color=color, dash=style.SERIES_DASH[k])
        if v:
            tt = min(0.45, (5.2 - x0) / v)
            f.curve([0, tt], [x0, x0 + v * tt], color=color, width=style.CTRL, dash="dashed")
        c.label(f(tl, 0.0), rf"v_0 = {v:.0f}\ \mathrm{{m/s}}", pos="above right", color=color)
    f.mark(0.0, x0)
    c.label(f(0.0, x0), r"x_0", pos="left")
