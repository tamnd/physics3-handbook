---
title: D and the boundary conditions
---

E1 split the charge in a dielectric into the free charge, which we place and can measure, and the bound charge, which the field itself calls up. It defined the displacement $\mathbf{D} = \varepsilon_0\mathbf{E} + \mathbf{P}$, whose flux through a closed surface counts only the free charge (@eq:cap-gauss-d). This section writes that law at each point, finds what $\mathbf{D}$ and $\mathbf{E}$ do where two materials meet, and shows the cases in which $\mathbf{D}$ is not fixed by the free charge.

## Gauss's law for D

At each point the charge density is the sum $\rho = \rho_\mathrm{f} + \rho_\mathrm{b}$, and Gauss's law in differential form is $\varepsilon_0\nabla\cdot\mathbf{E} = \rho$ (@sec:gau-divergence). With $\rho_\mathrm{b} = -\nabla\cdot\mathbf{P}$ from @eq:fim-bound, the bound part moves to the left side:
$$ \nabla\cdot\mathbf{D} = \rho_\mathrm{f} , \qquad \mathbf{D} = \varepsilon_0\mathbf{E} + \mathbf{P} . $$ {#eq:fim-gauss-d}
The divergence theorem gives back the integral form of E1. The static field still has no curl, $\nabla\times\mathbf{E} = 0$, since the field of every charge, free or bound, is the gradient of a potential.

## The conditions at a surface

Where two materials meet, $\mathbf{P}$ jumps, and so do $\mathbf{E}$ and $\mathbf{D}$. Two small shapes that straddle the surface find how (@fig:fim-pillbox). Let $\hat{\mathbf{n}}$ be the normal from material 1 into material 2.

::: derivation der:fim-boundary (The conditions on D and E at a surface)
A flat pillbox with faces of area $A$ on either side of the surface, and a height that shrinks to zero, encloses the free surface charge $\sigma_\mathrm{f}A$. Its sides have no area left, so @eq:fim-gauss-d in integral form gives $(D_{2\perp} - D_{1\perp})A = \sigma_\mathrm{f}A$. A thin rectangular loop with sides of length $\ell$ parallel to the surface, one on each side, and ends that shrink to zero, encloses no area. Since $\oint\mathbf{E}\cdot\mathrm{d}\boldsymbol{\ell} = 0$, $(E_{2\parallel} - E_{1\parallel})\ell = 0$. So
$$ D_{2\perp} - D_{1\perp} = \sigma_\mathrm{f} , \qquad \mathbf{E}_{2\parallel} = \mathbf{E}_{1\parallel} . $$ {#eq:fim-boundary}
The part of $\mathbf{D}$ along the normal jumps by the free surface charge, and the part of $\mathbf{E}$ along the surface does not jump.
:::

The same pillbox with $\varepsilon_0\mathbf{E}$ counts all the charge, free and bound: $\varepsilon_0(E_{2\perp} - E_{1\perp}) = \sigma_\mathrm{f} + \sigma_\mathrm{b}$. The potential is continuous across the surface, since a finite field over a vanishing distance gives no step. These conditions fix the field in the two materials, together with the equations inside each one.

::: figure fig:fim-pillbox {fig=e4-03-pillbox width=1}
A surface between material 1 (below) and material 2 (above), with its normal $\hat{\mathbf{n}}$ pointing up. (a) A flat pillbox across the surface: the flux of $\mathbf{D}$ through its two faces counts the free charge on the patch it cuts, $\sigma_\mathrm{f}A$. (b) A thin loop across the surface: the work of $\mathbf{E}$ round it is zero, so the part of $\mathbf{E}$ along the surface is the same on both sides.
:::

## Field lines bend at a surface

Take two materials with no free charge on the surface between them, and with $\mathbf{D} = \varepsilon_0\varepsilon_\mathrm{r}\mathbf{E}$ in each, a rule that @sec:fim-linear treats in full. Let the field in material 1 make the angle $\theta_1$ with the normal, and in material 2 the angle $\theta_2$. Then $E_1\sin\theta_1 = E_2\sin\theta_2$ from the parallel parts, and $\varepsilon_1E_1\cos\theta_1 = \varepsilon_2E_2\cos\theta_2$ from the normal parts of $\mathbf{D}$, writing $\varepsilon_1$ and $\varepsilon_2$ for the two relative permittivities. Dividing one by the other,
$$ \frac{\tan\theta_2}{\tan\theta_1} = \frac{\varepsilon_2}{\varepsilon_1} . $$ {#eq:fim-refraction}
Lines of field that pass into a material of larger permittivity bend away from the normal, toward the surface (@fig:fim-refraction). A field that meets oil with $\varepsilon_\mathrm{r} = 3$ at $45°$ from the normal in the oil leaves into the air at $18.4°$. From water with $\varepsilon_\mathrm{r} = 78$ it leaves at $0.73°$, almost along the normal. Seen from outside, a body of large permittivity draws the lines in, and the field in the air near it stands almost at right angles to its surface, as at a conductor.

::: figure fig:fim-refraction {fig=e4-03-refraction width=1}
Field lines that cross a flat surface between air (above) and oil with $\varepsilon_\mathrm{r} = 3$ (below), with no free charge on the surface. In the oil the lines make $45°$ with the normal; in the air they make $18.4°$. The part of $\mathbf{E}$ along the surface (short arrows) is the same on both sides, and so is the part of $\mathbf{D}$ along the normal. The lines of $\mathbf{E}$ are farther apart in the oil, where the field is weaker.
:::

::: example ex:fim-charge-in-ball (A charge at the centre of a dielectric ball)
A charge $q$ sits at the centre of a ball of radius $a$ made of a material with $\varepsilon_\mathrm{r} = 3$, in vacuum. Find $\mathbf{D}$ and $\mathbf{E}$ everywhere, and the bound charges.

*Estimate.* The material turns its dipoles to face the charge, negative ends inward, so a negative bound charge gathers next to $q$ and hides part of it. The ball as a whole stays neutral, so an equal positive charge must sit on its surface.

*Solution.* The problem is symmetric about the centre, so $\mathbf{D}$ is radial and depends on $r$ only. Gauss's law for $\mathbf{D}$ on a sphere of radius $r$ then gives $D = q/(4\pi r^2)$ inside and outside. Inside, $E = D/(3\varepsilon_0) = q/(4\pi\cdot3\varepsilon_0r^2)$, and outside, $E = q/(4\pi\varepsilon_0r^2)$. The polarization is $P = D - \varepsilon_0E = \tfrac23\,q/(4\pi r^2)$ inside. Its divergence is zero away from the centre, so there is no bound charge in the volume of the ball. On the surface $\sigma_\mathrm{b} = P(a) = \tfrac23\,q/(4\pi a^2)$, a total of $\tfrac23 q$. At the centre the bound charge is $-\tfrac23 q$, which leaves $\tfrac13 q$ there.

*Check.* Seen from inside, the charge looks like $q/3$, which gives the field $q/(4\pi\cdot3\varepsilon_0r^2)$. Seen from outside, the total is $q - \tfrac23 q + \tfrac23 q = q$, and the field is that of $q$ in vacuum. $D_\perp$ is continuous at $r = a$, as it must be with no free charge there, and $E_\perp$ jumps by $\sigma_\mathrm{b}/\varepsilon_0$.
:::

## What D does not tell you

The law $\nabla\cdot\mathbf{D} = \rho_\mathrm{f}$ looks like Gauss's law for $\mathbf{E}$ in vacuum, and it is tempting to think that the free charge fixes $\mathbf{D}$ as the charge fixes $\mathbf{E}$. It does not. A field is fixed by its divergence and its curl together, and the curl of $\mathbf{D}$ is $\nabla\times\mathbf{P}$, which need not be zero.

The polarized sphere of @sec:fim-polarization has no free charge at all, and yet $\mathbf{D} = \tfrac23\mathbf{P}$ inside and $\varepsilon_0$ times a dipole field outside (@fig:fim-sphere). At its surface the tangential part of $\mathbf{P}$ jumps from a value to zero, and that jump is a curl of $\mathbf{P}$ concentrated on the surface. Another case is a dielectric rod half in and half out of a capacitor. The free charge on the plates is known, but $\mathbf{D}$ near the end of the rod depends on its shape.

The charge in the ball of @ex:fim-charge-in-ball was easy because the symmetry made $\mathbf{D}$ radial, and Gauss's law for $\mathbf{D}$ then fixed its size. The same holds for planes and for long cylinders when every surface of a material follows the symmetry. Move the charge off the centre of the ball and the symmetry is gone. Then $\mathbf{D}$ is not $q/4\pi r^2$ from the charge, and the problem needs the potential and the conditions at the surface, as in the next section.

::: check chk:fim-displacement
1. A surface between glass ($\varepsilon_\mathrm{r} = 6$) and air carries no free charge. In the glass the field is \qty{1000}{V/m} at $30°$ to the normal. Find the field in the air and its angle.
2. A metal plate carries the free charge \qty{2}{\micro C/m^2} and is covered by a layer of oil with $\varepsilon_\mathrm{r} = 3$. What are $D$, $E$ and $P$ in the oil?
3. A bar electret has a uniform $\mathbf{P}$ along its length and no free charge. Is $\mathbf{D}$ zero everywhere? Where do the lines of $\mathbf{D}$ go?
:::
