"""F6, Chapter 1, fig:prb-four-momenta. The momenta of the four muons of one event, seen along the beam.

The event 1203594102 of run 199319 (2012, four muons) of data/F6/cms-higgs4l, with the mass 125.34 GeV. The arrows
are the transverse components (px, py) of the momenta of the four muons, in GeV; the accent arrow is their sum,
(-12.01, 15.87) GeV. The components along the beam, pz, point out of the page and are not drawn.
"""
import csv
import math
import os

from phb.figlib import figure, style
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
EVENTS = os.path.join(HERE, "..", "..", "data", "F6", "cms-higgs4l", "extract", "events.csv")

with open(EVENTS, encoding="utf-8") as fh:
    ROW = next(r for r in csv.DictReader(fh) if r["Run"] == "199319" and r["Event"] == "1203594102")
LEP = [tuple(float(ROW[f"{q}{i}"]) for q in ("E", "px", "py", "pz")) for i in range(1, 5)]
SUM = [sum(lep[j] for lep in LEP) for j in range(4)]
M = math.sqrt(SUM[0] ** 2 - SUM[1] ** 2 - SUM[2] ** 2 - SUM[3] ** 2)
assert round(M, 2) == 125.34 and abs(M - float(ROW["M"])) < 0.01
assert [round(x, 2) for x in SUM] == [141.85, -12.01, 15.87, -63.36]
assert [ROW[f"PID{i}"] for i in range(1, 5)] == ["13", "13", "-13", "-13"]

ALT = ("Four arrows from the origin of a plane with axes px and py, from -40 to 30 GeV, numbered 1 to 4. Arrow 1 "
       "points down and to the left, to about (-21, -34). Arrow 2 points up and a little left, to about (-9, 26). "
       "Arrow 3 points right and a little up, to about (19, 9). Arrow 4 points straight up, to about (0, 15). A "
       "fifth arrow in another colour, their sum, points up and to the left, to about (-12, 16).")


@figure("f6-01-four-momenta", size=(3.0, 2.6), aspect="equal", alt=ALT)
def fourmom(c):
    k = 0.045   # cm per GeV
    f = ph.Frame(c, (-30, 25), (-40, 30), box=(-30 * k, -40 * k, 25 * k, 30 * k))
    f.axes("p_x", "p_y", "GeV", "GeV", xticks=[-20, 0, 20], yticks=[-40, -20, 0, 20], grid=False, over=0.1)
    c.point(f(0, 0), r=1.2)
    where = ("below left", "right", "right", "above right")
    for i, (e, px, py, pz) in enumerate(LEP):
        c.arrow(f(0, 0), f(px, py), color="ink", width=style.VECTOR)
        c.label(f(px, py), str(i + 1), pos=where[i])
    c.arrow(f(0, 0), f(SUM[1], SUM[2]), color="accent", width=style.VECTOR)
    c.text(f(SUM[1], SUM[2]), "sum", pos="left", color="accent")
