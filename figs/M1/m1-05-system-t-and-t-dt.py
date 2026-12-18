"""M1, Chapter 5, fig:system-t-and-t-dt. The fixed set of particles at t and at t + dt."""

from phb.figlib import FULL, figure, style, tint

ALT = ("Top, at time t: a body of mass m with velocity v, and a small mass dm with velocity w, both inside one "
       "dashed boundary. Bottom, at time t plus dt: the same particles form one body of mass m plus dm with velocity "
       "v plus dv, inside the same kind of boundary. An external force acts on the system.")


@figure("m1-05-system-t-and-t-dt", size=(FULL, 2.6), alt=ALT)
def system(c):
    # time t
    c.rounded_rect(0.2, 2.6, 6.6, 4.4, 0.3, color="muted", width=style.CTRL, dash="dashed")
    c.rounded_rect(1.0, 3.0, 3.4, 4.0, 0.15, color="series1", width=style.VECTOR, fill=tint("series1", 0.75))
    c.label((2.2, 3.5), "m", pos="center")
    c.arrow((3.6, 3.5), (4.6, 3.5), color="series1", label="\\mathbf{v}", pos="above")
    c.circle((5.5, 3.2), 0.18, color="series2", fill=tint("series2", 0.55))
    c.label((5.5, 3.2), "\\mathrm{d}m", pos="below", gap=6)
    c.arrow((5.5, 3.45), (6.2, 3.95), color="series2", label="\\mathbf{w}", pos="right")
    c.label((0.2, 4.4), "t", pos="above right")
    c.arrow((-1.2, 3.5), (0.0, 3.5), color="ink", width=1.2, label="\\mathbf{F}_\\text{ext}", pos="above", at=0.3)
    # time t + dt
    c.rounded_rect(0.2, 0.0, 6.6, 1.8, 0.3, color="muted", width=style.CTRL, dash="dashed")
    c.rounded_rect(1.0, 0.4, 3.6, 1.4, 0.15, color="series1", width=style.VECTOR, fill=tint("series1", 0.75))
    c.label((2.3, 0.9), "m + \\mathrm{d}m", pos="center")
    c.arrow((3.8, 0.9), (5.0, 0.9), color="series1", label="\\mathbf{v} + \\mathrm{d}\\mathbf{v}", pos="above")
    c.label((0.2, 1.8), "t + \\mathrm{d}t", pos="above right")
    c.arrow((-1.2, 0.9), (0.0, 0.9), color="ink", width=1.2, label="\\mathbf{F}_\\text{ext}", pos="above", at=0.3)
