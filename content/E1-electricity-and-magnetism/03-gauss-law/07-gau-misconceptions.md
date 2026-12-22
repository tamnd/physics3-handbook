---
title: Misconceptions
---

Five [wrong ideas]{.idx key="misconceptions!about Gauss's law"} about Gauss's law are common. Each one below comes with the evidence against it.

::: misconception mis:gau-only-symmetric (Gauss's law holds only for symmetric charges)
Gauss's law holds for every closed surface and every set of charges at rest (@sec:gau-law). The proof with the solid angle uses no symmetry. Symmetry is needed only for the step from the flux to the field. One number, the flux, gives the field only when the symmetry fixes its direction and the surfaces on which its size is constant (@sec:gau-symmetry). Without symmetry the law still gives the charge on a conductor, the charge on the wall of a hole, and the [differential form]{.idx key="Gauss's law!differential form"} @eq:gau-differential.
:::

::: misconception mis:gau-zero-flux (Zero flux through a surface means zero field on it)
Zero flux means that as much field goes out as comes in. @fig:gau-mis-dipole-flux shows a dipole in a Gaussian sphere. The enclosed charge is zero, so the flux is zero, but the field is not zero at any point of the sphere. It points out on one half and in on the other half. The flux of a uniform field through a closed surface is zero too (@ex:gau-cube-field in @sec:gau-flux). Only when symmetry makes the field normal to the surface and of the same size at every point of it does zero flux give zero field.
:::

::: figure fig:gau-mis-dipole-flux {fig=e1-03-mis-dipole-flux width=1}
(a) A dipole, $+q$ and $-q$, in a Gaussian sphere $S$, cut through its centre, with the computed field lines. Every line that leaves the sphere comes back in, so the flux is zero. (b) The normal part of the field on the sphere against the angle $\theta$ from the axis. It is positive on the half near $+q$ and negative on the other half, and it is not zero anywhere except on the circle at $90°$. Added over the sphere, it gives zero.
:::

::: misconception mis:gau-outside-charges (Charges outside the surface do not change the field on it)
Charges outside do not change the flux, but they do change the field. The field in Gauss's law is the total field of all the charges, inside and outside. A charge outside adds field that goes in on one side of the surface and out on the other side, with zero net flux (@fig:gau-charge-outside and @sec:gau-law). This is why we need symmetry to find the field: a charge outside can break the symmetry and change the field everywhere on the surface, while the flux stays the same.
:::

::: misconception mis:gau-conductor-empty (The field in a conductor is zero because the charges are gone)
The metal is full of charges: the electrons and the nuclei of its atoms. The field in it is zero because their fields and the fields of all other charges add to zero, not because there are no charges (@sec:gau-conductors). In @fig:gau-conductor-sphere, the field from outside is still there in the metal. What cancels it is the field of the charges on the surface.
:::

::: misconception mis:gau-surface-real (The Gaussian surface must be a real object)
A Gaussian surface is a surface in our mind. It can pass through empty space, through metal or through the charge itself, as the sphere inside the ball of @fig:gau-ball-enclosed does. Nothing about the charges changes when we choose it. We choose it so that the integral is easy to compute (@sec:gau-symmetry).
:::
