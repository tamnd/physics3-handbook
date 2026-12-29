"""F7, Chapter 2, fig:nas-nights, Section 3 (Galileo's notes). Galileo's observations of 15 January to 4 February
1610, one row a night, redrawn from the distances that he prints (Favaro, Opere III.1, 1892, pp. 82 to 88, via
data/F7/sidereus-1610). Where he gives two observations in a night, the first with an hour is drawn. East is on the
left, as in his drawings: a star at offset x east of Jupiter is drawn at -x. Accent: the stars at 9 minutes or more
from Jupiter, taken as the outer moon."""

import datetime
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _f7_02 import STARS  # noqa: E402

from phb.figlib import figure  # noqa: E402

MONTH = {1: "Jan", 2: "Feb"}
NIGHTS = []
for r in STARS:
    if not ("1610-01-15" <= r["date"] <= "1610-02-04") or r["hour"] == "":
        continue
    hm = (int(r["hour"]), int(r["minute"] or 0))
    if not NIGHTS or NIGHTS[-1][0] != r["date"]:
        NIGHTS.append((r["date"], hm, []))
    if NIGHTS[-1][1] == hm:
        NIGHTS[-1][2].append(float(r["offset_arcmin"]))
assert len(NIGHTS) == 19 and all(abs(x) <= 14 for _, _, xs in NIGHTS for x in xs)
SIDES = {d: [x > 0 for x in xs if abs(x) >= 9] for d, _, xs in NIGHTS}
assert all(not any(SIDES[d]) for d in SIDES if d <= "1610-01-19")
assert all(all(SIDES[d]) and SIDES[d] for d in SIDES if "1610-01-23" <= d <= "1610-01-26")
assert all(not any(SIDES[d]) for d in SIDES if d >= "1610-01-31")


def name(date, hm):
    d = datetime.date.fromisoformat(date)
    h = f"{hm[0]} h" if hm[1] == 0 else f"{hm[0]} h {hm[1]} m"
    return f"{d.day} {MONTH[d.month]}, {h}"


ALT = ("Nineteen horizontal rows, one for each night from 15 January to 4 February 1610, labelled on the left with "
       "the date and the hour after sunset. In each row a filled circle in the middle stands for Jupiter, and hollow "
       "marks on the row stand for the little stars at their distances, on an axis from 14 minutes east on the left "
       "to 14 minutes west on the right. The words east and west are written at the top left and top right. Stars at "
       "9 minutes or more from Jupiter are drawn in the accent colour. They lie on the right from 15 to 19 January, "
       "on the left from 23 to 26 January, and on the right from 31 January to 4 February.")


@figure("f7-02-nights", size=(4.25, 3.6), aspect="auto", alt=ALT)
def nights(c):
    n = len(NIGHTS)
    c.view(-24, 15.5, -2.6, n + 0.6)
    for k, (date, hm, xs) in enumerate(NIGHTS):
        y = n - 1 - k
        c.segment((-14, y), (14, y), color="light", width=0.4)
        c.text((-14.6, y), name(date, hm), pos="left", gap=1)
        c.point((0, y), r=2.6)
        for x in xs:
            c.point((-x, y), hollow=True, r=1.8, color="accent" if abs(x) >= 9 else "ink")
    c.text((-14, n - 0.1), "east", pos="above right", gap=1)
    c.text((14, n - 0.1), "west", pos="above left", gap=1)
    c.segment((-14, -0.9), (14, -0.9), color="ink", width=0.5)
    for v in (-14, -7, 0, 7, 14):
        c.tick((v, -0.9), direction=(0, 1))
        c.label((v, -0.9), str(abs(v)), pos="below", gap=2, tick=True)
    c.text((0, -1.7), "distance from Jupiter (minutes of arc)", pos="below", gap=1)
