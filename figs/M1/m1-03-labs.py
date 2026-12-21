"""M1, Chapter 3, fig:newton-cart-setup, fig:cart-acceleration-record, fig:cart-a-vs-force, fig:medallists-fit.
The figures of the labs of section 3.7: the cart pulled by a hanging bottle, and the split times of Berlin 2009."""

from __future__ import annotations

import csv
import os

import numpy as np
from _m1_03 import (CART_A, CART_B, CART_C, CART_CHI2, CART_FFIT, CART_MFIT, CART_MH, CART_MTOT, CART_UA, CART_UM,
                    CART_W, G, Frame, block, cart, fbd, fit_sprinter, ground, pulley, rope)

from phb.figlib import FULL, WIDE, figure, style, tint

ALT_SETUP = ("A toy cart with a phone and small bottles on a table; a string runs from the cart over a reel at "
             "the edge to a bag of bottles that hangs above a cushion; the free-body diagrams of the cart and of the bag.")
ALT_RECORD = ("A simulated record, not a measurement. "
              "The acceleration recorded by the phone against time for one run: near zero at rest, a steady value "
              "while the bag falls, and a sharp dip when the cart hits the stop.")
ALT_AF = ("A simulated record, not a measurement. "
          "The acceleration of the cart against the weight of the hanging bag for six runs, with error bars and "
          "a straight line fit; below, the residuals with error bars.")
ALT_MED = ("The residuals of the fit of the sprinter model to the 10 metre split times of Bolt, Gay and Powell in "
           "Berlin 2009, with error bars of 0.02 seconds.")

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "M1", "berlin-2009-100m",
                    "extract", "splits_10m.csv")


@figure("m1-03-cart-lab-setup", size=(FULL, 2.3), panels=2, ratios=(1.9, 1), share=False, alt=ALT_SETUP)
def cart_lab_setup(a, b):
    """M1, Chapter 3, fig:newton-cart-setup. Not to scale. The table top is the line y = 0, the reel sits at its
    right edge, and the bottle hangs 0.7 m above the cushion."""
    ground(a, -0.2, 5.0, 0.0)
    a.segment((5.0, 0.0), (5.0, -2.2), color="ink", width=0.8)               # the edge and the leg of the table
    a.segment((4.85, 0.0), (4.85, -2.2), color="ink", width=0.8)
    ground(a, 3.6, 6.6, -2.2)
    cart(a, 0.6, 0.0, w=1.5, h=0.4, r=0.11)
    a.rounded_rect(0.85, 0.62, 1.55, 0.72, 0.03, color="ink", width=0.6, fill=tint("muted", 0.6))  # the phone
    for x in (1.62, 1.82):
        block(a, x, 0.62, 0.14, 0.26, fill="muted", k=0.45)                   # bottles that ride on the cart
    a.text((1.2, 0.74), "phone", pos="above")
    a.text((2.0, 0.78), "bottles", pos="right")
    block(a, 4.3, 0.0, 0.18, 0.5, fill="muted", k=0.6)                       # the stop
    a.text((4.39, 0.55), "stop", pos="above")
    sp = (5.15, 0.36)
    pulley(a, sp, r=0.15)
    a.text((5.36, 0.40), "reel", pos="right")
    rope(a, (2.1, 0.36), (sp[0], 0.36 + 0.15))
    rope(a, (sp[0] + 0.15, sp[1]), (sp[0] + 0.15, -0.9))
    block(a, sp[0] + 0.03, -1.4, 0.24, 0.5, fill="muted", k=0.45)          # the hanging bottle
    a.text((sp[0] + 0.45, -1.15), "bag", pos="right")
    a.rounded_rect(4.9, -2.2, 6.3, -1.95, 0.08, color="ink", width=0.6, fill=tint("accent", 0.85))
    a.text((6.35, -2.05), "cushion", pos="right")
    a.arrow((2.8, 1.35), (3.6, 1.35), color="accent", width=1.0, label=r"x", pos="right")
    a.view(-0.3, 7.6, -2.45, 1.7)
    a.caption = "set-up, not to scale"
    # (b) the free-body diagrams of the cart with its load and of the hanging bottle, for m_h = 0.150 kg. The
    # vertical arrows of the cart are not to scale with the others: T = m_h (g - a) = 1.29 N, f = 0.1 N, and the
    # bottle has T against its weight m_h g = 1.47 N.
    m_cart = CART_MTOT - CART_MH[2]
    tension = CART_MH[2] * (G - CART_A[2])
    assert abs(m_cart - 1.05) < 1e-12 and abs(tension - 1.293) < 0.001
    fbd(b, (0, 0.5), [((0, -0.9), r"\mathbf{F}_g", "right"), ((0, 0.9), r"\mathbf{F}_N", "right"),
                      ((0.7, 0), r"\mathbf{F}_T", "right"), ((-0.25, 0), r"\mathbf{F}_f", "left")])
    b.text((0, -0.8), "cart", pos="below")
    fbd(b, (2.2, 0.2), [((0, tension / (CART_MH[2] * G)), r"\mathbf{F}_T", "right"),
                        ((0, -1.0), r"m_h\mathbf{g}", "right")])
    b.text((2.2, -1.1), "bag", pos="below")
    b.view(-0.9, 3.3, -1.5, 1.6)
    b.caption = "free-body diagrams"


@figure("m1-03-cart-acceleration-record", size=(WIDE, 2.2), alt=ALT_RECORD)
def cart_acceleration_record(c):
    """M1, Chapter 3, fig:cart-acceleration-record. A simulated record at 100 samples per second for the run with
    m_h = 0.150 kg: an offset of 0.05 m/s^2 at rest, release at 0.60 s, a mean of 1.19 m/s^2 above the offset while
    the bottle falls 0.70 m, the bottle on the cushion at 1.69 s, the stop at 1.92 s."""
    rng = np.random.default_rng(7)
    off, a_run, drop = 0.05, float(CART_A[2]), 0.70
    t_rel = 0.60
    t_land = t_rel + np.sqrt(2 * drop / a_run)
    v_land = a_run * (t_land - t_rel)
    a_slack = -CART_FFIT / (CART_MTOT - CART_MH[2])
    t_stop = t_land + 0.30 / v_land
    assert abs(t_land - 1.685) < 0.001 and abs(t_stop - 1.92) < 0.01
    t = np.arange(0, 2.3, 0.01)
    a = np.where(t < t_rel, off, np.where(t < t_land, off + a_run, off + a_slack))
    a = a + rng.normal(0, 0.10, t.size) + 0.06 * np.sin(2 * np.pi * 9 * t) * ((t > t_rel) & (t < t_stop))
    k = (t >= t_stop) & (t < t_stop + 0.06)
    a[k] = -1.4
    w0, w1 = 0.80, 1.50
    win = (t >= w0) & (t <= w1)
    rest = t < 0.5
    mean = a[win].mean() - a[rest].mean()
    assert abs(mean - a_run) < 0.03, mean
    f = Frame(c, (0, 2.3), (-1.5, 2.0), (0, 0, 8.4, 4.0))
    f.axes(xlabel=r"t\,(\mathrm{s})", ylabel=r"a_x\,(\mathrm{m/s^2})", xticks=[0.5, 1.0, 1.5, 2.0],
           yticks=[-1, 0, 1, 2])
    c.region([f(w0, -1.5), f(w1, -1.5), f(w1, 2.0), f(w0, 2.0)], color="accent", k=0.9)
    f.curve(t, a, color="ink", width=style.CTRL)
    f.hline(a[win].mean(), color="accent", width=style.CURVE, x0=w0, x1=w1)
    c.text(f(1.15, 1.75), "window for the mean", pos="center")
    c.text(f(0.30, 0.45), "at rest", pos="center")
    c.text(f(2.02, 0.55), "bag lands", pos="above")
    c.text(f(1.98, -1.3), "stop", pos="right")


@figure("m1-03-cart-a-vs-force", size=(FULL, 3.0), alt=ALT_AF)
def cart_a_vs_force(c):
    """M1, Chapter 3, fig:cart-a-vs-force. The weighted line fit of _m1_03: slope 0.828 per kg, so
    M = 1.207 +- 0.021 kg, and the intercept -0.075 m/s^2, so f = 0.09 +- 0.03 N; chi2 = 5.8 for 4 degrees of
    freedom."""
    assert abs(CART_MFIT - 1.207) < 0.0005 and abs(CART_UM - 0.0213) < 0.0005
    assert abs(CART_FFIT - 0.091) < 0.001 and abs(CART_CHI2 - 5.82) < 0.01
    f = Frame(c, (0, 3.3), (-0.2, 2.6), (0, 2.6, 9.0, 6.6))
    f.axes(xlabel="", ylabel=r"a\,(\mathrm{m/s^2})", xticks=[0.5, 1, 1.5, 2, 2.5, 3], xticklabels=[""] * 6,
           yticks=[0.5, 1.0, 1.5, 2.0, 2.5], xat=0.0, zero="0")
    w = np.array([0.0, 3.2])
    f.curve(w, CART_B * w + CART_C)
    for x, y in zip(CART_W, CART_A):
        f.errbar(x, y, sx=0.0005 * G, sy=CART_UA)
        f.mark(x, y)
    c.text(f(1.55, 1.75), r"slope $1/M$", pos="left")
    c.text(f(0.6, 0.18), r"intercept $-f/M$", pos="right")
    c.arrow(f(0.57, 0.14), f(0.03, CART_C), color="muted", width=style.CTRL)
    c.text(f(0.1, 2.35), "simulated data", pos="right", color="muted")
    c.label(f(3.3, 2.6), "(a)", pos="below left", math=False)
    g = Frame(c, (0, 3.3), (-0.08, 0.08), (0, 0, 9.0, 1.8))
    g.axes(xlabel=r"m_h g\,(\mathrm{N})", ylabel=r"\text{residual}\,(\mathrm{m/s^2})", xticks=[0.5, 1, 1.5, 2, 2.5, 3],
           yticks=[-0.06, 0.0, 0.06], over=0.3)
    g.hline(0.0, color="muted", width=style.CTRL)
    for x, y in zip(CART_W, CART_A - (CART_B * CART_W + CART_C)):
        g.errbar(x, y, sy=CART_UA)
        g.mark(x, y)
    c.label(g(3.3, 0.08), "(b)", pos="below left", math=False)


@figure("m1-03-medallists-fit", size=(FULL, 3.0), alt=ALT_MED)
def medallists_fit(c):
    """M1, Chapter 3, fig:medallists-fit. The fit of _m1_03.fit_sprinter to the 10 m splits of the three
    medallists, after their reaction times [graubner2011, Table A]."""
    rows = list(csv.DictReader(open(DATA)))
    d = np.arange(10.0, 100.1, 10.0)
    expect = {"Bolt": (12.215, 1.237, 3.39), "Gay": (12.073, 1.266, 3.93), "Powell": (11.774, 1.183, 7.74)}
    for i, r in enumerate(rows):
        t = np.array([float(r[f"t{k}_s"]) for k in range(10, 101, 10)]) - float(r["reaction_s"])
        p, cov, res = fit_sprinter(d, t, 0.02)
        e = expect[r["athlete"]]
        assert abs(p[0] - e[0]) < 0.001 and abs(p[1] - e[1]) < 0.001 and abs(np.sum((res / 0.02) ** 2) - e[2]) < 0.01
        f = Frame(c, (0, 105), (-0.045, 0.045), (0, 2.2 * (2 - i), 7.6, 2.2 * (2 - i) + 1.6))
        last = i == 2
        f.axes(xlabel=r"x\,(\mathrm{m})" if last else "", ylabel="", xticks=range(10, 101, 10),
               xticklabels=None if last else [""] * 10, yticks=[-0.04, 0.0, 0.04], over=0.3)
        f.hline(0.0, color="muted", width=style.CTRL)
        for x, y in zip(d, res):
            f.errbar(x, y, sy=0.02, color=f"series{i + 1}")
            f.mark(x, y, color=f"series{i + 1}", shape="os^"[i])
        y0 = f(0, 0.0)[1]
        c.text((8.2, y0 + 0.55), r["athlete"], pos="right", color=f"series{i + 1}")
        c.label((8.2, y0), rf"v_\text{{max}} = {p[0]:.2f}\ \mathrm{{m/s}}", pos="right")
        c.label((8.2, y0 - 0.5), rf"\tau = {p[1]:.2f}\ \mathrm{{s}}", pos="right")
    c.label((0, 2.2 * 2 + 1.6 + 0.3), r"\text{residual}\,(\mathrm{s})", pos="right", gap=3)
