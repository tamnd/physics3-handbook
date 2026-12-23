"""E3, Chapter 6, fig:frs-opening. Reflection from glass and water, in four stylized panels (not to scale).

(a) A window by day, seen from inside a room: the street outside (two houses and a tree under a pale sky) is bright,
and the image of the room on the glass (a floor lamp and a person) is a faint ghost over it.
(b) The same window at night: the street is dark, with a few lit windows, and the image of the lit room is plain.
The glass reflects the same small part of the light of the room in both; what changes is the light from outside.
(c) A lake with the Sun high, seen from the side: the sunlight meets the water near the normal (12 degrees), a thick
arrow goes into the water and a thin one comes back, and the stones on the bottom show.
(d) A lake at sunset: the light meets the water near grazing (80 degrees), the thick arrow comes back and a thin one
goes into the water (refracted at 47.6 degrees for n = 1.333, asserted), and a bright sheet of light lies on the
water.
"""

import math

import numpy as np

from _e3_06 import W, ray, snell
from phb.figlib import FILL, figure, style

X1, Y1 = 4.0, 3.0                   # each scene
BAND = 0.3                          # the frame of the window
STREET = 0.55                       # the height of the street in (a) and (b)
SURF = 1.55                         # the height of the water in (c) and (d)
THICK, THIN = 2.4, 0.8              # the arrows of much and of little light
N_W = 1.333
HIGH, LOW = 12.0, 80.0              # the angles of incidence in (c) and (d)
assert round(snell(LOW, 1.0, N_W), 1) == 47.6 and snell(HIGH, 1.0, N_W) < HIGH
P = np.array([2.0, SURF])           # where the sunlight meets the water
RNG = np.random.default_rng(11)
SHEET = [(RNG.uniform(0.3, 3.8), RNG.uniform(SURF - 0.42, SURF - 0.06), RNG.uniform(0.25, 0.8)) for _ in range(26)]
STONES = [(0.45, 0.2, 0.34), (1.15, 0.16, 0.26), (1.75, 0.24, 0.38), (2.55, 0.18, 0.3), (3.2, 0.22, 0.36),
          (3.7, 0.15, 0.22), (0.8, 0.45, 0.18), (2.95, 0.5, 0.16)]
assert all(y + 0.25 * w < SURF - 0.5 for _, y, w in STONES)

ALT = ("Four stylized pictures of reflection. (a) A window by day, seen from inside: through it a bright street with "
       "two houses and a tree; a floor lamp and a person, the image of the room on the glass, are only a faint ghost "
       "over the street. (b) The same window at night: the street is dark, and the image of the lit room, the lamp and "
       "the person, is plain on the glass. (c) A lake seen from the side with the Sun high: the sunlight meets the "
       "water near the normal; a thick arrow goes on into the water and a thin arrow comes back up; stones show on "
       "the bottom. (d) A lake at sunset: the light meets the water near grazing; a thick arrow comes back off the "
       "water and a thin arrow goes in; a bright sheet of light lies on the water.")


def _ellipse(c, x, y, w, h, **kw):
    t = np.linspace(0, 2 * np.pi, 49)
    c.path(np.stack([x + 0.5 * w * np.cos(t), y + 0.5 * h * np.sin(t)], axis=1), closed=True, **kw)


def _house(c, x, w, h, body, roof, windows=None):
    c.polygon([(x, STREET), (x + w, STREET), (x + w, STREET + h), (x, STREET + h)], color=None, fill=body)
    c.polygon([(x - 0.1, STREET + h), (x + w + 0.1, STREET + h), (x + w / 2, STREET + h + 0.45)], color=None,
              fill=roof)
    for i, (dx, dy) in enumerate(((0.2, 0.45), (w - 0.45, 0.45), (0.2, 0.05), (w - 0.45, 0.05))):
        if dy > h - 0.3:
            continue
        fill = windows[i % len(windows)] if windows else "muted!20"
        y = STREET + h - 0.3 - dy
        c.polygon([(x + dx, y), (x + dx + 0.25, y), (x + dx + 0.25, y + 0.22), (x + dx, y + 0.22)], color=None,
                  fill=fill)


def _street(c, night):
    sky, road = ("ink!88", "ink!75") if night else ("muted!6", "muted!22")
    c.polygon([(0, 0), (X1, 0), (X1, Y1), (0, Y1)], color=None, fill=sky, layer=FILL)
    c.polygon([(0, 0), (X1, 0), (X1, STREET), (0, STREET)], color=None, fill=road)
    if night:
        _house(c, 0.25, 1.25, 1.05, "ink!95", "ink!95", windows=("accent!45", "ink!80", "ink!80", "accent!45"))
        _house(c, 2.55, 1.2, 1.25, "ink!95", "ink!95", windows=("ink!80", "accent!45", "ink!80", "ink!80"))
        c.segment((1.95, STREET), (1.95, STREET + 0.55), color="ink", width=2.0)
        c.circle((1.95, STREET + 0.85), 0.36, color=None, fill="ink!95")
    else:
        _house(c, 0.25, 1.25, 1.05, "muted!35", "muted!65")
        _house(c, 2.55, 1.2, 1.25, "muted!30", "muted!60")
        c.segment((1.95, STREET), (1.95, STREET + 0.55), color="muted!80", width=2.0)
        c.circle((1.95, STREET + 0.85), 0.36, color=None, fill="muted!50")
        c.circle((3.35, 2.55), 0.2, color="muted", width=style.CTRL, fill="white")


def _room(c, color, width, opacity, shade, glow=False):
    """The image of the room: a floor lamp and a standing person."""
    x, y = 3.15, 0.25
    if glow:
        c.circle((x, y + 1.75), 0.55, color=None, fill="accent!50", opacity=0.35)
    c.path([(x - 0.22, y), (x + 0.22, y)], color=color, width=width, opacity=opacity)
    c.path([(x, y), (x, y + 1.6)], color=color, width=width, opacity=opacity)
    c.path([(x - 0.18, y + 1.6), (x + 0.18, y + 1.6), (x + 0.11, y + 1.92), (x - 0.11, y + 1.92)], closed=True,
           color=color, width=width, fill=shade, opacity=opacity)
    # the person
    px, h = 1.1, 1.75
    hip, neck = np.array([px, y + 0.48 * h]), np.array([px, y + 0.78 * h])
    hr = 0.11 * h
    c.circle(neck + (0, hr + 0.02 * h), hr, color=color, width=width, opacity=opacity)
    for q in (neck, (px - 0.13 * h, y), (px + 0.13 * h, y)):
        c.path([hip, q], color=color, width=width, opacity=opacity)
    sh = neck - (0, 0.05 * h)
    for d in ((0.14 * h, -0.27 * h), (-0.14 * h, -0.27 * h)):
        c.path([sh, sh + d], color=color, width=width, opacity=opacity)


def _window(c):
    """The frame of the window, in the wall of the room, and the bars across the glass."""
    x0, y0, x1, y1 = -BAND, -BAND, X1 + BAND, Y1 + BAND
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.VECTOR, fill="muted!35",
              layer=FILL - 1)
    c.polygon([(0, 0), (X1, 0), (X1, Y1), (0, Y1)], color="ink", width=style.CTRL)
    c.segment((X1 / 2, 0), (X1 / 2, Y1), color="muted!70", width=3.0)


def _lake(c, sunset):
    sky = "accent!10" if sunset else "muted!6"
    c.polygon([(0, SURF), (X1, SURF), (X1, Y1), (0, Y1)], color=None, fill=sky, layer=FILL)
    c.polygon([(0, 0), (X1, 0), (X1, SURF), (0, SURF)], color=None, fill="accent!16", layer=FILL)
    c.polygon([(0, 0), (X1, 0), (X1, 0.1), (0, 0.1)], color=None, fill="muted!40")
    c.segment((0, SURF), (X1, SURF), color="muted", width=style.CONSTR)
    c.polygon([(0, 0), (X1, 0), (X1, Y1), (0, Y1)], color="ink", width=style.CTRL)
    c.segment((P[0], SURF - 0.6), (P[0], SURF + 0.95), color="muted", width=style.CTRL, dash="dashed")


def _sun_ray(c, t1, r_sun, fill, wi, wr, wt):
    """The Sun on the line of incidence at t1 degrees, the incident ray, and the reflected and transmitted rays with
    the widths wr and wt."""
    s, co = math.sin(math.radians(t1)), math.cos(math.radians(t1))
    d = np.array([s, -co])
    dist = 1.25 if t1 < 45 else 1.65
    sun = P - dist * d
    c.circle(sun, r_sun, color="muted", width=style.CTRL, fill=fill)
    ray(c, sun + (r_sun + 0.06) * d, P, color="accent", width=wi, at=0.55)
    ray(c, P, P + (1.0 if t1 < 45 else 1.6) * np.array([s, co]), color="accent", width=wr, at=0.6)
    t2 = math.radians(snell(t1, 1.0, N_W))
    ray(c, P, P + 1.05 * np.array([math.sin(t2), -math.cos(t2)]), color="accent", width=wt, at=0.6)


@figure("e3-06-opening", size=(W(1.0), 3.6), panels=4, cols=2, share=False, alt=ALT)
def opening(a, b, c, d):
    for p in (a, b, c, d):
        p.view(-BAND - 0.02, X1 + BAND + 0.02, -BAND - 0.02, Y1 + BAND + 0.02)
    # (a) by day: a bright street, a faint ghost of the room
    _street(a, night=False)
    _room(a, "muted", style.VECTOR, 0.45, None)
    _window(a)
    a.caption = "a window by day"
    # (b) at night: a dark street, a plain image of the lit room
    _street(b, night=True)
    _room(b, "white", style.CURVE, 1.0, "accent!55", glow=True)
    _window(b)
    b.caption = "the window at night"
    # (c) the Sun high: most of the light goes in, and the bottom shows
    _lake(c, sunset=False)
    for x, y, w in STONES:
        _ellipse(c, x, y, w, 0.45 * w, color="muted", width=style.CONSTR, fill="muted!45")
    _sun_ray(c, HIGH, 0.2, "white", THICK, THIN, THICK)
    c.caption = "a lake with the Sun high"
    # (d) at sunset: much of the light comes back, a bright sheet on the water
    _lake(d, sunset=True)
    for x, y, w in SHEET:
        d.segment((max(x - 0.5 * w, 0.06), y), (min(x + 0.5 * w, X1 - 0.06), y), color="white", width=2.4)
    _sun_ray(d, LOW, 0.2, "accent!30", THICK, THICK, THIN)
    d.caption = "a lake at sunset"
