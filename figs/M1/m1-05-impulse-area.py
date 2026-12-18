"""M1, Chapter 5, fig:impulse-area. The sampled force record of a kick and the impulse as the area under it."""

from phb.figlib import WIDE, figure, tint

from _m1_05 import KICK_F, KICK_JM, KICK_SF, KICK_SJ, KICK_T, Frame, kick_force, kick_record

ALT = ("Seventeen samples of the force of a foot on a ball, one every 0.5 ms over 8 ms, each with an error bar "
       "of 60 N. The force rises to about 2.1 kN and falls back to zero. Trapezoids under the samples are shaded; "
       "their total area is the impulse, 10.8 N s. A dashed line marks the average force, 1.34 kN.")


@figure("m1-05-impulse-area", size=(WIDE, 2.5), alt=ALT)
def impulse_area(c):
    rec = kick_record()
    assert len(rec) == 17
    f = Frame(c, (0, 9), (0, 2.4), (0.6, 0.3, 8.4, 4.6))
    f.axes(xlabel="t\\,(\\mathrm{ms})", ylabel="F\\,(\\mathrm{kN})", xticks=list(range(0, 10)),
           yticks=[0, 0.5, 1.0, 1.5, 2.0], grid=True)
    ms = [(t * 1000, F / 1000) for t, F in rec]
    for a, b in zip(ms, ms[1:]):
        c.path([f(a[0], 0), f(*a), f(*b), f(b[0], 0)], color="accent", width=0.3, closed=True,
               fill=tint("accent", 0.82))
    c.path(f.fn(lambda t: kick_force(t / 1000) / 1000, 0, KICK_T * 1000), color="muted", dash="dashed",
           width=0.4)
    for t, F in ms:
        if 0 < t < KICK_T * 1000:
            f.errbar(t, F, KICK_SF / 1000, color="ink")
        c.point(f(t, F), color="accent", r=1.8)
    c.path([f(0, KICK_F / 1000), f(8, KICK_F / 1000)], color="ink", dash="dashed")
    c.label(f(8, KICK_F / 1000), "F_\\mathrm{avg}", pos="right")
    c.label(f(4, 0.55), "J = " + f"{KICK_JM:.1f}" + "\\pm" + f"{KICK_SJ:.1f}" + "\\,\\mathrm{N\\,s}",
            pos="center")
