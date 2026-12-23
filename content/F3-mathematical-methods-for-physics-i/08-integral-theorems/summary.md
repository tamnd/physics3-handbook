---
title: Summary
---

- The flux out of a small box is the divergence times its volume, and boxes that share a face cancel the flux through it. So the flux out of a closed surface $S$ is the integral of $\nabla\cdot\mathbf{F}$ over the region $V$ inside: the divergence theorem. It needs a bounded region, a closed surface smooth in pieces with the outward normal, and a field with continuous first derivatives on the region and its surface.
- With $\mathbf{F} = \mathbf{r}$ the divergence is 3, so a volume is a third of the flux of $\mathbf{r}$ out of its surface.
- The field $\mathbf{r}/r^3$ has zero divergence away from the origin but a flux of $4\pi$ out of any closed surface about it. The theorem does not apply there, because the field is not defined at the origin.
- The flux of the field of a point charge through a patch is $q/(4\pi\varepsilon_0)$ times its solid angle, and a closed surface about the charge covers the solid angle $4\pi$. This gives Gauss's law, $\oint_S \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = Q_\text{enc}/\varepsilon_0$. Where the field is smooth, the divergence theorem turns it into $\nabla\cdot\mathbf{E} = \rho_q/\varepsilon_0$.
- Gravity follows the same law with $-4\pi G$ in place of $1/\varepsilon_0$: $\oint_S \mathbf{g}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = -4\pi G M_\text{enc}$. A uniform Earth has \qty{9.820}{m/s^2} at the surface.
- Mass in a region changes only by what flows through its surface. The divergence theorem turns this into the equation of continuity, $\partial\rho/\partial t + \nabla\cdot(\rho\mathbf{v}) = 0$, and the same holds for charge with $\rho_q$ and $\mathbf{J}$. In a steady flow $\dot{m} = \rho v A$ is the same at each cut of a pipe.
- The circulation around a small loop is the curl times its area, and loops that share an edge cancel the circulation along it. In the plane this gives Green's theorem: an area is half the circulation of $x\,\mathrm{d}y - y\,\mathrm{d}x$ around its edge, run counterclockwise, as in a planimeter.
- Stokes' theorem: the circulation around a closed curve $C$ is the flux of the curl through any oriented surface $S$ with $C$ as its edge. The field must have continuous first derivatives on $S$ and $C$, and the normal and the direction along $C$ follow the right-hand rule. Two surfaces with the same edge have the same flux of the curl, because a curl has zero divergence.
- Faraday's law, and Ampère's law for steady currents, each have an integral form around a loop and a differential form at a point, and Stokes' theorem turns each into the other. The field $(-y, x)/(x^2 + y^2)$ has zero curl away from the axis but the circulation $2\pi$ around it, because every surface that the loop bounds is cut by the axis.
- The magnetic field has zero flux out of any closed surface, and $\nabla\cdot\mathbf{B} = 0$. On the sphere of the World Magnetic Model of 2025, \qty{7.8555e9}{Wb} comes out of some cells, and the same flux goes in through the others.
- In @lab:ith-magnet-box a phone reads the field of a magnet in a box on 150 points of its faces (simulated readings). The net flux is \qty{-0.013(61)}{\mu Wb}, zero within its uncertainty, while the bottom face has \qty{-1.273(36)}{\mu Wb}. The place of the sensor, not its noise, limits the result.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\oint_S$ | an integral over a closed surface $S$ | @sec:ith-gauss-theorem |
| $\hat{\mathbf{n}}$ | the unit normal of a surface, outward on a closed surface | @sec:ith-gauss-theorem |
| $\mathrm{d}A$ | a small patch of a surface, or its area | @sec:ith-gauss-theorem |
| $\mathrm{d}\Omega$ | a small solid angle | @sec:ith-gauss-law |
| $Q_\text{enc}$ | the charge inside a closed surface | @sec:ith-gauss-law |
| $\varepsilon_0$ | the vacuum permittivity | @sec:ith-gauss-law |
| $\rho_q$ | the charge density, charge per unit volume | @sec:ith-gauss-law |
| $\nabla\cdot\mathbf{E}$ | the divergence of the electric field | @sec:ith-gauss-law |
| $\mathbf{g}$ | the field of gravity | @sec:ith-gauss-law |
| $M_\text{enc}$ | the mass inside a closed surface | @sec:ith-gauss-law |
| $\rho$ | the density, mass per unit volume | @sec:ith-gauss-law |
| $\mathbf{J}$ | the current density | @sec:ith-continuity |
| $\dot{m}$ | the mass per unit time through a cut of a pipe | @sec:ith-continuity |
| $\oint_C$ | an integral around a closed curve $C$ | @sec:ith-stokes-theorem |
| $\Gamma$ | the circulation round a closed curve | @sec:ith-stokes-theorem |
| $\mu_0$ | the magnetic constant | @sec:ith-faraday-ampere |
| $I_\text{enc}$ | the current through a closed curve | @sec:ith-faraday-ampere |
| $\mathbf{B}$ | the magnetic field | @sec:ith-faraday-ampere |
