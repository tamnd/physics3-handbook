---
title: Summary
---

- The electric flux through a surface adds up the normal part of the field over the surface: $\Phi_E = \int \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A$, and $EA\cos\theta$ for a flat patch in a uniform field. It counts the field lines that cross the surface, out minus in. Its unit is the newton square metre per coulomb.
- On a closed surface the normal points outward, so flux that leaves is positive and flux that enters is negative. A closed surface in a uniform field has zero flux.
- The flux of a point charge through each sphere round it is $q/\varepsilon_0$, whatever the radius, because the field falls as $1/r^2$ and the area grows as $r^2$. The solid angle carries the result to every closed surface, and a charge outside gives zero.
- Gauss's law: $\oint \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = q_\text{enc}/\varepsilon_0$ for every closed surface. Only the charge inside counts, but the field on the surface comes from all charges, inside and outside.
- Gauss's law holds because the exponent in Coulomb's law is 2. The null test of Williams, Faller and Hill finds no field inside a closed shell, and so shows that the exponent is 2 to within a few parts in $10^{16}$.
- With enough symmetry, a Gaussian surface turns the law into a formula for $E$. Sphere: $kQ/r^2$ outside a ball or shell, zero inside a shell, $kQr/R^3$ inside a uniform ball. Line: $\lambda/(2\pi\varepsilon_0 r)$. Plane: $\sigma/(2\varepsilon_0)$ on each side, with a jump of $\sigma/\varepsilon_0$ across the plane.
- Gravity obeys the same law, with $-4\pi G$ in place of $1/\varepsilon_0$. A dense core makes $g$ largest at the top of the core, about \qty{10.7}{m/s^2}, more than at the surface.
- The fair-weather field of about \qty{130}{V/m} shows that the Earth carries about \qty{6e5}{C} of negative charge, about \qty{1.2}{nC/m^2} on the ground. The Carnegie curve shows that this charge changes during the day, at the same universal time everywhere.
- Without spherical, cylindrical or planar symmetry, the law is still true but does not give $E$. Then add Coulomb fields.
- In a conductor in equilibrium the field is zero, so by Gauss's law its charge sits on its surface. Immediately outside, the field is normal to the surface and has the size $\sigma/\varepsilon_0$. The charge crowds where the surface curves most.
- An empty hole in a conductor has no field. A charge $q$ in a hole puts $-q$ on the wall of the hole and, on a neutral conductor, $+q$ on its outer surface, wherever $q$ is in the hole. A closed metal box is a Faraday cage; a cage of wires lets some field in through its gaps.
- Faraday's ice pail measures the charge of a body inside it without touching it. In a pail three times as high as its radius, the charge on the outside is 98 percent of the charge inside when the charge is one radius below the rim.
- The divergence of a field is its flux out of a small closed surface per volume. In Cartesian coordinates $\nabla\cdot\mathbf{E} = \partial E_x/\partial x + \partial E_y/\partial y + \partial E_z/\partial z$, and for a radial field $(1/r^2)\,\mathrm{d}(r^2 E_r)/\mathrm{d}r$.
- The divergence theorem: the flux out of a closed surface is the integral of the divergence over the volume inside. With it, Gauss's law becomes $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$ at each point. Field lines start and end only where there is charge.
- The field of a point charge has zero divergence everywhere except at the charge. It is the limit of a small uniform ball whose radius goes to zero.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\hat{\mathbf{n}}$ | the unit normal of a surface; outward on a closed surface | @sec:gau-flux |
| $\Phi_E$ | the electric flux through a surface | @sec:gau-flux |
| $\mathrm{d}A$ | a small patch of a surface, or its area | @sec:gau-flux |
| $\Omega$ | the solid angle | @sec:gau-law |
| $q_\text{enc}$ | the charge enclosed by a closed surface | @sec:gau-law |
| $\nabla\cdot\mathbf{E}$ | the divergence of the electric field | @sec:gau-divergence |
