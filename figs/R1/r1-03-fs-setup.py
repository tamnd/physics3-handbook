"""R1, Chapter 3, fig:tdl-fs-setup. The detector of Frisch and Smith [frisch1963], as a sketch.

(a) A layer of iron over a block of plastic scintillator, seen by a phototube. A muon comes down through the iron,
stops in the plastic, and decays; the electron leaves in another direction.
(b) The trace of one event: the flash of the stop at t = 0 and the flash of the decay 2.2 us later, on a sweep of
8 us. The time between them is drawn at the mean life at rest, as for a typical event.
"""

from phb.figlib import FULL, figure, style, tikz
from phb.figlib import physics as ph

T_DECAY = 2.2                     # us, the second flash of the sketch

ALT = ("Two panels side by side. The first is a sketch of the detector: a thick grey slab of iron lies over a "
       "block of plastic scintillator, and a phototube looks at the side of the block. A muon track comes down "
       "through the iron and ends at a dot inside the plastic, where the muon stops. From the dot a dashed track "
       "of the decay electron leaves to the side. The second shows the trace on an oscilloscope against the time "
       "from 0 to 8 microseconds: a sharp pulse at 0, labelled stop, and a second pulse at 2.2 microseconds, "
       "labelled decay.")


def pulse(f, t, h=1.0):
    """A narrow pulse of height h at the time t (us) on the frame f."""
    return [f(t - 0.12, 0.0), f(t, h), f(t + 0.18, 0.0)]


@figure("r1-03-fs-setup", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def fs_setup(a, b):
    # (a) the iron, the plastic and the phototube
    a.rounded_rect(0.0, 0.9, 2.0, 1.5, 0.02, color="ink", width=ph.PART, fill=tikz.tint("ink", 0.75))
    a.text((1.45, 1.2), "iron", pos="center")
    a.rounded_rect(0.2, 0.25, 1.8, 0.75, 0.02, color="ink", width=ph.PART, fill=tikz.tint("accent", 0.85))
    a.text((1.35, 0.38), "plastic", pos="center")
    a.rounded_rect(1.8, 0.35, 2.35, 0.65, 0.06, color="ink", width=ph.PART, fill="white")
    a.text((2.35, 0.5), "phototube", pos="right", gap=4)
    a.arrow((0.75, 1.95), (0.92, 0.58), color="accent", width=style.VECTOR)
    a.label((0.75, 1.95), r"\mu", pos="left", color="accent", gap=3)
    a.point((0.93, 0.55), color="accent", r=2.8)
    a.text((0.93, 0.55), "stop", pos="left", gap=6)
    a.arrow((0.95, 0.55), (1.5, 0.66), color="ink", width=style.VECTOR, dash="dashed")
    a.label((1.5, 0.66), r"e", pos="right", gap=3)
    a.caption = "the detector"
    # (b) the two flashes on the sweep
    f = ph.Frame(b, (0, 8), (0, 1.25), box=(0, 0, 2.4, 1.3))
    f.axes(r"t\;(\mu\mathrm{s})", "", xunit="", yticks=[], xticks=[0, 2, 4, 6, 8], grid=False)
    b.path(pulse(f, 0.12) + [f(T_DECAY - 0.12, 0.0)] + pulse(f, T_DECAY, 0.8)[1:] + [f(8.0, 0.0)], color="accent",
           width=style.CURVE)
    b.text(f(0.12, 1.0), "stop", pos="right", gap=4)
    b.text(f(T_DECAY, 0.8), "decay", pos="right", gap=4)
    b.caption = "the two flashes"
