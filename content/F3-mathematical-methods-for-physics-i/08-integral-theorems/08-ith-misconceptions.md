---
title: Misconceptions
---

Each of the six common wrong ideas below comes with the evidence against it.

::: misconception mis:ith-shape (The flux through a closed surface depends on its shape)
By Gauss's law the flux of the electric field out of a closed surface is the charge inside over $\varepsilon_0$, whatever the shape (@sec:ith-gauss-law). In @fig:ith-misc-shapes a charge of \qty{1.0}{nC} inside a sphere, a cube and a flat box gives \qty{112.9}{V.m} out of each. The shape changes only how the flux is shared out among the faces.
:::

::: figure fig:ith-misc-shapes {fig=f3-08-misc-shapes width=1}
A charge $q = \qty{1.0}{nC}$ (dot) inside three closed surfaces, cut through the charge. (a) A sphere of radius \qty{5}{cm} about the charge. (b) A cube of side \qty{10}{cm}, the charge at $(3, 2, -1)$ cm from its centre. Its faces $+x$ to $-z$ let out 35.3, 9.7, 25.3, 10.9, 12.6 and \qty{19.1}{V.m}. (c) A flat box of \qty{20}{cm} by \qty{20}{cm} by \qty{2}{cm} with the charge at its centre; each large face lets out \qty{51.4}{V.m} and each narrow face \qty{2.5}{V.m}. The flux out of each surface is $q/\varepsilon_0 = \qty{112.9}{V.m}$ (accent).
:::

::: misconception mis:ith-charge-outside (A charge outside a closed surface makes no field on it)
It makes zero flux out of the surface, but not zero field on it (@sec:ith-gauss-law). Put a charge of \qty{1.0}{nC} on the axis of a cube of side \qty{10}{cm}, \qty{5}{cm} from its near face: the field at the centre of that face is \qty{3595}{V/m}. The near face takes in \qty{18.8}{V.m}, the far face lets out \qty{3.6}{V.m} and each side face \qty{3.8}{V.m}: the six add up to zero (@fig:ith-charge-outside). The field of the Earth likewise adds nothing to the net flux of a box (@exr:ith-lab-earth).
:::

::: misconception mis:ith-only-spheres (The divergence theorem holds only for spheres)
The divergence theorem of @sec:ith-gauss-theorem holds for each bounded region whose closed surface is smooth in pieces, for a field with continuous first derivatives in the region and on its surface. @ex:ith-cube checks it on a cube. You meet spheres so often because the field of a point charge has the same size all over a sphere about it. That makes the integral short. The box of @lab:ith-magnet-box has no symmetry, and its net flux is zero too.
:::

::: misconception mis:ith-flat (Stokes' theorem needs a flat surface)
Stokes' theorem holds for each surface with two sides that has the loop as its edge, for a field smooth on the whole surface (@sec:ith-stokes-theorem). In @ex:ith-turntable the flat disc and a bowl on the rim have the same flux of the curl, \qty{0.4935}{m^2/s}; Green's theorem is only the flat case. A loop of wire bent out of a plane has one flux of $\mathbf{B}$ through each surface it bounds, and Faraday's law uses it. The theorem needs two sides, not flatness: a Möbius strip fails, a bowl does not.
:::

::: misconception mis:ith-zero-somewhere (A magnetic field with zero divergence must be zero somewhere)
Zero divergence means that no field lines start or end at a point, not that the field is small (@sec:ith-no-monopoles). A uniform field has zero divergence and is zero nowhere. The field of the Earth at the ground, about 22 to \qty{67}{\mu T} in the World Magnetic Model, is nowhere zero either. What is zero is the flux out of a closed surface. In @lab:ith-magnet-box the face $-z$ takes in \qty{1.27}{\mu Wb}, and the other five faces together let the same flux out.
:::

::: misconception mis:ith-no-hole (A field with no curl at each point of a region always has a potential in it)
Zero curl gives a potential in a region where each loop bounds a surface inside the region (@sec:ith-stokes-theorem), but not always in a region with a hole. Outside a long wire the field $\mathbf{B} = \mu_0 I\,\hat{\boldsymbol{\varphi}}/(2\pi s)$ has zero curl, and the region has a hole along the wire (@sec:ith-faraday-ampere). The function $U = -\mu_0 I\varphi/(2\pi)$ gives $\mathbf{B} = -\nabla U$. But once round the wire $U$ falls by $\mu_0 I$, \qty{1.26e-5}{T.m} for \qty{10}{A}, so it has two values at the start (@fig:ith-misc-hole). In a box beside the wire, without the hole, $U$ is a good potential; @exr:ith-vortex has the same hole.
:::

::: figure fig:ith-misc-hole {fig=f3-08-misc-hole width=1}
A long wire seen along its length, with the current $I$ out of the page; the field lines are circles about the wire. (a) The contour lines of $U = -\mu_0 I\varphi/(2\pi)$ are rays from the wire every 45°, so $U$ falls by $\mu_0 I/8$ from one ray to the next, counterclockwise. A loop round the wire (accent) crosses all eight rays, and back at its start $U$ has fallen by $\mu_0 I$. (b) A loop beside the wire crosses each ray it meets twice, once each way, and $U$ comes back.
:::
