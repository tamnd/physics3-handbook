"""B1, Chapter 4, fig:bdy-exr-pv-loop, exr:bdy-heart-exercise. A model loop of the left heart of an athlete in hard
exercise, with straight sides through the corners (60 mL, 8 mmHg), (150 mL, 12 mmHg), (150 mL, 90 mmHg),
(120 mL, 150 mmHg) and (60 mL, 120 mmHg). All values are model values. The area is 10 800 mmHg mL = 1.44 J."""

from phb.figlib import figure
from phb.figlib import physics as ph

LOOP = [(60, 8), (150, 12), (150, 90), (120, 150), (60, 120)]
AREA = abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(LOOP, LOOP[1:] + LOOP[:1]))) / 2
assert AREA == 10800 and round(AREA * 133.322e-6, 2) == 1.44

ALT = ("A graph of the pressure in the left heart in millimetres of mercury, from 0 to 160, against its volume in "
       "millilitres, from 40 to 160. A closed loop with straight sides joins five dots: 60 millilitres at 8, 150 "
       "millilitres at 12, 150 millilitres at 90, 120 millilitres at 150 and 60 millilitres at 120 millimetres of "
       "mercury, and back to the first dot. The inside is shaded.")


@figure("b1-04-exr-pv-loop", size=(4.0, 2.6), aspect="auto", alt=ALT)
def pv_loop(c):
    ph.plot_frame(c, 40, 165, 0, 165, x="V", xunit="mL", y="p", yunit="mmHg",
                  xticks=[60, 90, 120, 150], yticks=[0, 40, 80, 120, 160])
    c.region(LOOP, color="accent", k=0.85)
    c.path(LOOP, color="accent", width=1.2, closed=True)
    for p in LOOP:
        c.point(p, color="ink", r=1.8)
