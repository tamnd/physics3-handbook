"""T1, Chapter 9: the drawings and the data that several figures of the chapter share.

The energy diagrams use reservoir(), machine() and flow() of _t1_07: hot reservoirs in a tint of series5 and cold
ones in a tint of series1, arrows as wide as their energies. kitchen() draws a closed kitchen from above, with a
fridge against its back wall whose door may stand open. cabinet() draws a fridge in cross-section from the front,
with its insulated walls and the cold inside.

isobutane() reads the saturation table of data/T1/nist-webbook-fluids/extract/isobutane.csv, and cycle() works out
the four states of the ideal vapour-compression cycle between two of its temperatures, as in tbl:frg-states and
examples/T1/cycle/fridge.go: 1 saturated vapour at T_c, 2 after an isentropic compression to the pressure of T_h,
3 saturated liquid at T_h, and 4 after the throttle, at h4 = h3. hpm() reads an extract of heatpumpmonitor.org.
"""

import csv
import math
import os

from _t1_06 import rect

from phb.figlib import style, tint

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "T1")
INSIDE = tint("series1", 0.85)       # the cold air inside a fridge
FOAM = tint("muted", 0.8)            # the insulation of its walls
WALL = tint("muted", 0.6)            # the walls of a room


def rows(path):
    """The rows of a CSV extract, as dicts, past its comment line."""
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


def isobutane():
    """The saturation table of isobutane: a dict from T in kelvins (rounded to 0.01) to a dict of floats."""
    out = {}
    for r in rows(os.path.join(DATA, "nist-webbook-fluids", "extract", "isobutane.csv")):
        out[round(float(r["T_K"]), 2)] = {k: float(v) for k, v in r.items()}
    return out


def cycle(tab, tc, th):
    """The states 1 to 4 of the ideal cycle between the saturation temperatures tc and th (kelvins), as dicts of
    T, p, h, s and the vapour fraction x."""
    c, h = tab[round(tc, 2)], tab[round(th, 2)]
    s1, h1 = c["s_v"], c["h_v"]
    x2 = (s1 - h["s_l"]) / (h["s_v"] - h["s_l"])
    h2 = h["h_l"] + x2 * (h["h_v"] - h["h_l"])
    h3, s3 = h["h_l"], h["s_l"]
    x4 = (h3 - c["h_l"]) / (c["h_v"] - c["h_l"])
    s4 = c["s_l"] + x4 * (c["s_v"] - c["s_l"])
    return [dict(T=tc, p=c["p_MPa"], h=h1, s=s1, x=1.0), dict(T=th, p=h["p_MPa"], h=h2, s=s1, x=x2),
            dict(T=th, p=h["p_MPa"], h=h3, s=s3, x=0.0), dict(T=tc, p=c["p_MPa"], h=h3, s=s4, x=x4)]


def hpm(name):
    """An extract of data/T1/heatpumpmonitor: annual, cooling or daily-372."""
    return rows(os.path.join(DATA, "heatpumpmonitor", "extract", name + ".csv"))


def kitchen(c, door=0.0):
    """A closed kitchen seen from above, from (0, 0) to (3, 2), not to scale, with a fridge standing in it at x from
    1.1 to 1.9 and y from 0.9 to 1.5, its back and coils to the top. door is the angle in degrees by which its door
    stands open, hinged at (1.1, 0.9). A cable runs from the fridge to a socket on the right wall. Gives back the
    points that the arrows and the labels need."""
    c.path([(0, 0), (3, 0), (3, 2), (0, 2)], closed=True, color="ink", width=2.0)
    c.rounded_rect(1.1, 0.9, 1.9, 1.5, 0.03, fill=FOAM, color="ink", width=style.VECTOR)
    rect(c, 1.18, 0.98, 1.82, 1.42, INSIDE, width=style.CTRL)
    # the coils at the back of the fridge
    c.path([(1.15 + 0.05 * k, 1.53 + (0.05 if k % 2 else 0)) for k in range(15)], color="ink", width=style.CTRL)
    a = math.radians(door)
    tip = (1.1 + 0.8 * math.cos(a), 0.9 - 0.8 * math.sin(a))
    c.path([(1.1, 0.9), tip], color="ink", width=2.4)
    c.path([(1.9, 1.35), (2.95, 1.35)], color="ink", width=style.CTRL)
    rect(c, 2.92, 1.28, 3.0, 1.42, "white", width=style.CTRL)
    return {"front": (1.5, 0.9), "back": (1.5, 1.6), "tip": tip, "socket": (2.92, 1.35)}


def cabinet(c, x0, y0, x1, y1, t=0.12):
    """A fridge in cross-section from the front, from (x0, y0) to (x1, y1), with walls of foam t thick and the cold
    inside. The compressor sits under it at the back, drawn as a dark box at the lower right."""
    c.rounded_rect(x0, y0, x1, y1, 0.04, fill=FOAM, color="ink", width=style.VECTOR)
    rect(c, x0 + t, y0 + t, x1 - t, y1 - t, INSIDE, width=style.CTRL)
    return (x0 + t, y0 + t, x1 - t, y1 - t)


def bottle(c, x, y, w=0.16, h=0.5, fill=None):
    """A bottle of water standing at (x, y), w wide and h high, with its neck."""
    fill = fill or tint("series5", 0.75)
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 0.7 * h), (x + w / 5, y + 0.82 * h),
               (x + w / 5, y + h), (x - w / 5, y + h), (x - w / 5, y + 0.82 * h), (x - w / 2, y + 0.7 * h)],
              fill=fill, color="ink", width=style.CTRL)

