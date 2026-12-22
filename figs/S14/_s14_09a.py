"""S14, Chapter 9, the opening and sections 1 to 3 (part W1): the numbers and the drawing helpers shared by the
figures s14-09-... of index.md, sec:wgt-weight, sec:wgt-normal and sec:wgt-scales. Run this file to print every number
that the text gives. g is \\const{g}, 9.81 m/s^2; the other values are given below with their sources.

OPENING (index.md): a person of 60 kg on a bathroom scale in a lift that speeds up upward at 1.2 m/s^2, moves up at a
steady speed, and slows at 1.2 m/s^2. The scale pushes up with m (g + a): 660.6, 588.6 and 516.6 N, and a scale in
kilograms shows this push divided by g: 67.3, 60.0 and 52.7 kg (the numbers of ex:wgt-lift-60 in sec:wgt-lifts).
STUDENT (ex:wgt-student): a student of 50 kg weighs 50 x 9.81 = 490.5 N (exact; about 491 N) on the Earth; on the Moon,
with g = 1.62 m/s^2 (NASA Moon fact sheet, williams2024), 50 x 1.62 = 81.0 N; on Mars, with g = 3.7 m/s^2 (NASA
planetary fact sheet, williams2026), 50 x 3.7 = 185 N. The Moon value is 0.165 of the Earth value, about 1/6.
LATITUDE (ex:wgt-hanoi-pole): the normal gravity of WGS 84 from data/S14/normal-gravity: 9.786978 m/s^2 at Hanoi
(21.03 degrees N) and 9.832185 m/s^2 at the North Pole. The text prints 9.7870 and 9.8322. The student of 50 kg weighs
489.35 N in Hanoi and 491.61 N at the pole: 2.26 N more, 0.46 % (the same as the change of g). 2.26 N is about the
weight of 0.230 kg (2.26 / 9.81), a cup of water.
BOOK (ex:wgt-book-push): a book of 2.0 kg at rest on a level table weighs 2.0 x 9.81 = 19.62 N. A hand pushes down on it
with 5.0 N: the table pushes up with 19.62 + 5.0 = 24.62 N, printed 24.6 N. A hand pulls up on it with 5.0 N: the
table pushes up with 19.62 - 5.0 = 14.62 N, printed 14.6 N. A pull up of 19.6 N makes the normal force zero.
FLOUR (fig:wgt-kitchen): a bowl of flour with a mass of 0.500 kg (bowl and flour) on a kitchen scale: the scale is
pushed down with 0.500 x 9.81 = 4.905 N and shows 4.905 / 9.81 kg = 500 g. A finger presses down on the bowl with
1.0 N: the push on the scale is 5.905 N and it shows 5.905 / 9.81 = 0.6019 kg, printed 602 g.
"""

import csv
import math
import os

import numpy as np

from phb.figlib import style

G = 9.81                                  # m/s^2, \const{g}

# ------------------------------------------------------------------------------------------------ the opening
LIFT_M = 60.0                             # kg, the person in the lift
LIFT_A = 1.2                              # m/s^2, the size of the acceleration of the lift
LIFT_FN = [LIFT_M * (G + a) for a in (LIFT_A, 0.0, -LIFT_A)]
LIFT_KG = [f / G for f in LIFT_FN]
LIFT_READ = [f"{k:.1f} kg" for k in LIFT_KG]
assert LIFT_READ == ["67.3 kg", "60.0 kg", "52.7 kg"]

# ------------------------------------------------------------------------------------------------ section 1
G_MOON = 1.62                             # m/s^2, williams2024
G_MARS = 3.7                              # m/s^2, williams2026 (the planetary fact sheet gives two digits)
STUDENT_M = 50.0                          # kg
W_EARTH = STUDENT_M * G
W_MOON = STUDENT_M * G_MOON
W_MARS = STUDENT_M * G_MARS
assert abs(W_EARTH - 490.5) < 1e-9 and round(W_MOON, 1) == 81.0 and round(W_MARS) == 185

HERE = os.path.dirname(os.path.abspath(__file__))
GAMMA_CSV = os.path.join(HERE, "..", "..", "data", "S14", "normal-gravity", "extract", "normal-gravity.csv")
with open(GAMMA_CSV, newline="") as _fh:
    _rows = list(csv.DictReader(_fh))
GAMMA_LAT = [(float(r["latitude_deg"]), float(r["normal_gravity_m_s2"])) for r in _rows if not r["place"]]
GAMMA_PLACE = {r["place"]: (float(r["latitude_deg"]), float(r["normal_gravity_m_s2"])) for r in _rows if r["place"]}
assert len(GAMMA_LAT) == 19 and GAMMA_LAT[0] == (0.0, 9.780325) and GAMMA_LAT[-1] == (90.0, 9.832185)
G_HANOI = GAMMA_PLACE["Hanoi"][1]
G_POLE = GAMMA_PLACE["North Pole"][1]
W_HANOI = STUDENT_M * G_HANOI
W_POLE = STUDENT_M * G_POLE
W_DIFF = W_POLE - W_HANOI
assert round(G_HANOI, 4) == 9.7870 and round(G_POLE, 4) == 9.8322
assert round(W_HANOI, 2) == 489.35 and round(W_POLE, 2) == 491.61 and round(W_DIFF, 2) == 2.26
assert round(STUDENT_M * 9.7870, 2) == 489.35 and round(STUDENT_M * 9.8322, 2) == 491.61  # from the printed g
assert round(100 * W_DIFF / W_HANOI, 2) == 0.46 and round(W_DIFF / G, 3) == 0.230

# ------------------------------------------------------------------------------------------------ section 2
BOOK_M = 2.0                              # kg
BOOK_W = BOOK_M * G
PUSH = 5.0                                # N, the push down or the pull up of the hand
FN_PUSH = BOOK_W + PUSH
FN_PULL = BOOK_W - PUSH
assert round(BOOK_W, 2) == 19.62 and round(FN_PUSH, 1) == 24.6 and round(FN_PULL, 1) == 14.6

# ------------------------------------------------------------------------------------------------ section 3
FLOUR_M = 0.500                           # kg, the bowl and the flour
FINGER = 1.0                              # N
FLOUR_W = FLOUR_M * G
FLOUR_READ = FLOUR_W / G
FINGER_READ = (FLOUR_W + FINGER) / G
assert round(FLOUR_W, 3) == 4.905 and round(1000 * FLOUR_READ) == 500 and round(1000 * FINGER_READ) == 602


# ------------------------------------------------------------------------------------------------ drawing helpers
def lift(c, x0, y0, w=1.0, h=1.4, cable=0.3, fill="muted!12"):
    """A lift car seen from the side, with the lower left corner of its floor at (x0, y0), w wide and h high, and its
    cable from the middle of the roof up by `cable`. Gives back the middle of the floor."""
    c.path([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], color="ink", width=style.VECTOR, closed=True,
           fill=fill)
    c.path([(x0 + w / 2, y0 + h), (x0 + w / 2, y0 + h + cable)], color="ink", width=style.CTRL)
    return np.array([x0 + w / 2, y0])


def bath_scale(c, p, w=0.42, h=0.07, fill="muted!35"):
    """A bathroom scale seen from the side, standing on the floor with the middle of its base at p: a flat box with a
    small window on its front. Gives back the middle of its top."""
    x, y = p
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.015, color="ink", width=style.CTRL, fill=fill)
    c.rounded_rect(x + 0.12 * w, y + 0.22 * h, x + 0.38 * w, y + 0.78 * h, 0.006, color="ink", width=style.AXIS,
                   fill="white")
    return np.array([x, y + h])


def reading(c, p, text, w=0.62, h=0.2):
    """A display that shows `text` (a reading such as 60.0 kg), drawn large, centred on p."""
    x, y = p
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.03, color="ink", width=style.CTRL, fill="white")
    c.text((x, y), text, pos="center")


def leader(c, p, q):
    """A thin line from p to q, from a display to the part it belongs to."""
    c.path([tuple(p), tuple(q)], color="muted", width=style.CONSTR)


def kitchen_scale(c, p, w=0.7, h=0.14, fill="muted!35"):
    """A kitchen scale seen from the side, with the middle of its base at p: a box with a flat pan on a short post.
    Gives back the middle of the top of the pan."""
    x, y = p
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.02, color="ink", width=style.CTRL, fill=fill)
    c.path([(x - 0.04, y + h), (x + 0.04, y + h), (x + 0.04, y + h + 0.05), (x - 0.04, y + h + 0.05)],
           color="ink", width=style.AXIS, closed=True, fill=fill)
    top = y + h + 0.05
    c.path([(x - 0.4 * w, top), (x + 0.4 * w, top), (x + 0.4 * w, top + 0.025), (x - 0.4 * w, top + 0.025)],
           color="ink", width=style.CTRL, closed=True, fill=fill)
    return np.array([x, top + 0.025])


def bowl(c, p, w=0.46, h=0.2, fill="muted!20"):
    """A bowl of flour standing with the middle of its base at p. Gives back the middle of the top of the flour."""
    x, y = p
    t = np.radians(np.linspace(180, 360, 25))
    rim = [(x + w / 2 * math.cos(a), max(y, y + h + 1.25 * h * math.sin(a))) for a in t]
    c.path(rim, color="ink", width=style.CTRL, closed=True, fill=fill)
    c.path([(x - 0.42 * w, y + 0.85 * h), (x + 0.42 * w, y + 0.85 * h)], color="muted", width=style.CONSTR)
    return np.array([x, y + 0.85 * h])


def spring_column(c, x, y0, y1, coils=5, width=0.22):
    """A spring standing upright from y0 to y1 at x, drawn as a zigzag with a plate on its top."""
    from phb.figlib import physics as ph
    ph.spring(c, (x, y0), (x, y1), coils=coils, width=width, lead=0.04)


def board(c, x0, x1, y, sag=0.0, thick=0.05, fill="muted!35", legs=0.3):
    """A thin board on two supports at x0 and x1, its top at y at the ends and `sag` lower in the middle (a smooth
    bend). The supports are small blocks under the ends, down to the floor at y - legs (long legs make a table).
    Gives back the middle of the top."""
    xs = np.linspace(x0, x1, 41)
    L = x1 - x0
    top = [(x, y - sag * (1 - (2 * (x - x0) / L - 1) ** 2)) for x in xs]
    bot = [(x, yy - thick) for x, yy in top][::-1]
    c.path(top + bot, color="ink", width=style.CTRL, closed=True, fill=fill)
    for xe in (x0 + 0.04, x1 - 0.12):
        c.path([(xe, y - thick), (xe + 0.08, y - thick), (xe + 0.08, y - legs), (xe, y - legs)], color="ink",
               width=style.CTRL, closed=True, fill="muted!20")
    return np.array([(x0 + x1) / 2, y - sag])


HAND = [(-0.5, -0.2), (-0.36, -0.06), (-0.18, -0.005), (0.1, 0.0), (0.2, 0.025), (0.26, 0.07), (0.3, 0.06),
        (0.29, 0.0), (0.22, -0.07), (0.05, -0.11), (-0.2, -0.14), (-0.4, -0.27)]


def hand(c, p, turn="up", size=1.0):
    """An open hand seen from the side, with the middle of its palm at p, drawn from the outline HAND (palm up, fingers
    to the right, the forearm off to the lower left). turn: "up" (palm up), "down" (palm down, fingers to the right,
    the forearm off to the upper left) or "right" (palm toward a wall on the right, fingers up, the forearm off to
    the lower left)."""
    x, y = p
    m = {"up": lambda u, v: (u, v), "down": lambda u, v: (u, -v), "right": lambda u, v: (v, -u)}[turn]
    flat = turn != "up"           # a hand pressed on a surface: the fingers lie flat on it
    pts = [(u, min(v, 0.0) if flat else v) for u, v in HAND]
    pts = [m(-u, v) if turn == "right" else m(u, v) for u, v in pts]
    c.path([(x + size * u, y + size * v) for u, v in pts], color="ink", width=style.CTRL, fill="muted!15",
           smooth=True)


def book(c, p, w=0.42, h=0.1):
    """A closed book lying flat with the middle of its base at p: a cover with a darker spine at the left. Gives back
    the middle of its top."""
    x, y = p
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.012, color="ink", width=style.CTRL, fill="muted!20")
    c.rounded_rect(x - w / 2, y, x - w / 2 + 0.05, y + h, 0.012, color="ink", width=style.CTRL, fill="muted!50")
    return np.array([x, y + h])


def fbd(c, p, forces, k, wbox=0.24, hbox=0.1, gap=3):
    """A free-body diagram on a small box with its middle at p. forces is a list of (f, kind, name, dx, side) or
    (f, kind, name, dx, side, at), at the fraction of the arrow where its name stands (0.5 if not given): f in
    newtons, positive up; an upward force starts at the top of the box, a downward force at the bottom, except a
    push or a pull that acts on the top (kind "push" down), which ends at the top. dx shifts the arrow sideways;
    side 1 puts the name on the right, -1 on the left. k: units of the drawing for each newton."""
    from phb.figlib import physics as ph
    x, y = p
    c.rounded_rect(x - wbox / 2, y - hbox / 2, x + wbox / 2, y + hbox / 2, 0.01, color="ink", width=style.CTRL,
                   fill="muted!45")
    for f, kind, name, dx, side, *rest in forces:
        at = rest[0] if rest else 0.5
        L = k * f
        if f > 0:
            tail = (x + dx, y + hbox / 2)
        elif kind == "push":
            tail = (x + dx, y + hbox / 2 - L)
        else:
            tail = (x + dx, y - hbox / 2)
        ph.force(c, tail, (0.0, L), kind=kind)
        if name:
            c.text((x + dx, tail[1] + at * L), name, pos="right" if side > 0 else "left", gap=gap,
                   color=ph.FORCES[kind])


def pair_marks(c, p, v, n=1, color="ink"):
    """n short strokes across the middle of the arrow from p along v: the sign of one interaction pair."""
    p, v = np.asarray(p, float), np.asarray(v, float)
    m = p + 0.5 * v
    u = v / np.hypot(*v)
    nn = np.array([-u[1], u[0]])
    for i in range(n):
        q = m + (i - (n - 1) / 2) * 0.035 * u
        c.path([tuple(q - 0.035 * nn), tuple(q + 0.035 * nn)], color=color, width=style.CTRL)


if __name__ == "__main__":
    print("opening: F_N =", [round(f, 1) for f in LIFT_FN], "N; reading", LIFT_READ)
    print(f"student: Earth {W_EARTH:.1f} N, Moon {W_MOON:.1f} N, Mars {W_MARS:.1f} N, Moon/Earth {W_MOON / W_EARTH:.3f}")
    print(f"latitude: g Hanoi {G_HANOI:.6f}, pole {G_POLE:.6f}; weights {W_HANOI:.3f}, {W_POLE:.3f} N; "
          f"difference {W_DIFF:.4f} N = {100 * W_DIFF / W_HANOI:.3f} %, the weight of {W_DIFF / G:.4f} kg")
    print(f"book: weight {BOOK_W:.2f} N, pushed {FN_PUSH:.2f} N, pulled {FN_PULL:.2f} N")
    print(f"flour: {FLOUR_W:.3f} N reads {1000 * FLOUR_READ:.1f} g; with the finger {1000 * FINGER_READ:.2f} g")
