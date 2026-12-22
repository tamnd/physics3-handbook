---
title: Misconceptions
---

Six wrong ideas about the integral theorems are common, also among students who can use them. Each one below comes with the evidence against it.

::: misconception mis:ith-shape (The flux through a closed surface depends on its shape)
By Gauss's law the flux of the electric field out of a closed surface is the charge inside divided by $\varepsilon_0$, whatever the shape (@sec:ith-gauss-law). In @fig:ith-misc-shapes a charge of \qty{1.0}{nC} sits inside a sphere, a cube and a flat box, and the flux out of each is \qty{112.9}{V.m}. The shape changes only how the flux is shared out. The faces of the cube carry from 9.7 to \qty{35.3}{V.m}, and the two large faces of the flat box carry 91 percent of the total.
:::

::: figure fig:ith-misc-shapes {fig=f3-08-misc-shapes width=1}
A charge $q = \qty{1.0}{nC}$ (dot) inside three closed surfaces, cut through the charge. (a) A sphere of radius \qty{5}{cm} about the charge. (b) A cube of side \qty{10}{cm} with the charge at $(3, 2, -1)$ cm from its centre. Its faces $+x$ to $-z$ let out 35.3, 9.7, 25.3, 10.9, 12.6 and \qty{19.1}{V.m}. (c) A flat box of \qty{20}{cm} by \qty{20}{cm} by \qty{2}{cm} with the charge at its centre; each large face lets out \qty{51.4}{V.m} and each narrow face \qty{2.5}{V.m}. The flux out of each surface is $q/\varepsilon_0 = \qty{112.9}{V.m}$ (accent).
:::

::: misconception mis:ith-charge-outside (A charge outside a closed surface makes no field on it)
A charge outside makes zero flux out of the surface, not zero field on it (@sec:ith-gauss-law). Put a charge of \qty{1.0}{nC} on the axis of a cube of side \qty{10}{cm}, \qty{5}{cm} from its near face. The field is \qty{3595}{V/m} at the centre of the near face and \qty{399}{V/m} at the centre of the far face. The near face takes in \qty{18.8}{V.m}, the far face lets out \qty{3.6}{V.m} and each side face \qty{3.8}{V.m}: the six add up to zero, as the cones of @fig:ith-charge-outside show. In the same way the field of the Earth crosses each face of a box, but adds nothing to its net flux (@exr:ith-lab-earth).
:::

::: misconception mis:ith-only-spheres (The divergence theorem holds only for spheres)
The theorem of @sec:ith-gauss-theorem is built from small boxes, and it holds for each bounded region whose closed surface is smooth in pieces, for a field with continuous first derivatives in the region and on its surface. @ex:ith-cube checks it on a cube, with $5/2$ both from the six faces and from the divergence, and @ex:ith-can-volume uses it on a can. Spheres are common in examples because the field of a point charge has one size on a sphere about it, so the flux is that size times the area. That is a shortcut of symmetry, not a limit of the theorem. The cardboard box of @lab:ith-magnet-box has no symmetry, and its net flux is zero too.
:::

::: misconception mis:ith-flat (Stokes' theorem needs a flat surface)
Stokes' theorem holds for each surface with two sides that has the loop as its edge, for a field that is smooth on the whole surface (@sec:ith-stokes-theorem). In @ex:ith-turntable the flux of the curl through the flat disc and through a bowl on the rim is the same, \qty{0.4935}{m^2/s}. In @fig:ith-bowl-disc the bowl stretches into a long sock with the same flux. Green's theorem is only the flat case. A loop of wire bent out of a plane has one flux of $\mathbf{B}$ through each surface with the wire as its edge, and Faraday's law uses it. The theorem needs two sides, not flatness: a Möbius strip fails, and a bowl does not.
:::

::: misconception mis:ith-zero-somewhere (A magnetic field with zero divergence must be zero somewhere)
Zero divergence means that no field lines start or end at a point, not that the field is small (@sec:ith-no-monopoles). A uniform field has zero divergence and is zero nowhere. The size of the field of the Earth at the ground runs from about 22 to \qty{67}{\mu T} in the World Magnetic Model (@sec:ith-no-monopoles), nowhere zero, yet its divergence is zero at each point. In @lab:ith-magnet-box the face $-z$ takes in \qty{1.27}{\mu Wb}. What is zero is the sum over a closed surface: as much flux leaves the region as enters it.
:::

::: misconception mis:ith-no-hole (A field with no curl at each point of a region always has a potential in it)
Zero curl is enough for a potential in a region where each loop bounds a surface inside the region (@sec:ith-stokes-theorem); in a region with a hole it may not be. Outside a long wire the field $\mathbf{B} = \mu_0 I\,\hat{\boldsymbol{\varphi}}/(2\pi s)$ has zero curl, but the region has a hole along the wire (@sec:ith-faraday-ampere). Try $U = -\mu_0 I\varphi/(2\pi)$, which gives $\mathbf{B} = -\nabla U$. Once round the wire, $U$ falls by $\mu_0 I$, \qty{1.26e-5}{T.m} for a current of \qty{10}{A}, so it has two values at the point where you started (@fig:ith-misc-hole). In a region without the hole, as a box beside the wire, $U$ is a good potential. The field of @exr:ith-vortex has the same hole at the origin.
:::

::: figure fig:ith-misc-hole {fig=f3-08-misc-hole width=1}
The field of a long wire, seen along the wire, with the current $I$ out of the page; the field lines are circles about the wire. (a) The contour lines of $U = -\mu_0 I\varphi/(2\pi)$ are rays from the wire, drawn every 45°, so that $U$ falls by $\mu_0 I/8$ from one ray to the next, counterclockwise. A loop round the wire (accent) crosses all eight rays, and back at its start $U$ has fallen by $\mu_0 I$. (b) A loop beside the wire crosses each ray that it meets twice, once each way, and $U$ comes back to its value.
:::
