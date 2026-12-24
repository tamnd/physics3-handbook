"""S15, Chapter 4 (Conservation of energy), the opening and sections 01 to 03: the numbers of the text and the
drawing helpers of the figures s15-04-... of that part (W1). The bar colours and names come from _s15_03a.py, so
that the bars of this chapter look as those of Chapter 3.

Run python3 _s15_04a.py on its own to print the numbers: the drawing part needs numpy and phb, and the numbers do
not. Every case of the text:

- SL_*: ex:cen-slide. A child of 25 kg slides from rest down a smooth slide 3.0 m high: U_1 = m g h = 735.75 J,
  all of it kinetic at the bottom, so v = sqrt(2 g h) = 7.6720 m/s, about 7.67 m/s, whatever the shape or the mass.
- CO_*: the coaster of the opening, fig:cen-coaster and ex:cen-coaster. The track, drawn to scale, has its lowest
  points on the ground (the level of zero), a first hill of 40 m (the chain lift), a second of 25 m and a third of
  18 m. A cart starting from rest at the top of the first hill, with no friction or drag, has at a height h the
  speed sqrt(2 g (40 m - h)): 28.01 m/s at the bottom, 17.155 m/s on the second hill and 20.78 m/s on the third.
  ex:cen-coaster: a cart of 500 kg has U_1 = 196.2 kJ on the first hill, U_2 = 122.625 kJ and K_2 = 73.575 kJ on the
  second. Cresting the first hill at 2.0 m/s in place of rest, it crosses the second at 17.27 m/s.
- PE_*: ex:cen-pendulum. A bob of 0.20 kg on a string of 1.00 m let go from rest at 30 degrees from the vertical
  rises h = L (1 - cos 30) = 0.13397 m above its lowest point: U_g = 0.26286 J (0.263 J), and v = 1.6213 m/s at the bottom.
  Let go at 90 degrees, it reaches sqrt(2 g L) = 4.4294 m/s.
- GA_*: fig:cen-galileo, Galileo's pegged pendulum (Two New Sciences, Third Day, Fig. 46), drawn with a thread of 2
  units from the nail A, the line CD 0.8 units above the lowest point B and the nails E and F on AB.
- the checks (CHK_*): the answers of the check blocks of the opening and of sections 01 to 03.
"""

import math

try:
    import numpy as np

    from _s15_03a import BAR_COLORS, BAR_NAMES
    from phb.figlib import physics as ph
    from phb.figlib import style
except ImportError:  # python3 _s15_04a.py prints the numbers with no phb and no numpy
    np = ph = style = None
    BAR_COLORS = BAR_NAMES = None

G = 9.81  # \const{g}, m/s^2

# ---- ex:cen-slide ----
SL_M = 25.0
SL_H = 3.0
SL_U = SL_M * G * SL_H
SL_V = math.sqrt(2 * G * SL_H)
assert f"{SL_U:.2f}" == "735.75" and f"{SL_V:.4f}" == "7.6720"
assert abs(math.sqrt(2 * SL_U / SL_M) - SL_V) < 1e-12
SL_EST = math.sqrt(2 * 10 * SL_H)                      # the estimate with g = 10 m/s^2
assert f"{SL_EST:.2f}" == "7.75"

# ---- the coaster: (x, h) of the highest and lowest points of the track, in metres ----
CO_KNOTS = [(0.0, 0.0), (8.0, 0.0), (36.0, 40.0), (58.0, 0.0), (78.0, 25.0), (96.0, 0.0), (110.0, 18.0),
            (122.0, 0.0), (140.0, 0.0)]
CO_H1, CO_H2, CO_H3 = 40.0, 25.0, 18.0
CO_POINTS = {"A": (36.0, 40.0), "B": (58.0, 0.0), "C": (78.0, 25.0), "D": (110.0, 18.0)}


def co_speed(h, h1=CO_H1, v1=0.0):
    """The speed (m/s) at the height h of a cart that passes the height h1 at the speed v1, with no friction."""
    return math.sqrt(v1 * v1 + 2 * G * (h1 - h))


CO_V = {k: co_speed(h) for k, (_, h) in CO_POINTS.items()}
assert {k: f"{v:.3f}" for k, v in CO_V.items()} == {"A": "0.000", "B": "28.014", "C": "17.155", "D": "20.776"}
CO_M = 500.0
CO_U1 = CO_M * G * CO_H1
CO_U2 = CO_M * G * CO_H2
CO_K2 = CO_U1 - CO_U2
CO_V2 = math.sqrt(2 * CO_K2 / CO_M)
assert f"{CO_U1:.1f}" == "196200.0" and f"{CO_U2:.1f}" == "122625.0" and f"{CO_K2:.1f}" == "73575.0"
assert f"{CO_V2:.3f}" == "17.155" and f"{2 * CO_K2 / CO_M:.1f}" == "294.3"
CO_V2_FAST = co_speed(CO_H2, v1=2.0)                   # cresting the first hill at 2.0 m/s
assert f"{CO_V2_FAST:.2f}" == "17.27"
CO_EST = math.sqrt(2 * 10 * (CO_H1 - CO_H2))
assert f"{CO_EST:.1f}" == "17.3"


def co_height(x):
    """The height (m) of the track at x (m): between two knots the track follows half a cosine wave, flat at each
    highest and lowest point."""
    for (x0, h0), (x1, h1) in zip(CO_KNOTS, CO_KNOTS[1:]):
        if x0 <= x <= x1:
            s = (x - x0) / (x1 - x0)
            return h0 + (h1 - h0) * (1 - math.cos(math.pi * s)) / 2
    raise ValueError(x)


assert all(abs(co_height(x) - h) < 1e-12 for x, h in CO_KNOTS)

# ---- ex:cen-pendulum ----
PE_M = 0.20
PE_L = 1.00
PE_TH = 30.0
PE_H = PE_L * (1 - math.cos(math.radians(PE_TH)))
PE_U = PE_M * G * PE_H
PE_V = math.sqrt(2 * G * PE_H)
assert f"{PE_H:.5f}" == "0.13397" and f"{PE_U:.3f}" == "0.263" and f"{PE_M * G * 0.13397:.3f}" == "0.263" and f"{PE_V:.4f}" == "1.6213"
assert abs(math.sqrt(2 * G * 0.13397) - PE_V) < 5e-5   # from the printed height
PE_V90 = math.sqrt(2 * G * PE_L)
assert f"{PE_V90:.4f}" == "4.4294"
PE_EST = math.sqrt(2 * 10 * 0.13)                      # cos 30 about 0.87, so h about 0.13 m
assert f"{PE_EST:.2f}" == "1.61"

# ---- fig:cen-galileo (drawing units) ----
GA_L = 2.0          # the thread AB
GA_CD = 0.8         # the line CD above B
GA_E = 0.6          # the nail E below A
GA_F = 1.0          # the nail F below A
assert GA_L - GA_F > GA_CD   # F is above CD, so the bob rises to CD about F

# ---- the answers of the checks ----
CHK = {
    "ready 1, K of 2.0 kg at 3.0 m/s (J)": 0.5 * 2.0 * 3.0 ** 2,
    "ready 2, U_g of 4.0 kg at 1.5 m (J)": 4.0 * G * 1.5,
    "ready 3, U_s of k = 400 N/m at 0.050 m (J)": 0.5 * 400 * 0.050 ** 2,
    "ready 5, W_f of 6.0 N over 3.0 m (J)": -6.0 * 3.0,
    "mech 2, E of 0.50 kg at 2.0 m/s and 0.30 m (J)": 0.5 * 0.50 * 2.0 ** 2 + 0.50 * G * 0.30,
    "mech 4, v after 5.0 m (m/s)": math.sqrt(2 * G * 5.0),
    "coaster 1, v after 30 m (m/s)": math.sqrt(2 * G * 30.0),
    "coaster 2, v on a hill of 20 m (m/s)": math.sqrt(2 * G * 10.0),
    "pendulum 2, v after 0.20 m (m/s)": math.sqrt(2 * G * 0.20),
    "pendulum 3, h of 2.0 m at 60 degrees (m)": 2.0 * (1 - math.cos(math.radians(60))),
}
assert f"{CHK['ready 2, U_g of 4.0 kg at 1.5 m (J)']:.2f}" == "58.86"
assert f"{CHK['mech 2, E of 0.50 kg at 2.0 m/s and 0.30 m (J)']:.4f}" == "2.4715"


# ---- the drawing helpers ----

def track_points(x0=0.0, x1=140.0, s=1.0, n=281):
    """The coaster track from x0 to x1 (m) as points of the drawing, s drawing units for each metre."""
    return [(s * x, s * co_height(x)) for x in np.linspace(x0, x1, n)]


def track_dir(x, s=1.0):
    """The angle (degrees) of the track at x (m): the slope of a short chord."""
    dx = 0.01
    return math.degrees(math.atan2(co_height(x + dx) - co_height(x - dx), 2 * dx))


def stage_bars(c, xs, y0, stages, keys=("K", "Ug", "Eth"), scale=1.0, w=0.2, gap=0.07, values=None, heads=None,
               head_y=None, line=(None, None), sep_top=0.2, sep_low=0.45):
    """Energy bars at several moments of one motion, as stage_bars of Chapter 3 (_s15_03b.py), copied here so that
    this part imports only _s15_03a.py: for moment i a group of one bar for each store of `keys`, centred at xs[i],
    from the base line y0. stages[i] maps a key of BAR_COLORS to its value (a missing key is 0); a value of 0 draws
    no bar but keeps its name below the base line, in the colour of the bar. values[i] maps a key to a label set
    above its bar, or to a pair (label, "left" or "right") set beside the top of the bar; heads[i] is the word under group i at the height head_y. Gives back the top centre of each bar."""
    n = len(keys)
    width = n * w + (n - 1) * gap
    tops = {}
    for i, (xc, st) in enumerate(zip(xs, stages, strict=True)):
        x = xc - width / 2
        for k in keys:
            v = st.get(k, 0.0)
            col = BAR_COLORS[k]
            if abs(v) > 1e-12:
                c.path([(x, y0), (x + w, y0), (x + w, y0 + scale * v), (x, y0 + scale * v)], color=col,
                       width=style.CTRL, closed=True, fill=f"{col}!35")
            c.label((x + w / 2, y0), BAR_NAMES[k], pos="below", gap=2, color=col)
            tops[(i, k)] = (x + w / 2, y0 + scale * v)
            if values and values[i] and k in values[i]:
                t = values[i][k]
                text, pos = (t, "above") if isinstance(t, str) else t
                q = (x + w / 2, y0 + scale * v) if pos == "above" else (x + (w if pos == "right" else 0.0),
                                                                        y0 + scale * v - 0.08)
                c.label(q, text, pos=pos, gap=2)
            x += w + gap
        if heads:
            c.text((xc, y0 - 0.5 if head_y is None else head_y), heads[i], pos="below")
    for a, b in zip(xs, xs[1:]):
        xm = (a + b) / 2
        c.path([(xm, y0 + sep_top), (xm, y0 - sep_low)], color="muted", width=style.CONSTR, dash="dashed")
    x0 = xs[0] - width / 2 - gap if line[0] is None else line[0]
    x1 = xs[-1] + width / 2 + gap if line[1] is None else line[1]
    c.path([(x0, y0), (x1, y0)], color="ink", width=style.AXIS)
    return tops


def wave_points(knots, s=1.0, n=40):
    """A track through the highest and lowest points `knots` [(x, h), ...] (m), half a cosine wave between each two,
    as points of the drawing, s units for each metre."""
    pts = []
    for (x0, h0), (x1, h1) in zip(knots, knots[1:]):
        for i in range(0 if not pts else 1, n + 1):
            t = i / n
            pts.append((s * (x0 + (x1 - x0) * t), s * (h0 + (h1 - h0) * (1 - math.cos(math.pi * t)) / 2)))
    return pts


def total_line(c, x0, x1, y, text=r"E", pos="right"):
    """The dashed grey line of the total energy, which stays the same, with its name at the right end."""
    c.path([(x0, y), (x1, y)], color="muted", width=style.CONSTR, dash="dashed")
    c.label((x1, y), text, pos=pos, color="muted")


def pendulum_bob(c, pivot, L, theta, r=0.09, dashed=False, k=0.7):
    """A bob of radius r on a thread of length L from `pivot`, at theta degrees from the vertical (positive to the
    right). dashed=True draws the thread dashed and the bob light (a place the bob passes). Gives back the centre."""
    t = math.radians(theta)
    p = np.array(pivot, float) + L * np.array([math.sin(t), -math.cos(t)])
    c.path([tuple(pivot), tuple(p)], color="muted" if dashed else "ink", width=style.CTRL if dashed else style.VECTOR,
           dash="dashed" if dashed else "solid")
    ph.ball(c, tuple(p), r=r, fill="muted", k=0.88 if dashed else k)
    return p


def sitter(c, x, y, s=0.62, dashed=False):
    """A child sitting on a level seat, hips at (x, y), facing right: the sitter of _s15_02b.py, copied here so that
    this part imports only _s15_03a.py. dashed=True draws it in grey dashes (a place the child was)."""
    col, dash = ("muted", "dashed") if dashed else ("ink", "solid")
    w = style.CTRL if dashed else style.CURVE
    hip = np.array([x, y])
    neck = hip + (0.03 * s, 0.42 * s)
    hr = 0.1 * s
    c.circle(tuple(neck + (0.0, hr)), hr, color=col, width=style.CTRL if dashed else style.VECTOR, fill="white",
             dash=dash)
    c.path([tuple(hip), tuple(neck)], color=col, width=w, dash=dash)
    knee = hip + (0.3 * s, 0.07 * s)
    c.path([tuple(hip), tuple(knee), tuple(knee + (0.12 * s, -0.08 * s))], color=col, width=w, dash=dash)
    sh = neck - (0.0, 0.05 * s)
    c.path([tuple(sh), tuple(sh + (0.22 * s, -0.2 * s))], color=col, width=w, dash=dash)


if __name__ == "__main__":
    print(f"slide: U_1 = {SL_U:.4f} J, v = {SL_V:.6f} m/s (estimate {SL_EST:.3f})")
    print("coaster speeds (m/s):", {k: round(v, 4) for k, v in CO_V.items()})
    print(f"coaster example: U_1 = {CO_U1:.1f} J, U_2 = {CO_U2:.1f} J, K_2 = {CO_K2:.1f} J, v_2^2 = "
          f"{2 * CO_K2 / CO_M:.2f}, v_2 = {CO_V2:.5f} m/s, from 2.0 m/s {CO_V2_FAST:.5f} m/s (estimate {CO_EST:.3f})")
    print(f"pendulum: h = {PE_H:.6f} m, U_g = {PE_U:.6f} J, v = {PE_V:.6f} m/s, at 90 degrees {PE_V90:.6f} m/s "
          f"(estimate {PE_EST:.3f})")
    for _k, _v in CHK.items():
        print(f"check {_k}: {_v:.5f}")
