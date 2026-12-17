---
title: Summary
---

- Work. A force does the work $W = \int_C \mathbf{F}\cdot\mathrm{d}\mathbf{r}$ on a body that moves along the path $C$ (@eq:work-line-integral). For a constant force, $W = F\,\Delta r\cos\theta$. The work is positive when the force has a part along the motion, zero at a right angle and negative against the motion. On an axis, it is the signed area under the graph of $F_x$ against $x$. Unit: the joule, $1\,\mathrm{J} = 1\,\mathrm{N\,m}$.
- The work-energy theorem. The net work on a body equals the change of its kinetic energy $K = \tfrac12 mv^2$ (@thm:work-energy). It is the second law, integrated along the path. It holds in every inertial frame, for a body that we can treat as a point. A braking distance grows as $v^2$.
- Conservative forces. The work of gravity, $-mg\,\Delta y$, and the work of a spring do not depend on the path. The work of friction does. A conservative force has a potential energy $U$ with $W = -\Delta U$ and $F_x = -\mathrm{d}U/\mathrm{d}x$, or $\mathbf{F} = -\nabla U$. Near the ground $U_g = mgy$, with $y$ up. For a spring $U_s = \tfrac12 kx^2$, while the spring obeys Hooke's law. Only changes of $U$ matter, so you choose its zero. A force in the plane with zero curl on a region with no holes has a potential.
- The energy balance. $\Delta K + \Delta U = W_\text{nc}$ (@eq:energy-balance). When only conservative forces do work, the mechanical energy $E = K + U$ is the same at every point of the path (@thm:conservation-of-mechanical-energy). Energy gives the speed at each point, but not the time. A body that slides without friction around a loop of radius $R$ must start at least $\tfrac52 R$ above the bottom.
- Friction. Kinetic friction turns mechanical energy into internal energy: $\Delta K + \Delta U + \Delta E_\text{int} = 0$, with $\Delta E_\text{int} = f_k s$ (@eq:energy-with-friction). The coasters of @fig:coaster-opening keep 89 to 100 percent of the energy of their first drop. @fig:summary-energy-flow draws these flows of energy.

::: figure fig:summary-energy-flow {fig=m1-06-summary-energy-flow width=0.8}
The ideas of the chapter as a flow of energy. The net work changes the kinetic energy $K$. Conservative forces store their work as potential energy $U$ and give it back. Friction turns mechanical energy into internal energy $E_\text{int}$, which does not come back as $K$ or $U$.
:::

| Quantity | Symbol | Formula | Unit |
| --- | --- | --- | --- |
| work | $W$ | $\int_C \mathbf{F}\cdot\mathrm{d}\mathbf{r}$ | J |
| kinetic energy | $K$ | $\tfrac12 mv^2$ | J |
| potential energy of gravity near the ground | $U_g$ | $mgy$ | J |
| potential energy of a spring | $U_s$ | $\tfrac12 kx^2$ | J |
| mechanical energy | $E$ | $K + U$ | J |
| work of the non-conservative forces | $W_\text{nc}$ | $\Delta E$ | J |
| internal energy from friction | $\Delta E_\text{int}$ | $f_k s$ | J |
