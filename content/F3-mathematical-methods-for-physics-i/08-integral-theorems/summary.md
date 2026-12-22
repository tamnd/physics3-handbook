---
title: Summary
---

- The flux of a field out of a small box is its divergence times the volume of the box. Boxes that share a face cancel the flux through it. So the flux out of a closed surface $S$ is the integral of $\nabla\cdot\mathbf{F}$ over the region $V$ inside: the divergence theorem. It needs a bounded region, a closed surface smooth in pieces with the outward normal, and a field with continuous first derivatives on the region and its surface. On the unit cube the field $x^2\,\hat{\mathbf{x}} + xy\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$ gives $\tfrac52$ both ways.
- With $\mathbf{F} = \mathbf{r}$ the divergence is 3, so a volume is a third of the flux of $\mathbf{r}$ out of its surface. A drinks can of radius \qty{3.3}{cm} and height \qty{12.2}{cm} has the volume \qty{4.174e-4}{m^3} this way, the same as $\pi a^2 h$.
- The field $\mathbf{r}/r^3$ has zero divergence away from the origin and a flux of $4\pi$ out of any closed surface about it. The theorem does not apply there, because the field is not defined at the origin. A surface that leaves the origin outside has zero flux.
- The flux of the field of a point charge through a patch is $q/(4\pi\varepsilon_0)$ times the solid angle of the patch. Any closed surface about the charge sees the solid angle $4\pi$, which gives Gauss's law, $\oint_S \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = Q_\text{enc}/\varepsilon_0$. The divergence theorem turns it into $\nabla\cdot\mathbf{E} = \rho_q/\varepsilon_0$ where the field is smooth. A ball of radius \qty{0.10}{m} with \qty{5.0}{nC} spread evenly has \qty{4494}{N/C} at its surface and half of it at half the radius.
- Gravity follows the same law with $-4\pi G$ in place of $1/\varepsilon_0$: $\oint_S \mathbf{g}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = -4\pi G M_\text{enc}$. A uniform Earth would have \qty{9.820}{m/s^2} at the surface and half of it halfway to the centre. PREM puts \qty{1.940e24}{kg} inside the core, which gives \qty{10.69}{m/s^2} at the top of the core, twice the uniform value there.
- Mass in a region changes only by what flows through its surface. The divergence theorem turns this into the equation of continuity, $\partial\rho/\partial t + \nabla\cdot(\rho\mathbf{v}) = 0$, and the same holds for charge with $\rho_q$ and $\mathbf{J}$. In a steady flow, $\dot{m} = \rho v A$ is the same at each cut of a pipe: \qty{0.1414}{kg/s} of air reaches \qty{129.6}{m/s} in a throat of \qty{3.5}{cm}. At a junction of wires the currents in add up to the currents out.
- The circulation of a field around a small loop is its curl times the area, and loops that share an edge cancel the circulation along it. In the plane this gives Green's theorem. An area is half the circulation of $x\,\mathrm{d}y - y\,\mathrm{d}x$ around its edge, run counterclockwise, which is how a planimeter works.
- Stokes' theorem says that the circulation around a closed curve $C$ is the flux of the curl through any oriented surface $S$ with $C$ as its edge. The field must have continuous first derivatives on $S$ and $C$. The normal and the direction along $C$ follow the right-hand rule. Two surfaces with the same edge have the same flux of the curl, because a curl has zero divergence. A turntable of radius \qty{0.15}{m} at 33⅓ turns per minute has the circulation \qty{0.4935}{m^2/s} at its rim.
- Faraday's law, and Ampère's law for steady currents, each have an integral form, around a loop, and a differential form, at a point, and Stokes' theorem turns each into the other. A field that grows at \qty{0.50}{T/s} inside a long coil drives \qty{0.010}{V/m} at \qty{4.0}{cm} from its axis. A wire with \qty{10}{A} has \qty{4.00e-5}{T} at \qty{5.0}{cm}, however the current is spread inside it, if the spread has the symmetry of a cylinder. The field $(-y, x)/(x^2 + y^2)$ has zero curl away from the axis but the circulation $2\pi$ around it, because every surface that the loop bounds is cut by the axis.
- The magnetic field has zero flux out of any closed surface, and $\nabla\cdot\mathbf{B} = 0$. On the sphere of the World Magnetic Model of 2025, the field comes out of cells with the flux \qty{7.8555e9}{Wb}, most of them in the southern half. The same flux goes in through the others, and the net flux falls to zero as the grid gets finer.
- In @lab:ith-magnet-box a phone magnetometer reads the field of a magnet in a box on 150 points of its faces (simulated readings). The net flux is \qty{-0.013(61)}{\mu Wb}, zero within its uncertainty, while the bottom face by itself has \qty{-1.273(36)}{\mu Wb}. The place of the sensor, not its noise, limits the result. The box tests the integral form of the law, not the law at a point.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\oint_S$ | an integral over a closed surface $S$ | @sec:ith-gauss-theorem |
| $\hat{\mathbf{n}}$ | the unit normal of a surface, outward on a closed surface | @sec:ith-gauss-theorem |
| $\mathrm{d}A$ | a small patch of a surface, or its area | @sec:ith-gauss-theorem |
| $\mathrm{d}V$ | a volume element | @sec:ith-gauss-theorem |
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
| $\mathrm{d}\mathbf{r}$ | a small step along a curve | @sec:ith-stokes-theorem |
| $\nabla\times\mathbf{F}$ | the curl of a field | @sec:ith-stokes-theorem |
| $\Gamma$ | the circulation round a closed curve | @sec:ith-stokes-theorem |
| $\mu_0$ | the magnetic constant | @sec:ith-faraday-ampere |
| $I_\text{enc}$ | the current through a closed curve | @sec:ith-faraday-ampere |
| $\mathbf{B}$ | the magnetic field | @sec:ith-faraday-ampere |
