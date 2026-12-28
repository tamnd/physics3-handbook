---
title: Misconceptions
---

A tensor is often met first as a table of numbers, and a table invites habits that the physics does not support. Six common ones are below. Each comes with the section or the lab that answers it.

::: misconception mis:tns-any-table (Any table of nine numbers is a tensor)
A tensor is one object seen from many sets of axes, and its tables in two sets of axes must be linked by @eq:tns-tensor-rule. The recipe "squares of the velocity on the diagonal, zeros off it" gives a table in every set of axes, but the tables in two sets of axes disagree with the rule, so it is not a tensor (@sec:tns-rotations). A table that links two vectors in a law true in all axes, such as $\mathsf{I}$, $\sigma_{ij}$ or $k_{ij}$, always passes the test.
:::

::: misconception mis:tns-l-along-axis (The angular momentum points along the axis of rotation)
$\mathbf{L} = \mathsf{I}\boldsymbol{\omega}$ is along $\boldsymbol{\omega}$ only when the body spins about a principal axis. A dumbbell spun at a slant to its rod has $\mathbf{L}$ at $60^\circ$ from the axle, and the bearings must supply a torque to swing it round (@sec:tns-inertia). A phone spun about the diagonal of its face has $\mathbf{L}$ $38.0^\circ$ away from $\boldsymbol{\omega}$, toward the short edge.
:::

::: misconception mis:tns-pressure-vector (Pressure is a vector, because it pushes in a direction)
Pressure has no direction of its own. It is the stress $-p\,\delta_{ij}$, the same table in every set of axes (@sec:tns-stress). The force $-p\,\hat{\mathbf{n}}A$ takes its direction from the surface it acts on, which is why water in a glass pushes down on the bottom and sideways on the wall.
:::

::: misconception mis:tns-stress-force (Stress is a force)
A stress is not even a vector. It gives a force for each square metre of a surface, and that force depends on how the surface is turned, $t_i = \sigma_{ij}n_j$ (@sec:tns-stress). A bar pulled along its axis carries $\sigma_0$ on a cut straight across, and only $\sigma_0/2$ of normal stress, with as much shear, on a cut at $45^\circ$. The concrete cylinder fails on slanted planes for that reason.
:::

::: misconception mis:tns-trace-axes (The diagonal entries of a tensor, and their sum, depend on the axes)
Each diagonal entry does depend on the axes, but their sum does not. The trace is the sum of the principal values, and these belong to the body (@sec:tns-invariants). The moments of the phone about any three lines at right angles through its centre add up to \qty{7.69e-4}{kg m^2}, and the normal stresses on any two cuts at right angles through the bolt add up to \qty{400}{MPa}.
:::

::: misconception mis:tns-pseudo-sign (A pseudovector is a vector with a sign error)
Under turns a pseudovector changes exactly as a vector does, so no sign is wrong in any set of right-handed axes. Only in a mirror does it pick up the extra factor $\det\mathsf{R} = -1$ (@sec:tns-invariants). The image of a spinning wheel really does turn the way that the factor says (@fig:tns-mirror). A pseudovector is the antisymmetric table $a_jb_k - a_kb_j$ written with three numbers, and the weak force, which tells left from right, shows that the difference is physics, not bookkeeping.
:::
