---
title: Summary
---

- The work that the electric force of charges at rest does on a charge depends only on the start and the end of the path, not on the path between them. Round every closed loop it is zero: $\oint \mathbf{E}\cdot\mathrm{d}\mathbf{l} = 0$, or $\nabla\times\mathbf{E} = \mathbf{0}$. The electrostatic force is conservative.
- So two charges have an electric potential energy, $U = kq_1q_2/r$, zero when they are far apart. It is positive for like charges, which push apart, and negative for unlike charges, which pull together.
- The electric potential is the potential energy per charge, $V = U/q_0$, a property of the place. Its unit is the volt, $\qty{1}{V} = \qty{1}{J/C}$. Between two points, $V_B - V_A = -\int_A^B \mathbf{E}\cdot\mathrm{d}\mathbf{l}$, and a charge $q$ that moves from $A$ to $B$ changes its potential energy by $\Delta U = q(V_B - V_A)$.
- With only electric forces, $K + qV$ stays constant. A charge $e$ that falls through $\qty{1}{V}$ gains one electronvolt, $\qty{1}{eV} = \qty{1.602176634e-19}{J}$ exactly.
- A point charge has $V = kq/r$. The potentials of many charges add as numbers, not as vectors. A dipole far away has $V \approx kp\cos\theta/r^2$.
- In air a metal sphere of radius $R$, far from other charges, holds at most $V_\mathrm{max} = E_\mathrm{b}R$: about $\qty{3e4}{V}$ for a knuckle, $\qty{450}{kV}$ for a school Van de Graaff generator. A thunderstorm holds about $\qty{100}{MV}$, and a flash releases about $\qty{2e9}{J}$.
- An equipotential is a surface of one potential. The field is at a right angle to it and points toward lower potential: $\mathbf{E} = -\nabla V$. Where the equipotentials are close together the field is strong.
- Between two large parallel plates, away from their edges, the field is uniform and $E = \Delta V/d$. This is why the field is often given in volts per metre.
- For a body with spread charge, $V = k\int\mathrm{d}q/r$. On the axis of a ring $V = kQ/\sqrt{z^2 + R^2}$, and on the axis of a disc $V = (\sigma/2\varepsilon_0)\left(\sqrt{z^2 + R^2} - z\right)$. The field along the axis is minus the slope.
- A shell has $V = kQ/R$ everywhere inside, where the field is zero. A uniform ball has $3kQ/2R$ at its centre. Round a long line, $V_a - V_b = 2k\lambda\ln(b/a)$, and the zero cannot be put far away. In a plane through a rod, the equipotentials of the rod are ellipses.
- A set of point charges has the energy $U = \sum_\text{pairs} kq_iq_j/r_{ij} = \tfrac12\sum_i q_iV_i$, where $V_i$ is the potential at $q_i$ due to all the other charges. A charged shell has $kQ^2/2R = \tfrac12 QV$, and a uniform ball $\tfrac35 kQ^2/R$.
- The same energy can be counted in the field, with the energy density $u_E = \varepsilon_0E^2/2$. The energy of a lightning flash was stored in the field of the cloud.
- With $\mathbf{E} = -\nabla V$, Gauss's law becomes Poisson's equation, $\nabla^2 V = -\rho/\varepsilon_0$. Where there is no charge it is Laplace's equation, $\nabla^2 V = 0$.
- On a square grid, Laplace's equation says that the potential at each node is the mean of its four neighbours. So in empty space $V$ has no maximum or minimum, a charge cannot rest there in stable equilibrium (Earnshaw's theorem), and the values on the edge of a region fix $V$ inside.
- Relaxation solves Laplace's equation: replace each free value by the mean of its neighbours, sweep after sweep. Over-relaxation, $V_\text{new} = V_\text{old} + \omega(\bar V - V_\text{old})$ with $1 < \omega < 2$, cuts the number of sweeps: on a grid of $39 \times 39$ free nodes, 90 with $\omega = 1.854$ in place of 1269 with $\omega = 1$.
- The field is strongest at the sharp points of a conductor. There the air breaks down at a low voltage and glows in a corona discharge, which leaks the charge away.
- In a thin layer of salt water of the same depth all over, the potential obeys Laplace's equation too. A 9 V battery and a multimeter map it. Once the voltage drops at the electrodes are scaled out, the readings can be set against the computed map, which gives about \qty{0.75}{V/cm} at the centre of the tray.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $W$ | the work done on a charge by the electric force | @sec:pot-work |
| $U$ | the electric potential energy of a set of charges | @sec:pot-work |
| $V$ | the electric potential | @sec:pot-potential |
| $\Delta V$ | the potential difference, or voltage, between two points | @sec:pot-potential |
| $E_\mathrm{b}$ | the breakdown field of air | @sec:pot-potential |
| $\nabla V$ | the gradient of the potential | @sec:pot-equipotentials |
| $u_E$ | the energy density of the electric field | @sec:pot-energy |
| $\nabla^2 V$ | the Laplacian of the potential | @sec:pot-laplace |
| $\omega$ | the over-relaxation factor | @sec:pot-laplace |
