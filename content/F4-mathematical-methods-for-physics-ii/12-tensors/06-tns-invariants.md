---
title: Invariants
---

The bolt of @ex:tns-bolt has \qty{400}{MPa} along its axis and the shear \qty{150}{MPa}, and Mohr's circle gave its principal stresses, \qty{450}{MPa} and \qty{-50}{MPa}. Turn the axes, and the three entries of its table change. Yet the principal stresses belong to the bolt, not to the axes, so some numbers built from the table must stay the same in every set of axes. Two of them, the sum and the product of the principal stresses, give the principal stresses directly, with no angle found first. Which numbers of a tensor are the same in all axes, and which tensors are the same in all axes as a whole?

## Trace and determinant

A principal axis of a tensor is a direction $\hat{\mathbf{v}}$ with $\mathsf{T}\hat{\mathbf{v}} = \lambda\hat{\mathbf{v}}$, and that is a statement about two vectors, true in all axes or in none. So the principal values $\lambda$ are the same in all axes. They are the roots of $\det(\mathsf{T} - \lambda\,1) = 0$. In turned axes, by @eq:tns-tensor-rule and @eq:tns-orthogonal,
$$ \det(\mathsf{R}\,\mathsf{T}\,\mathsf{R}^\mathsf{T} - \lambda\,1) = \det\bigl(\mathsf{R}\,(\mathsf{T} - \lambda\,1)\,\mathsf{R}^\mathsf{T}\bigr) = \det\mathsf{R}\,\det(\mathsf{T} - \lambda\,1)\,\det\mathsf{R}^\mathsf{T} = \det(\mathsf{T} - \lambda\,1) , $$
since $\det\mathsf{R}\,\det\mathsf{R}^\mathsf{T} = \det(\mathsf{R}\mathsf{R}^\mathsf{T}) = 1$. The whole polynomial is the same in all axes, and so is each of its coefficients:
$$ \det(\mathsf{T} - \lambda\,1) = -\lambda^3 + J_1\lambda^2 - J_2\lambda + J_3 , \qquad J_1 = T_{ii} , \quad J_2 = \tfrac{1}{2}(T_{ii}T_{jj} - T_{ij}T_{ji}) , \quad J_3 = \det\mathsf{T} . $$ {#eq:tns-invariants}
These are the three invariants of the tensor. In the principal axes they are $J_1 = \lambda_1 + \lambda_2 + \lambda_3$, $J_2 = \lambda_1\lambda_2 + \lambda_2\lambda_3 + \lambda_3\lambda_1$ and $J_3 = \lambda_1\lambda_2\lambda_3$. The first is the trace of @eq:tns-trace.

In the plane the polynomial is $\lambda^2 - J_1\lambda + J_2$, with the trace and the determinant of the 2 by 2 table. For the bolt, $J_1 = 400 + 0 = \qty{400}{MPa}$ and $J_2 = 400\times 0 - 150^2 = \qty{-22500}{MPa^2}$. So
$$ \lambda^2 - 400\lambda - 22\,500 = 0 , \qquad \lambda = 200 \pm \sqrt{200^2 + 22\,500} = 200 \pm 250 , $$
which gives \qty{450}{MPa} and \qty{-50}{MPa} at once. The centre of Mohr's circle is half the trace, and its radius is $\sqrt{(J_1/2)^2 - J_2}$.

The trace has a meaning of its own in each tensor. A fluid at rest has $\sigma_{ij} = -p\,\delta_{ij}$, so $J_1 = -3p$, and in any stressed body $-J_1/3$ is the mean pressure, the part of the stress that squeezes without changing the shape. For the phone, $J_1 = I_1 + I_2 + I_3 = \qty{7.69e-4}{kg m^2}$, twice $\sum m\,r^2$. For a conductivity, the mean of $k_{\hat{n}} = n_ik_{ij}n_j$ over all directions is $J_1/3$, since the mean of $n_in_j$ is $\delta_{ij}/3$. For quartz that is $(10.4 + 2\times 6.21)/3 = \qty{7.61}{W/(m K)}$.

## Isotropic tensors

A tensor with the same table in every set of axes is isotropic. The table $\delta_{ij}$ is one, since $R_{ik}R_{jl}\delta_{kl} = R_{ik}R_{jk} = \delta_{ij}$. Every isotropic tensor of rank 2 is a multiple of it. In its own principal axes it is diagonal. If the table is the same in all axes, every direction is a principal axis, and the principal values are all equal. The pressure of a fluid, $-p\,\delta_{ij}$, is isotropic, and so is the conductivity of glass, $k\,\delta_{ij}$, which gives Fourier's law. Of rank 3 the isotropic tensor is $\varepsilon_{ijk}$: by the rule of a determinant, $R_{il}R_{jm}R_{kn}\varepsilon_{lmn} = \det\mathsf{R}\;\varepsilon_{ijk}$, and a turn has $\det\mathsf{R} = 1$.

A crystal need not be the same in all directions for its conductivity to be isotropic. Salt, copper and silicon are cubic: the pattern of their atoms looks the same after a quarter turn about any of three axes at right angles. A quarter turn about $x_3$ takes $x_1$ to $x_2$ and $x_2$ to $-x_1$. If the table is to stay the same, it needs $k_{11} = k_{22}$, $k_{12} = -k_{21}$ and $k_{13} = k_{23} = 0$ (@exr:tns-cubic), and with $k_{12} = k_{21}$ the shear entry $k_{12}$ is zero. Quarter turns about $x_1$ add $k_{22} = k_{33}$. So $k_{ij} = k\,\delta_{ij}$. A cube of salt conducts heat the same in all directions, Sénarmont's wax melts in a circle on it, and light passes through it with one index and no double image. Quartz looks the same after a third of a turn about its axis, and a third of a turn already forces the same value for all directions across the axis, the single $k_\perp$ of @sec:tns-media. A tensor of rank 2 cannot tell a cube from a sphere. A tensor of rank 4 can: the stiffness of a single crystal of copper is larger along the diagonal of its cube than along an edge.

## Pseudovectors

Turns are not the only change of axes. A mirror at right angles to $x_1$ changes the sign of $x_1$, with $\mathsf{R} = \mathrm{diag}(-1, 1, 1)$ and $\det\mathsf{R} = -1$. It turns a right-handed set of axes into a left-handed one. An arrow, such as a velocity or a force, obeys $v'_i = R_{ij}v_j$ in the mirror too: only its first component changes sign. A cross product does not. The mirror changes the signs of $a_1$ and $b_1$. So $(\mathbf{a}\times\mathbf{b})_1 = a_2b_3 - a_3b_2$ keeps its sign, while $(\mathbf{a}\times\mathbf{b})_2 = a_3b_1 - a_1b_3$ and $(\mathbf{a}\times\mathbf{b})_3$ change theirs, the opposite of an arrow:
$$ (\mathbf{a}\times\mathbf{b})'_i = \det\mathsf{R}\;R_{ij}\,(\mathbf{a}\times\mathbf{b})_j . $$ {#eq:tns-pseudo}
A quantity with three components that obeys this rule is a **pseudovector**. The angular velocity, the angular momentum, the torque and the magnetic field are pseudovectors, since each is made with a cross product or a curl.

A wheel spinning in front of a mirror shows it (@fig:tns-mirror). With the axle at right angles to the mirror, each point of the rim moves parallel to the mirror, and its image moves the same way. So the image of the wheel turns the same way, and its $\boldsymbol{\omega}$ points the same way in the room. The image of an arrow along the axle would point the other way. With the axle parallel to the mirror, the image of an arrow along it points the same way, but the image of the wheel turns the other way. In both cases the $\boldsymbol{\omega}$ of the image is minus the image of the arrow, the factor $\det\mathsf{R} = -1$ in @eq:tns-pseudo.

::: figure fig:tns-mirror {fig=f4-12-mirror width=1}
A spinning wheel and its image in a mirror, an upright plate seen at a slant. (a) The axle at right angles to the mirror: the rim of the image moves the same way, and its $\boldsymbol{\omega}$ (accent) points the same way in the room, while the image of an arrow along the axle (dashed) points the other way. (b) The axle parallel to the mirror: the image of the arrow points the same way, but the image of the wheel turns the other way. In both, the $\boldsymbol{\omega}$ of the image is minus the image of the arrow.
:::

Under turns $\det\mathsf{R} = 1$, and a pseudovector changes exactly as a vector does. This is why $\boldsymbol{\omega}$ and $\mathbf{L}$ obey @eq:tns-vector-rule in @sec:tns-inertia. Only a mirror shows the difference. Underneath, $\mathbf{a}\times\mathbf{b}$ is the table $A_{jk} = a_jb_k - a_kb_j$, a tensor of rank 2 with $A_{kj} = -A_{jk}$. It has only three free entries, and $\tfrac{1}{2}\varepsilon_{ijk}A_{jk} = (\mathbf{a}\times\mathbf{b})_i$ lists them as a vector.

A law of physics that sets a vector equal to a vector, or a pseudovector equal to a pseudovector, reads the same in a mirror. The force on a charge, $q\,\mathbf{v}\times\mathbf{B}$, is a vector times a pseudovector in a cross product, so it is a vector, like the $m\mathbf{a}$ it equals. For a long time every law was thought to be of this kind. In 1956 Chien-Shiung Wu and her colleagues lined up the spins of cobalt-60 nuclei, which are pseudovectors, and found that the electrons of their decay come out mostly opposite to the spins [@wu1957]. In a mirror the spins would turn round but the paths of the electrons would not, so the electrons would come out mostly along the spins. The mirror world is not ours: the weak force tells left from right.

::: check chk:tns-invariants
1. A plane stress has $\sigma_{11} = \qty{80}{MPa}$, $\sigma_{22} = \qty{20}{MPa}$ and $\sigma_{12} = \qty{40}{MPa}$. Find the principal stresses from the trace and the determinant, without first finding the angle of the axes.
2. Is the table with $2$, $2$ and $3$ on its diagonal and zeros off it isotropic? Could it be the conductivity of a cubic crystal?
3. Is the torque $\mathbf{r}\times\mathbf{F}$ a vector or a pseudovector? And the product $\mathbf{L}\cdot\boldsymbol{\omega}$?
:::
