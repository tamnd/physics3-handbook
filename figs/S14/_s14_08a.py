"""S14, Chapter 8, the opening and sections 1 to 4 (part W1): the numbers and the drawing helpers shared by the
figures s14-08-... of index.md, sec:trd-interactions, sec:trd-third-law, sec:trd-fbd and sec:trd-systems. Run this
file to print every number that the text gives. All the values are made up for the text, except g (\\const{g}, 9.81
m/s^2) and the mass of the Earth, (GM)_E / G from constants.yaml.

TRUCK AND FLY (sec:trd-third-law, made up): a fly of 2.0e-5 kg (20 mg) hangs in the air in front of a truck of
1.0e4 kg at 25 m/s. During the hit the fly reaches the speed of the truck in about 1.0 ms, so its acceleration is
about 25 / 0.0010 = 2.5e4 m/s^2 and the force on it 2.0e-5 x 2.5e4 = 0.50 N. The truck gets 0.50 N backward:
a = 0.50 / 1.0e4 = 5.0e-5 m/s^2, and in 1.0 ms it loses 5.0e-8 m/s.
APPLE (ex:trd-apple): an apple of 0.20 kg falls; the pull of the Earth on it is 0.20 x 9.81 = 1.962 N, printed 1.96 N.
The mass of the Earth is (GM)_E / G = 5.972e24 kg, printed 5.97e24 kg. The Earth gets 1.96 N toward the apple, so
its acceleration is 1.96 / 5.97e24 = 3.3e-25 m/s^2 (two digits, as the mass of the apple). In a fall of 1.5 m the
Earth moves 1.5 x 0.20 / 5.97e24 = 5.0e-26 m toward the apple (the same time from rest, so the distances are in the
ratio of the accelerations, which is the inverse ratio of the masses).
PUSH (fig:trd-push-box, made up): a person of 60 kg pushes a box of 20 kg from rest; the push of the hands 60 N,
the friction of the floor on the box 50 N: net 10 N, a = 0.50 m/s^2. The person moves with the box: the push of the
box on her hands 60 N back, m a = 30 N, so the push of the floor on her feet is 90 N forward.
LAMP (ex:trd-lamp): a lamp with a weight of 12 N hangs at rest on a light cord: the pull of the cord on the lamp
12 N up; the pull of the lamp on the cord 12 N down; the pull of the ceiling on the cord 12 N up; the pull of the cord
on the ceiling 12 N down.
BLOCKS (ex:trd-blocks): block A of 2.0 kg and block B of 3.0 kg side by side on a smooth floor, a push of 10 N on A:
a = 10 / 5.0 = 2.0 m/s^2, the push of A on B 3.0 x 2.0 = 6.0 N; check on A: 10 - 6.0 = 4.0 N = 2.0 x 2.0. The same
push on B from the other side: 2.0 x 2.0 = 4.0 N between them.
TRAILER (ex:trd-trailer, made up): a car of 1200 kg tows a trailer of 400 kg on a level road; the push of the road on
the driving wheels of the car 2200 N; the drag and the rolling resistance 400 N on the car and 200 N on the trailer:
the net external force 1600 N on 1600 kg, a = 1.00 m/s^2; the pull of the bar on the trailer 200 + 400 x 1.00 =
600 N; check on the car: 2200 - 400 - 600 = 1200 N = 1200 x 1.00.
"""

import math

import numpy as np

from phb.figlib import style

G = 9.81                                  # m/s^2, \const{g}
GM_E, G_NEWTON = 3.986004e14, 6.67430e-11  # constants.yaml: GM_E (IAU 2015) and G (CODATA 2022)

# ------------------------------------------------------------------------------------------------ the truck and the fly
FLY_M, TRUCK_M, TRUCK_V, HIT_T = 2.0e-5, 1.0e4, 25.0, 1.0e-3
FLY_A = TRUCK_V / HIT_T
HIT_F = FLY_M * FLY_A
TRUCK_A = HIT_F / TRUCK_M
TRUCK_DV = TRUCK_A * HIT_T
assert f"{FLY_A:.2g} {HIT_F:.2f} {TRUCK_A:.2g} {TRUCK_DV:.2g}" == "2.5e+04 0.50 5e-05 5e-08", (FLY_A, HIT_F, TRUCK_A)
assert math.isclose(FLY_A / TRUCK_A, TRUCK_M / FLY_M)          # the ratio of the accelerations is 5e8

# ------------------------------------------------------------------------------------------------ the apple and the Earth
APPLE_M, APPLE_H = 0.20, 1.5
APPLE_W = APPLE_M * G
EARTH_M = GM_E / G_NEWTON
assert f"{APPLE_W:.3f} {EARTH_M:.4g}" == "1.962 5.972e+24", (APPLE_W, EARTH_M)
EARTH_A = APPLE_W / EARTH_M
assert f"{EARTH_A:.2g} {1.96 / 5.97e24:.2g} {APPLE_M * G / 5.97e24:.2g}" == "3.3e-25 3.3e-25 3.3e-25", EARTH_A
EARTH_D = APPLE_H * APPLE_M / EARTH_M
assert f"{EARTH_D:.2g} {APPLE_H * APPLE_M / 5.97e24:.2g}" == "5e-26 5e-26", EARTH_D
FALL_T = math.sqrt(2 * APPLE_H / G)
assert math.isclose(0.5 * EARTH_A * FALL_T ** 2, EARTH_D)       # the same result from the time of the fall

# ------------------------------------------------------------------------------------------------ the push on a box
BOX_M, PERSON_M, BOX_PUSH, BOX_FRIC = 20.0, 60.0, 60.0, 50.0
BOX_A = (BOX_PUSH - BOX_FRIC) / BOX_M
FEET = PERSON_M * BOX_A + BOX_PUSH
assert (BOX_A, FEET) == (0.5, 90.0)

# ------------------------------------------------------------------------------------------------ the lamp
LAMP_W = 12.0

# ------------------------------------------------------------------------------------------------ two blocks
MA, MB, PUSH = 2.0, 3.0, 10.0
BL_A = PUSH / (MA + MB)
F_AB = MB * BL_A
assert (BL_A, F_AB, PUSH - F_AB, MA * BL_A) == (2.0, 6.0, 4.0, 4.0)
F_OTHER = MA * BL_A                     # the same push on B: the force between the blocks
assert F_OTHER == 4.0

# ------------------------------------------------------------------------------------------------ a car and a trailer
CAR_M, TRL_M, ROAD, CAR_RES, TRL_RES = 1200.0, 400.0, 2200.0, 400.0, 200.0
TR_A = (ROAD - CAR_RES - TRL_RES) / (CAR_M + TRL_M)
BAR = TRL_RES + TRL_M * TR_A
assert (TR_A, BAR, ROAD - CAR_RES - BAR, CAR_M * TR_A) == (1.0, 600.0, 1200.0, 1200.0)


# ------------------------------------------------------------------------------------------------ drawing helpers
def pair_marks(c, p, v, n=1, color="ink"):
    """The mark of one interaction pair: n small strokes across the middle of the arrow from p along v."""
    p, v = np.asarray(p, float), np.asarray(v, float)
    c.equal_marks(tuple(p + 0.4 * v), tuple(p + 0.6 * v), n=n, color=color)


def stick(c, foot, h=1.0, facing=1, arm=-60.0, color="ink"):
    """A stick person of height h standing with the middle of the feet at `foot`, facing right (facing=1) or left
    (facing=-1). arm is the angle in degrees of the front arm (0 points forward). Gives back the front hand."""
    x, y = foot
    s = facing
    hr = 0.11 * h
    hip, neck = np.array([x, y + 0.48 * h]), np.array([x + s * 0.03 * h, y + 0.78 * h])
    c.circle(tuple(neck + (0, hr + 0.02 * h)), hr, color=color, width=style.VECTOR, fill="white")
    for q in (neck, (x - 0.12 * h, y), (x + 0.12 * h, y)):
        c.path([tuple(hip), tuple(q)], color=color, width=style.CURVE)
    sh = neck - (0, 0.05 * h)
    a = math.radians(arm)
    hand = sh + 0.32 * h * np.array([s * math.cos(a), math.sin(a)])
    c.path([tuple(sh), tuple(hand)], color=color, width=style.CURVE)
    c.path([tuple(sh), tuple(sh + (-s * 0.1 * h, -0.27 * h))], color=color, width=style.CURVE)
    return hand


def walker(c, p, h=1.0, color="ink"):
    """A stick person who walks to the right, the hip above p: the front leg reaches forward and the back leg pushes
    on the ground behind. Gives back the back foot."""
    x, y = p
    hr = 0.11 * h
    hip, neck = np.array([x, y + 0.47 * h]), np.array([x + 0.05 * h, y + 0.78 * h])
    c.circle(tuple(neck + (0.01 * h, hr + 0.02 * h)), hr, color=color, width=style.VECTOR, fill="white")
    c.path([tuple(hip), tuple(neck)], color=color, width=style.CURVE)
    back, front = np.array([x - 0.2 * h, y]), np.array([x + 0.17 * h, y + 0.02 * h])
    knee = hip + (0.1 * h, -0.22 * h)
    c.path([tuple(hip), tuple(knee), tuple(front)], color=color, width=style.CURVE)
    c.path([tuple(hip), tuple(back)], color=color, width=style.CURVE)
    c.path([tuple(back), tuple(back + (0.07 * h, 0))], color=color, width=style.CURVE)
    c.path([tuple(front), tuple(front + (0.07 * h, 0))], color=color, width=style.CURVE)
    sh = neck - (0, 0.05 * h)
    c.path([tuple(sh), tuple(sh + (0.13 * h, -0.27 * h))], color=color, width=style.CURVE)
    c.path([tuple(sh), tuple(sh + (-0.15 * h, -0.25 * h))], color=color, width=style.CURVE)
    return back


def skates(c, foot, h=1.0):
    """The blades of two ice skates under the feet of a stick person of height h whose feet are at `foot`."""
    x, y = foot
    for dx in (-0.12 * h, 0.12 * h):
        c.path([(x + dx - 0.07 * h, y - 0.03 * h), (x + dx + 0.07 * h, y - 0.03 * h)], color="ink",
               width=style.VECTOR)
        c.path([(x + dx, y), (x + dx, y - 0.03 * h)], color="ink", width=style.CTRL)


def truck(c, x0, y0, L=2.0, H=0.8, fill="muted!30"):
    """A truck seen from the side, facing right: the lower left corner of the box at (x0, y0 + the wheel). Gives back
    the front of the cab at the height of the windscreen."""
    r = 0.11 * H
    yb = y0 + 1.6 * r
    box = [(x0, yb), (x0 + 0.66 * L, yb), (x0 + 0.66 * L, yb + H), (x0, yb + H)]
    c.path(box, color="ink", width=style.VECTOR, closed=True, fill=fill)
    cx = x0 + 0.68 * L
    cab = [(cx, yb), (x0 + L, yb), (x0 + L, yb + 0.45 * H), (x0 + 0.93 * L, yb + 0.8 * H), (cx, yb + 0.8 * H)]
    c.path(cab, color="ink", width=style.VECTOR, closed=True, fill=fill)
    c.path([(cx + 0.04 * L, yb + 0.47 * H), (x0 + 0.975 * L, yb + 0.47 * H), (x0 + 0.92 * L, yb + 0.72 * H),
            (cx + 0.04 * L, yb + 0.72 * H)], color="ink", width=style.CTRL, closed=True, fill="white")
    for xx in (x0 + 0.12 * L, x0 + 0.5 * L, x0 + 0.86 * L):
        c.circle((xx, y0 + r), r, color="ink", width=style.VECTOR, fill="ink!70")
    return np.array([x0 + L, yb + 0.6 * H])


def fly(c, p, s=0.12):
    """A fly seen from the side, its body about s long, facing left, its middle at p."""
    x, y = p
    c.circle((x - 0.42 * s, y + 0.02 * s), 0.18 * s, color="ink", width=style.CTRL, fill="ink!70")
    pts = [(x - 0.25 * s + 0.5 * s * (1 - math.cos(t)) , y + 0.2 * s * math.sin(t))
           for t in np.linspace(0, 2 * math.pi, 37)]
    c.path(pts, color="ink", width=style.CTRL, closed=True, fill="ink!60")
    for dx, dy in ((0.05, 0.38), (0.22, 0.34)):
        wing = [(x + dx * s + 0.13 * s * math.cos(t), y + dy * s + 0.2 * s * math.sin(t))
                for t in np.linspace(0, 2 * math.pi, 37)]
        c.path(wing, color="ink", width=style.CONSTR, closed=True, fill="white")


def apple(c, p, r=0.12, fill="muted!45"):
    """An apple with its middle at p: a round body, a stem and a leaf."""
    x, y = p
    c.circle((x, y), r, color="ink", width=style.VECTOR, fill=fill)
    c.path([(x, y + 0.85 * r), (x + 0.12 * r, y + 1.35 * r)], color="ink", width=style.VECTOR)
    leaf = [(x + 0.1 * r, y + 1.15 * r), (x + 0.5 * r, y + 1.45 * r), (x + 0.75 * r, y + 1.2 * r),
            (x + 0.35 * r, y + 1.05 * r)]
    c.path(leaf, color="ink", width=style.CTRL, closed=True, fill="white")


def earth(c, p, r=0.5):
    """The Earth as a ball (not to scale) with a light fill and two arcs of coast, its middle at p."""
    c.circle(tuple(p), r, color="ink", width=style.VECTOR, fill="muted!25")
    x, y = p
    for a0, a1, k in ((100, 160, 0.7), (-40, 20, 0.55)):
        t = np.radians(np.linspace(a0, a1, 15))
        c.path([(x + k * r * math.cos(u), y + k * r * math.sin(u)) for u in t], color="muted", width=style.CTRL)


def bar_magnet(c, x0, y0, w=0.6, h=0.16):
    """A bar magnet lying flat, lower left corner at (x0, y0): the left half grey, the right half white, with the
    letters N (left) and S (right). Gives back the middle of its right end."""
    c.rounded_rect(x0, y0, x0 + w / 2, y0 + h, 0.01, color="ink", width=style.VECTOR, fill="muted!55")
    c.rounded_rect(x0 + w / 2, y0, x0 + w, y0 + h, 0.01, color="ink", width=style.VECTOR, fill="white")
    c.text((x0 + w / 4, y0 + h / 2), "N")
    c.text((x0 + 3 * w / 4, y0 + h / 2), "S")
    return np.array([x0 + w, y0 + h / 2])


def nail(c, x0, y, L=0.4):
    """An iron nail lying flat with its head at x0 (left) and its point at x0 + L, on the line y."""
    c.path([(x0, y - 0.045), (x0, y + 0.045)], color="ink", width=1.6)
    c.path([(x0, y - 0.015), (x0 + L - 0.06, y - 0.015), (x0 + L, y), (x0 + L - 0.06, y + 0.015), (x0, y + 0.015)],
           color="ink", width=style.CTRL, closed=True, fill="muted!60")


def table(c, x0, x1, top, leg=0.5, thick=0.06, fill="muted!35"):
    """A table seen from the side: a top from x0 to x1 whose upper face is at `top`, on two legs."""
    c.path([(x0, top), (x1, top), (x1, top - thick), (x0, top - thick)], color="ink", width=style.VECTOR,
           closed=True, fill=fill)
    for x in (x0 + 0.08, x1 - 0.12):
        c.path([(x, top - thick), (x + 0.04, top - thick), (x + 0.04, top - thick - leg), (x, top - thick - leg)],
               color="ink", width=style.CTRL, closed=True, fill=fill)


def book(c, x0, y0, w=0.5, h=0.12, fill="muted!45"):
    """A closed book lying flat, with its lower left corner at (x0, y0). Gives back its middle."""
    c.rounded_rect(x0, y0, x0 + w, y0 + h, 0.012, color="ink", width=style.CTRL, fill=fill)
    c.path([(x0 + 0.04 * w, y0 + 0.3 * h), (x0 + 0.97 * w, y0 + 0.3 * h)], color="ink", width=style.AXIS)
    return np.array([x0 + w / 2, y0 + h / 2])


def lamp(c, top, s=0.3, fill="muted!40"):
    """A ceiling lamp with the top of its shade at `top`: a shade like a bell and a bulb under it. Gives back the
    middle of the lamp."""
    x, y = top
    shade = [(x - 0.12 * s, y), (x + 0.12 * s, y), (x + 0.5 * s, y - 0.5 * s), (x - 0.5 * s, y - 0.5 * s)]
    c.path(shade, color="ink", width=style.VECTOR, closed=True, fill=fill)
    c.circle((x, y - 0.6 * s), 0.13 * s, color="ink", width=style.CTRL, fill="white")
    return np.array([x, y - 0.3 * s])


def car_side(c, x0, y0, w=1.1, h=0.42, fill="muted!30"):
    """A car seen from the side, facing right, the bottom of its wheels on the line y0 and its back at x0. Gives back
    the point of the tow hook at the back."""
    yb = y0 + 0.1 * w
    body = [(x0, yb), (x0 + w, yb), (x0 + w, yb + 0.45 * h), (x0 + 0.78 * w, yb + 0.55 * h),
            (x0 + 0.62 * w, yb + h), (x0 + 0.22 * w, yb + h), (x0 + 0.08 * w, yb + 0.55 * h), (x0, yb + 0.5 * h)]
    c.path(body, color="ink", width=style.VECTOR, closed=True, fill=fill)
    c.path([(x0 + 0.27 * w, yb + 0.58 * h), (x0 + 0.27 * w, yb + 0.9 * h), (x0 + 0.58 * w, yb + 0.9 * h),
            (x0 + 0.68 * w, yb + 0.58 * h)], color="ink", width=style.CTRL, closed=True, fill="white")
    for xx in (x0 + 0.22 * w, x0 + 0.78 * w):
        c.circle((xx, y0 + 0.1 * w), 0.1 * w, color="ink", width=style.VECTOR, fill="ink!70")
    return np.array([x0, yb + 0.15 * h])


def trailer(c, x0, y0, w=0.7, h=0.32, fill="muted!15"):
    """A box trailer seen from the side, its back at x0 and the bottom of its wheel on the line y0. Gives back the
    front corner of its floor, where the bar starts."""
    r = 0.09
    yb = y0 + 2 * r
    c.path([(x0, yb), (x0 + w, yb), (x0 + w, yb + h), (x0, yb + h)], color="ink", width=style.VECTOR, closed=True,
           fill=fill)
    c.circle((x0 + w / 2, y0 + r), r, color="ink", width=style.VECTOR, fill="ink!70")
    return np.array([x0 + w, yb + 0.04])


def cross(c, p, s=0.07, width=1.4):
    """A cross, the mark of a wrong arrow, with its middle at p."""
    x, y = p
    c.path([(x - s, y - s), (x + s, y + s)], color="ink", width=width)
    c.path([(x - s, y + s), (x + s, y - s)], color="ink", width=width)


def dashed_box(c, x0, y0, x1, y1, r=0.06):
    """The boundary of a system: a dashed rounded box."""
    c.rounded_rect(x0, y0, x1, y1, r, color="ink", width=style.CTRL, dash="dashed")


if __name__ == "__main__":
    print(f"truck and fly: a_fly {FLY_A:.3g} m/s^2, F {HIT_F:.3g} N, a_truck {TRUCK_A:.3g} m/s^2, "
          f"dv {TRUCK_DV:.3g} m/s, ratio {FLY_A / TRUCK_A:.3g}")
    print(f"apple: pull {APPLE_W:.4f} N, M_E {EARTH_M:.5g} kg, a_E {EARTH_A:.4g} (printed inputs "
          f"{1.96 / 5.97e24:.4g}) m/s^2, Earth moves {EARTH_D:.4g} m in {FALL_T:.3f} s")
    print(f"push: a {BOX_A} m/s^2, floor on feet {FEET} N")
    print(f"blocks: a {BL_A} m/s^2, F_AB {F_AB} N, on A {PUSH - F_AB} = {MA * BL_A}; other side {F_OTHER} N")
    print(f"trailer: a {TR_A} m/s^2, bar {BAR} N, car {ROAD - CAR_RES - BAR} = {CAR_M * TR_A}")
