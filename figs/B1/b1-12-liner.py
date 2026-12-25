"""B1, Chapter 12, fig:saf-liner, Section 3 (helmets). The force on a head of 4.7 kg that hits a flat road at
5.42 m/s, against the crush of the liner. Both liners take the 69.0 J of the head (the shaded areas) and peak at
250 g, F = 4.7 kg x 2452 m/s^2 = 11.5 kN. (a) A liner of constant force crushes s = v^2 / (2 a) = 6.0 mm. (b) A liner
whose force grows in step with the crush, as on a round head, needs twice as much, 12.0 mm."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_12 import G, HEAD, V_DROP

KE = 0.5 * HEAD * V_DROP ** 2
F = HEAD * 250 * G
S1 = KE / F * 1000
S2 = 2 * S1
assert round(KE, 1) == 69.0 and round(F / 1000, 1) == 11.5 and round(S1, 1) == 6.0 and round(S2, 1) == 12.0

ALT = ("Two graphs of the force in kilonewtons, 0 to 14, against the crush in millimetres, 0 to 14. A dashed "
       "horizontal line at 11.5 kN crosses both. Left, constant force: the force jumps to 11.5 kN and stays there "
       "up to 6 mm, where it drops to zero; the rectangle under it is shaded. Right, the force grows in step with "
       "the crush: a straight line from the origin to 11.5 kN at 12 mm, then drops to zero; the triangle under it "
       "is shaded.")


def panel(c, pts, caption):
    ph.plot_frame(c, 0, 14, 0, 14, x="s", y="F", xunit="mm", yunit="kN", xticks=[0, 3, 6, 9, 12],
                  yticks=[0, 5, 10], grid=False)
    c.segment((0, F / 1000), (14, F / 1000), color="muted", width=0.5, dash="dashed")
    c.region(pts, color="accent", k=0.7)
    c.path(pts, color="accent", width=1.2)
    c.caption = caption


@figure("b1-12-liner", size=(4.25, 2.1), panels=2, cols=2, share=False, aspect="auto", alt=ALT)
def liner(a, b):
    f = F / 1000
    panel(a, [(0, 0), (0, f), (S1, f), (S1, 0)], "constant force")
    a.label((3.0, f), r"11.5\ \mathrm{kN}", pos="above", halo=True)
    panel(b, [(0, 0), (S2, f), (S2, 0)], "force in step with crush")
