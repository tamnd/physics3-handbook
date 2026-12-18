"""M1, Chapter 9, fig:diver-tuck. A diver from a 3 m board: the centre of mass moves on a parabola (4.0 m above the
water at take-off, 5.0 m/s up and 1.0 m/s forward), and the body turns at L / I, with I = 14 kg m^2 straight and
3.5 kg m^2 in the tuck (est:diver-tuck). She tucks from t = 0.25 s to 1.15 s. The diver is drawn at 0.4 of her size."""

import math

from phb.figlib import FULL, figure, style, tint

from _m1_09 import Frame

G = 9.81
Y0, VY, VX = 4.0, 5.0, 1.0
I_S, I_T = 14.45, 3.5
W_S = 2.0
L = I_S * W_S
T1, T2, TW = 0.25, 1.15, 0.08
T_END = (VY + math.sqrt(VY * VY + 2 * G * Y0)) / G
assert abs(I_S - 60 * 1.7 ** 2 / 12) < 1e-9 and round(I_S / I_T) == 4


def inertia(t):
    def step(t0):
        u = min(1.0, max(0.0, (t - t0) / TW))
        return 3 * u * u - 2 * u ** 3
    return I_S + (I_T - I_S) * (step(T1) - step(T2))


def omega(t):
    return L / inertia(t)


def angle(t, n=400):
    """The angle turned since take-off, by the trapezoid rule."""
    h = t / n
    return sum(0.5 * h * (omega(k * h) + omega((k + 1) * h)) for k in range(n))


ALT = ("Two panels. Left: a diver leaves a board at the left. Her centre of mass, a dot, rises and falls on a "
       "dashed parabola to the water. She is drawn at five times: straight at the start, then curled into a "
       "tight ball that turns fast, then straight again head first into the water. Right: a graph of her angular "
       "velocity against time: 2 radians per second, then about 8 in the tuck, then 2 again.")


def diver(c, p, th, tucked, s=0.4):
    """The diver at the centre of mass p, turned by th (rad, clockwise from head up), at the scale s."""
    hx, hy = math.sin(th), math.cos(th)
    if tucked:
        c.circle(p, 0.28 * s * 2, color="ink", width=style.VECTOR, fill=tint("accent", 0.6))
        c.circle((p[0] + 0.80 * s * hx, p[1] + 0.80 * s * hy), 0.22 * s, color="ink", width=style.VECTOR,
                 fill="white")
    else:
        a = (p[0] - 0.85 * s * hx, p[1] - 0.85 * s * hy)
        b = (p[0] + 0.62 * s * hx, p[1] + 0.62 * s * hy)
        c.segment(a, b, color="accent", width=3.2)
        c.circle((p[0] + 0.75 * s * hx, p[1] + 0.75 * s * hy), 0.12 * s, color="ink", width=style.VECTOR,
                 fill="white")


@figure("m1-09-diver-tuck", size=(FULL, 2.9), panels=2, ratios=(1.15, 1), share=False, alt=ALT)
def dive(a, b):
    a.segment((-1.2, 3.0), (0.05, 3.0), color="ink", width=3.0)
    a.segment((-1.2, 3.0), (-1.2, 0.0), color="muted", width=style.CTRL)
    a.segment((-1.6, 0.0), (2.6, 0.0), color="muted", width=style.VECTOR)
    for k in range(9):
        a.segment((-1.5 + 0.45 * k, -0.08), (-1.3 + 0.45 * k, -0.08), color="muted", width=style.CONSTR)
    ts = [T_END * k / 120 for k in range(121)]
    a.path([(VX * t, Y0 + VY * t - G * t * t / 2) for t in ts], color="muted", width=style.CTRL, dash="dashed")
    for t in (0.0, 0.45, 0.95, 1.32, 1.50):
        p = (VX * t, Y0 + VY * t - G * t * t / 2)
        diver(a, p, angle(t), T1 + TW / 2 < t < T2 + TW / 2)
        a.point(p, r=1.6)
    a.text((-0.6, 3.0), "board", pos="above")
    a.text((0.2, 0.0), "water", pos="above")
    a.caption = "the flight"
    f = Frame(b, (0, 1.6), (0, 9), (0, 0, 4.0, 3.2))
    f.axes(xlabel=r"t\ (\mathrm{s})", ylabel=r"\omega\ (\mathrm{rad/s})", xticks=[0, 0.5, 1, 1.5],
           yticks=[0, 2, 4, 6, 8])
    tt = [T_END * k / 300 for k in range(301)]
    b.curve(f.pts(tt, [omega(t) for t in tt]), color="accent")
    b.text(f(0.7, omega(0.7)), "tuck", pos="above")
    b.caption = "the angular velocity"
