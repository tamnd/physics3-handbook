"""M1, Chapter 6, fig:crash-energy. (a) The free-body diagram of the car in NHTSA test 10146 during the crash: the
force F of the barrier, the weight F_g and the normal force F_N of the floor. (b) The force of the barrier F = -M a
(M = 1719 kg, mean acceleration of fig:crash-pulse) against the distance x that the cabin moves; the area under the
curve up to x_max = 0.74 m is shaded and equals 1/2 M v0^2 = 216 kJ to 0.1 percent. After x_max the car moves back
and the curve returns to the left."""

from _m1_06 import CRASH_MASS, CRASH_V0, Frame, box, crash, force, ground, integrate, wall

from phb.figlib import FULL, figure, style

T, A = crash()
N = len(T)
I0 = min(range(N), key=lambda i: abs(T[i]))
T1 = T[I0:]
MEAN = [sum(a[i] for a in A) / 4 for i in range(N)][I0:]
V = integrate(T1, MEAN, CRASH_V0)
X = integrate(T1, V, 0.0)
F = [-CRASH_MASS * a / 1000 for a in MEAN]  # kN
IM = max(range(len(X)), key=lambda i: X[i])
W = sum(0.5 * (F[i] + F[i - 1]) * (X[i] - X[i - 1]) for i in range(1, IM + 1))  # kJ
K0 = 0.5 * CRASH_MASS * CRASH_V0 ** 2 / 1000
assert abs(K0 - 216.2) < 0.1 and abs(W / K0 - 1) < 1e-3
WBACK = -sum(0.5 * (F[i] + F[i - 1]) * (X[i] - X[i - 1]) for i in range(IM + 1, len(X)))
assert 0.0 < WBACK / K0 < 0.05

ALT = ("(a) The side view of a car against a hatched rigid wall on its right. Arrows: the force F of the barrier "
       "points left from the front of the car, the weight points down from the centre and the normal forces of the "
       "floor point up at the front and the rear. (b) A graph of the force of the barrier in kilonewtons against the distance in metres. The "
       "ragged curve rises from zero to peaks of about 700 kN and falls to zero at 0.74 m. The "
       "area under it, 216 kJ, is shaded. A short part of the curve near zero force returns to the left as the car "
       "moves back.")


@figure("m1-06-crash-energy", size=(FULL, 2.4), alt=ALT)
def energy(c):
    ground(c, -0.2, 3.2, 0.0)
    wall(c, 3.2, 0.0, 1.8, side="right")
    ctr = box(c, 1.9, 0.0, 2.6, 0.8, label=None)
    force(c, (3.2, 0.6), (-0.65, 0.0), r"\mathbf{F}", pos="above")
    force(c, ctr, (0, -1.0), r"\mathbf{F}_g", pos="right")
    for x in (0.9, 2.3):
        force(c, (x, 0.0), (0, 0.65))
    c.label((0.9, 0.65), r"\mathbf{F}_N", pos="above", color="accent")
    c.arrow((0.4, 1.4), (1.2, 1.4), color="muted", width=style.VECTOR, label=r"\mathbf{v}", pos="right")
    c.text((-0.2, 3.6), "(a)", pos="right")
    f = Frame(c, (0, 1.0), (-100, 800), (4.6, 0, 9.4, 3.3))
    f.axes(xlabel=r"x\ (\mathrm{m})", ylabel=r"F\ (\mathrm{kN})", xticks=(0.2, 0.4, 0.6, 0.8, 1.0),
           yticks=(200, 400, 600, 800), xat=0, yat=0, over=0.35)
    c.region([f(0, 0)] + f.pts(X[:IM + 1], F[:IM + 1]) + [f(X[IM], 0)], color="accent", k=0.7)
    c.curve(f.pts(X, F), color="accent", width=style.VECTOR)
    c.label(f(0.45, 200), r"216\ \mathrm{kJ}", pos="center")
    c.label(f(X[IM], 0), r"x_\text{max}", pos="above right", gap=2)
    c.text((3.7, 3.6), "(b)", pos="right")
