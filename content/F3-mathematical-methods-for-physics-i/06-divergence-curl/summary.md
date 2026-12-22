---
title: Summary
---

- The divergence of a vector field is its net flow out of a small box, per unit volume: $\nabla \cdot \mathbf{v} = \partial v_x/\partial x + \partial v_y/\partial y + \partial v_z/\partial z$. Each term tells you whether a component grows along its own axis. For a fluid it is the source density, and in a gas with no sources it is the rate at which each small volume grows: $\mathrm{d}\rho/\mathrm{d}t = -\rho\,\nabla \cdot \mathbf{v}$. A cloud with $\mathbf{v} = c\,\mathbf{r}$ and $c = \qty{0.50}{s^{-1}}$ has $\nabla \cdot \mathbf{v} = \qty{1.5}{s^{-1}}$; the air in a closed pump has \qty{-1.333}{s^{-1}}.
- A field whose arrows spread out and get shorter can have zero divergence. The flow of a sheet of water away from a jet, $v = Q/(2\pi h r)$, has no divergence except at the jet.
- The curl of a vector field is its circulation round a small loop, per unit area, with the direction of the loop by the rule of the right hand: $(\nabla \times \mathbf{v})_z = \partial v_y/\partial x - \partial v_x/\partial y$, and the other components by moving the letters round. It is the circulation density. A small paddle wheel turns at half the component of the curl along its axis. Near the bank of a river \qty{20}{m} wide that runs at \qty{1.5}{m/s} in the middle, the curl is \qty{0.30}{s^{-1}}, and a wheel turns once in \qty{41.9}{s}.
- Compare a new field with five simple ones. A uniform flow has no divergence and no curl. The source $c\,\mathbf{r}$ in a plane has the divergence $2c$. The vortex $\Gamma/(2\pi r)$ has neither, except on its axis. A rigid rotation $\boldsymbol{\Omega} \times \mathbf{r}$ has the curl $2\boldsymbol{\Omega}$, and the shear $ay\,\hat{\mathbf{x}}$ has the curl $-a$. Curved lines do not make a curl, and straight lines do not rule one out.
- The divergence and the curl show where a field of physics has its sources. The field of gravity has $\nabla \cdot \mathbf{g} = -4\pi G\rho$ and no curl; for a uniform Earth it gives \qty{-4.619e-6}{s^{-2}} and the mean density \qty{5508}{kg/m^3}. The field of a wire has $\nabla \times \mathbf{B} = \mu_0 \mathbf{J}$ inside it and zero curl outside; \qty{10}{A} in a wire of radius \qty{1.0}{mm} gives \qty{4.00}{T/m}. Every magnetic field has $\nabla \cdot \mathbf{B} = 0$, and the field of a magnet has no source at its poles.
- Two chains of derivatives give zero for every field with continuous second derivatives: $\nabla \times \nabla f = \mathbf{0}$ and $\nabla \cdot (\nabla \times \mathbf{A}) = 0$. A force with a curl cannot come from a potential. A force with no curl comes from one in a region where every loop can shrink to a point. The divergence of a gradient is the Laplacian $\nabla^2 f$, which compares a value with the mean of its neighbours: $\bar f - f \approx h^2\,\nabla^2 f/4$ in the plane. At the top of the round hill of Chapter 5 it is \qty{-3.000e-3}{m^{-1}}.
- On a grid, central differences of the four neighbours give the divergence and the curl. The error falls as the square of the step, and it is large when an eddy or a magnet spans only a few points. On the OSCAR map of the Gulf Stream of 2 July 2012, an eddy has the relative vorticity of about \qty{3.3e-5}{s^{-1}}, a Rossby number of 0.38, and turns once in 4.4 days. The divergence of the map is 32 times smaller than its curl.
- A phone maps the field of a magnet on a grid in two layers \qty{2.0}{cm} apart. In the simulated readings of the lab, the three terms of the divergence are up to \qty{29}{\mu T/cm} each. They cancel to at most 13 percent of the largest, \qty{-2.0(14)}{\mu T/cm} at $(12, 0)$, within the errors of the readings and of the grid. The error of the grid grows as $h^2$ and the error of the readings as $1/h$, so the best step balances the two.
- The curl of a flow in a plane has two parts, the bend of the lines and the change of the speed across them, $(\nabla \times \mathbf{v})_z = v/R - \partial v/\partial n$. Curved lines can have no curl, as in the vortex, and straight lines can have one, as in a shear. A field can have a divergence or a curl where it is zero.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\nabla \cdot \mathbf{v}$ | the divergence of $\mathbf{v}$ | @sec:dvc-sources |
| $\Delta V$ | the volume of a small box | @sec:dvc-sources |
| $Q$ | the volume of water per second from a jet | @sec:dvc-sources |
| $h$ | the depth of a sheet of water | @sec:dvc-sources |
| $\Gamma$ | the circulation round a loop | @sec:dvc-turning |
| $\nabla \times \mathbf{v}$ | the curl of $\mathbf{v}$ | @sec:dvc-turning |
| $\omega$ | the rate of turning of a paddle wheel | @sec:dvc-turning |
| $\boldsymbol{\Omega}$ | the angular velocity of a rigid rotation | @sec:dvc-examples |
| $a$ | the shear rate, or the radius of a core | @sec:dvc-examples |
| $\mathbf{J}$ | the current density | @sec:dvc-physics-fields |
| $\mathbf{m}$ | the magnetic moment of a dipole | @sec:dvc-physics-fields |
| $\nabla^2 f$ | the Laplacian of $f$ | @sec:dvc-identities |
| $\phi$ | the potential of gravity, energy per unit mass | @sec:dvc-identities |
| $\zeta$ | the relative vorticity, the vertical curl of a current | @sec:dvc-grids |
| $f$ | twice the vertical component of the turning of the Earth, $2\Omega\sin\varphi$ | @sec:dvc-grids |
| $w$ | the upward current | @sec:dvc-grids |
| $R$ | the radius of the bend of a line of a flow | @sec:dvc-misconceptions |
