"""M2, Chapter 3, fig:rsn-regions. The three regions of the response, by the size of each force.

For Q = 5, the amplitudes of the four forces on the block in the steady state, in units of F0: the drive F0, the
spring force kA, the drag b omega A = (u/Q) kA and the inertia m omega^2 A = u^2 kA, with A from @eq:rsn-amplitude.
(a) omega = 0.5 omega0: A = 1.322 F0/k; the spring force nearly balances the drive. (b) omega = omega0: A = 5 F0/k;
the spring force and the inertia, each 5 F0, cancel, and the drag balances the drive. (c) omega = 2 omega0: A = 0.330
F0/k; the inertia nearly balances the drive.
"""

from _m2_03 import amp

from phb.figlib import FULL, figure, style

Q = 5.0
CASES = (0.5, 1.0, 2.0)
NAMES = ("drive", "spring", "drag", "inertia")
COLS = ("ink", "series1", "series3", "series2")


def forces(u: float) -> tuple[float, float, float, float]:
    a = float(amp(u, Q))
    return 1.0, a, u / Q * a, u * u * a


assert [round(x, 3) for x in forces(0.5)] == [1.0, 1.322, 0.132, 0.330]
assert [round(x, 3) for x in forces(1.0)] == [1.0, 5.0, 1.0, 5.0]

ALT = ("Three bar charts of the sizes of the four forces on the block, in units of the drive, for Q equal to 5. At "
       "half the natural frequency the spring force is 1.32 and the drag and the inertia are small: the spring "
       "balances the drive. At the natural frequency the spring force and the inertia are both 5 and cancel, and "
       "the drag is 1, equal to the drive. At twice the natural frequency the inertia is 1.32 and the others are "
       "small: the inertia balances the drive.")


@figure("m2-03-regions", size=(FULL, 2.5), panels=3, share=True, alt=ALT)
def regions(*cs):
    titles = ("stiffness", "resonance", "mass")
    for c, u, title in zip(cs, CASES, titles, strict=True):
        vals = forces(u)
        s = 0.42                                       # drawing units per F0
        for i, (v, col, name) in enumerate(zip(vals, COLS, NAMES, strict=True)):
            x = 0.55 * i
            c.region([(x, 0), (x + 0.4, 0), (x + 0.4, v * s), (x, v * s)], color=col, k=0.6, edge=col)
            c.label((x + 0.2, v * s), f"{v:.2f}", pos="above", size="footnotesize", color=col)
            c.text((x + 0.2, -0.05 - 0.24 * (i % 2)), name, pos="below", size="footnotesize")  # staggered
        c.segment((-0.1, 0), (2.1, 0), color="ink", width=style.AXIS)
        c.text((1.0, 2.55), title, pos="center")
        c.view(-0.15, 2.15, -0.7, 2.7)
        c.caption = rf"$\omega = {u}\,\omega_0$"
