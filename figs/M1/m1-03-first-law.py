"""M1, Chapter 3, fig:opening-cart-tracks, fig:predict-cart, fig:ramps-thought-experiment, fig:air-track-coast,
fig:inertial-and-not. The figures of the opening and of section 3.1, the first law."""

from __future__ import annotations

import math

import numpy as np
from _m1_03 import DECEL, TRACK_LENGTH, V0_CART, Frame, cart, ground, ramp_profile

from phb.figlib import FULL, WIDE, figure, style

ALT_OPENING_CART_TRACKS = ("Speed against time for one cart after one push to 1 metre per second, on carpet, on a smooth floor "
            "and on an air track.")
ALT_PREDICT_CART = ("Two empty sets of axes, speed against time, each under a cart on a level track that a hand pushes "
            "at time zero.")
ALT_RAMPS_THOUGHT_EXPERIMENT = ("Galileo's ramps: a ball from height h climbs second ramps of 40, 20 and 10 degrees to the same "
            "height, farther each time, and on the level track it does not stop.")
ALT_AIR_TRACK_COAST = ("Speed of a glider on a level air track against time, with error bars, all near 0.50 metres per "
            "second, and a horizontal line.")
ALT_FRAME_ACCELERATIONS = ("A bar chart on a scale of powers of ten: the acceleration of free fall, 9.81 metres per second "
                           "squared, against the much smaller accelerations of a point on the equator, of the Earth "
                           "round the Sun and of the Sun round the Galaxy.")
ALT_INERTIAL_AND_NOT = ("One puck seen from the ground moves on a straight line; seen from a turning table it moves on a "
            "curve.")


@figure("m1-03-opening-cart-tracks", size=(FULL, 2.5), alt=ALT_OPENING_CART_TRACKS)
def opening_cart_tracks(c):
    """M1, Chapter 3, fig:opening-cart-tracks. v(t) = v0 - a t until the cart stops or leaves the track."""
    f = Frame(c, (0, 7.2), (0, 1.1), (0, 0, 11.0, 4.4))
    f.axes(xlabel=r"t\,(\mathrm{s})", ylabel=r"v\,(\mathrm{m/s})", xticks=range(1, 8),
           yticks=[0.2 * i for i in range(1, 6)], zero="0")
    stops = {}
    for k, (name, a) in enumerate(DECEL.items()):
        t_stop = V0_CART / a
        x_stop = V0_CART**2 / (2 * a)
        if name == "air track":  # the glider reaches the end of the 2 m track first
            t_stop = (V0_CART - math.sqrt(V0_CART**2 - 2 * a * TRACK_LENGTH)) / a
        stops[name] = (t_stop, x_stop)
        t = np.linspace(0, t_stop, 200)
        color = f"series{k + 1}"
        f.curve(t, V0_CART - a * t, color=color, dash=style.SERIES_DASH[k])
        f.mark(t_stop, V0_CART - a * t_stop, color=color)
        xt, yt, pos = {"carpet": (0.95, 0.3, "right"), "smooth floor": (3.6, 0.46, "above right"),
                       "air track": (1.0, 1.0, "above")}[name]
        c.text(f(xt, yt), name, pos=pos, color=color)
    assert abs(stops["carpet"][0] - 1.25) < 1e-12 and abs(stops["carpet"][1] - 0.625) < 1e-12
    assert abs(stops["smooth floor"][0] - 6.6667) < 1e-3
    assert abs((V0_CART - DECEL["air track"] * stops["air track"][0]) - 0.99) < 1e-3  # 1 percent lost on 2 m


@figure("m1-03-predict-cart", size=(WIDE, 1.9), panels=2, alt=ALT_PREDICT_CART)
def predict_cart(a, b):
    """M1, Chapter 3, fig:predict-cart. Empty axes for the prediction of the reader."""
    for c, cap in ((a, "no friction"), (b, "some friction")):
        c.axes(0, 3.0, 0, 1.5, xlabel="t", ylabel="v", xticks=(), yticks=(), zero="0")
        ground(c, 0.6, 2.6, 1.95, step=0.2, depth=0.1)
        cart(c, 1.2, 1.95, w=0.7, h=0.25, r=0.07)
        c.arrow((0.55, 2.27), (1.12, 2.27), label=r"\text{push}", pos="above")
        c.caption = cap


@figure("m1-03-ramps-thought-experiment", size=(FULL, 1.75), alt=ALT_RAMPS_THOUGHT_EXPERIMENT)
def ramps(c):
    """M1, Chapter 3, fig:ramps-thought-experiment. The static state of the moving figure: three slopes and the
    level track. With no friction the ball climbs to its starting height h, at the distance h / tan(slope)."""
    h, run1, xmax = 0.6, 0.6, 3.9
    c.helper((-run1, h), (xmax, h))
    c.label((xmax, h), "h", pos="above left")
    for slope, dash in ((40, "solid"), (20, "dashed"), (10, "dotted")):
        pts, stop = ramp_profile(h, run1, slope, xmax)
        c.path(pts, color="ink", width=0.8, dash=dash)
        assert stop is not None and abs(stop[0] - h / math.tan(math.radians(slope))) < 1e-12
        c.point(stop, color="accent", r=2.6)
        c.label(stop, f"{slope}^\\circ", pos="below", size="footnotesize")
    pts, stop = ramp_profile(h, run1, 0, xmax)
    assert stop is None
    c.segment((0, 0), (xmax - 0.25, 0), color="ink", width=0.8)
    c.arrow((xmax - 0.6, 0.12), (xmax, 0.12), color="accent", width=1.0, label=r"\text{never stops}", pos="above")
    c.point((-run1, h), color="accent", r=2.6)
    c.label((-run1, h), r"\text{start}", pos="left")


@figure("m1-03-air-track-coast", size=(WIDE, 2.2), alt=ALT_AIR_TRACK_COAST)
def air_track_coast(c):
    """M1, Chapter 3, fig:air-track-coast. A simulated record: positions at 30 frames per second with a 1 mm
    error, a true speed of 0.50 m/s, speeds from positions 6 frames (0.2 s) apart."""
    rng = np.random.default_rng(2)
    v_true, fps, sx, k = 0.50, 30, 0.001, 6
    t_frames = np.arange(0, 3.0 + 1e-9, 1 / fps)
    x = v_true * t_frames + rng.normal(0, sx, t_frames.size)
    idx = np.arange(0, t_frames.size - k, k)
    t = (t_frames[idx] + t_frames[idx + k]) / 2
    v = (x[idx + k] - x[idx]) / (k / fps)
    u = math.sqrt(2) * sx / (k / fps)
    chi2 = float(np.sum(((v - v_true) / u) ** 2))
    assert abs(u - 0.00707) < 1e-4 and np.all(np.abs(v - v_true) < 2 * u) and chi2 < 2 * v.size
    f = Frame(c, (0, 3.1), (0.45, 0.55), (0, 0, 8.4, 4.0))
    f.axes(xlabel=r"t\,(\mathrm{s})", ylabel=r"v\,(\mathrm{m/s})", xticks=range(1, 4),
           yticks=[0.46 + 0.02 * i for i in range(5)], yticklabels=[f"{0.46 + 0.02 * i:.2f}" for i in range(5)])
    f.curve([0, 3.1], [v_true, v_true], color="accent")
    for ti, vi in zip(t, v):
        f.errbar(ti, vi, sy=u)
        f.mark(ti, vi)
    c.text(f(0.1, 0.542), "simulated record", pos="right", color="muted")


@figure("m1-03-inertial-and-not", size=(FULL, 2.5), panels=2, alt=ALT_INERTIAL_AND_NOT)
def inertial_and_not(a, b):
    """M1, Chapter 3, fig:inertial-and-not. The puck moves at 0.50 m/s along x in the ground frame S; the table
    frame S' turns at 0.5 rad/s, so r' = R(-w t) r. Dots every 0.2 s for 3 s."""
    v, w = 0.50, 0.5
    t = np.arange(0, 3.0 + 1e-9, 0.2)
    xs, ys = -0.75 + v * t, np.full_like(t, -0.3)
    ct, st = np.cos(-w * t), np.sin(-w * t)
    xr, yr = ct * xs - st * ys, st * xs + ct * ys
    assert np.allclose(np.hypot(xr, yr), np.hypot(xs, ys))
    for c in (a, b):
        c.circle((0, 0), 1.0, color="muted", width=0.5)
        c.point((0, 0), r=1.0, color="muted")
        c.view(-1.2, 1.2, -1.2, 1.2)
    a.path(np.column_stack([xs, ys]), color="muted", width=0.5, dash="dashed")
    a.points(list(zip(xs, ys)), color="accent", r=1.6)
    a.arrow((xs[-1], ys[-1]), (xs[-1] + 0.25, ys[-1]), color="accent", width=1.0, label=r"\mathbf{v}", pos="above")
    a.arc((0, 0), 1.08, 60, 110, color="ink", width=0.6, arrow="->")
    a.label((0, 1.08), r"\omega", pos="above")
    a.caption = "frame of the ground"
    tt = np.linspace(0, 3.0, 200)
    xx, yy = -0.75 + v * tt, np.full_like(tt, -0.3)
    b.path(np.column_stack([np.cos(-w * tt) * xx - np.sin(-w * tt) * yy,
                            np.sin(-w * tt) * xx + np.cos(-w * tt) * yy]), color="muted", width=0.5, dash="dashed")
    b.points(list(zip(xr, yr)), color="accent", r=1.6)
    b.caption = "frame of the turning table"


@figure("m1-03-frame-accelerations", size=(FULL, 2.2), alt=ALT_FRAME_ACCELERATIONS)
def frame_accelerations(c):
    """M1, Chapter 3, fig:frame-accelerations. The accelerations of est:ground-frame-error: omega^2 R at the
    equator, 4 pi^2 r / T^2 for the orbit of the Earth, and v^2 / R for the Sun with v = 230 km/s and R = 8.2 kpc."""
    a_eq = 7.292e-5**2 * 6.378e6
    a_orbit = 4 * math.pi**2 * 1.496e11 / 3.156e7**2
    a_gal = 230e3**2 / (8.2 * 3.0857e19)
    assert abs(a_eq - 0.0339) < 5e-5 and abs(a_orbit - 5.93e-3) < 5e-6 and abs(a_gal - 2.1e-10) < 0.05e-10
    rows = [("free fall", 9.81, r"9.81"), ("a point on the equator", a_eq, r"0.0339"),
            ("the Earth round the Sun", a_orbit, r"5.93 \times 10^{-3}"),
            ("the Sun round the Galaxy", a_gal, r"2 \times 10^{-10}")]
    f = Frame(c, (1e-11, 1e3), (0, 4), (0, 0, 9.6, 3.4), logx=True)
    ticks = [10.0**k for k in range(-10, 3, 2)]
    f.axes(xlabel=r"a\,(\mathrm{m/s^2})", xticks=ticks, xticklabels=[rf"10^{{{k}}}" for k in range(-10, 3, 2)])
    for i, (name, a, txt) in enumerate(rows):
        y = 3.4 - i
        color = "muted" if i == 0 else "accent"
        c.region([f(1e-11, y - 0.18), f(a, y - 0.18), f(a, y + 0.18), f(1e-11, y + 0.18)], color=color, k=0.5,
                 edge=color)
        c.text(f(1.5e-11, y + 0.2), name, pos="above right")
        c.label(f(a, y), txt, pos="right")
