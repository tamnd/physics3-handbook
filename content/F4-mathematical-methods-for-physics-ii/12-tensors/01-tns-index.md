---
title: Index notation
---

Hanoi lies at the latitude $21.0^\circ$ north, and the Earth turns once a sidereal day, with $\Omega = \qty{7.292e-5}{rad/s}$. The ground there moves east with the speed $\Omega R\cos 21.0^\circ = \qty{434}{m/s}$, where $R = \qty{6371}{km}$ is the radius of the Earth. As a vector this is $\mathbf{v} = \boldsymbol{\Omega}\times\mathbf{r}$, and the curl of that field is what turns the storms. Vector identities with two cross products, like the curl of $\boldsymbol{\Omega}\times\mathbf{r}$, can be proved by writing out all the components, but the work grows fast and hides the idea. This section writes vectors with indices and adds two symbols, $\delta_{ij}$ and $\varepsilon_{ijk}$. With them each identity takes a few lines.

## Repeated indices

Write the components of $\mathbf{a}$ as $a_1$, $a_2$, $a_3$ in place of $a_x$, $a_y$, $a_z$, and let $a_i$ stand for any one of them. The dot product is a sum over the three, $\mathbf{a}\cdot\mathbf{b} = \sum_i a_ib_i$. Sums of this kind come everywhere, so the sign of the sum is dropped. An index that appears twice in a term is summed from 1 to 3:
$$ \mathbf{a}\cdot\mathbf{b} = a_ib_i , \qquad \lvert\mathbf{a}\rvert^2 = a_ia_i , \qquad (\mathsf{A}\mathbf{b})_i = A_{ij}b_j . $$ {#eq:tns-summation}
This is the summation convention. In $A_{ij}b_j$ the index $j$ is summed, and its name does not matter: $A_{ik}b_k$ is the same sum. The index $i$ appears once. It is free, it takes each of the values 1, 2, 3 in turn, and it must be the same free index in every term of an equation. An index never appears three times in one term. If two sums would share a name, rename one of them first.

The Kronecker delta is the unit matrix written with indices:
$$ \delta_{ij} = \begin{cases} 1 , & i = j , \\ 0 , & i \ne j . \end{cases} $$ {#eq:tns-kronecker}
Summed against a vector it swaps one index for another, $\delta_{ij}a_j = a_i$, since only the term with $j = i$ is left. Its trace is $\delta_{ii} = 1 + 1 + 1 = 3$. It also comes from derivatives. Write $\partial_i$ for $\partial/\partial x_i$. Then $\partial_ix_j = \delta_{ij}$, since $x_1$ changes with $x_1$ and not with $x_2$ or $x_3$. So the divergence of the position vector is $\nabla\cdot\mathbf{r} = \partial_ix_i = \delta_{ii} = 3$.

## The Levi-Civita symbol

The cross product needs a second symbol, with three indices:
$$ \varepsilon_{123} = \varepsilon_{231} = \varepsilon_{312} = 1 , \qquad \varepsilon_{132} = \varepsilon_{213} = \varepsilon_{321} = -1 , $$ {#eq:tns-levi}
and $\varepsilon_{ijk} = 0$ when two indices are equal. Of its 27 entries only six are not zero. The three orders that read 1, 2, 3 round a circle give $+1$, and the three that read the circle backward give $-1$ (@fig:tns-levi). Swapping any two indices changes the sign, and moving all three one place round the circle does not: $\varepsilon_{ijk} = \varepsilon_{jki} = -\varepsilon_{jik}$. With it the cross product and the curl are
$$ (\mathbf{a}\times\mathbf{b})_i = \varepsilon_{ijk}a_jb_k , \qquad (\nabla\times\mathbf{F})_i = \varepsilon_{ijk}\,\partial_jF_k . $$ {#eq:tns-cross}
Check the first component. The sum over $j$ and $k$ has nine terms, but only $\varepsilon_{123}a_2b_3$ and $\varepsilon_{132}a_3b_2$ are not zero, and they give $a_2b_3 - a_3b_2$, the $x$ component of F3. The triple product of three vectors, the volume of the box they span, is $\mathbf{a}\cdot(\mathbf{b}\times\mathbf{c}) = \varepsilon_{ijk}a_ib_jc_k$. It does not change when the three move round the circle, and it changes sign when two swap.

::: figure fig:tns-levi {fig=f4-12-levi width=1}
The Levi-Civita symbol and a cross product. (a) The indices 1, 2, 3 on a circle. Reading round the circle the way of the arrows gives $\varepsilon = +1$ (123, 231, 312), and reading against them gives $-1$ (132, 213, 321). (b) The Earth turning with $\boldsymbol{\Omega}$ about its axis, and a point $\mathbf{r}$ at the latitude $21.0^\circ$. Its velocity $\mathbf{v} = \boldsymbol{\Omega}\times\mathbf{r}$ points east, into the page, with \qty{434}{m/s}.
:::

Take the ground at Hanoi. Put the $x_3$ axis along the Earth's axis and the point in the $x_1x_3$ plane, $\mathbf{r} = R(\cos\lambda, 0, \sin\lambda)$ with $\lambda = 21.0^\circ$. Only $\Omega_3 = \Omega$ is not zero, so $v_i = \varepsilon_{i3k}\Omega r_k$. For $i = 1$ the one term left is $\varepsilon_{132}\Omega r_2 = 0$. For $i = 2$ it is $\varepsilon_{231}\Omega r_1 = \Omega R\cos\lambda = \qty{434}{m/s}$. For $i = 3$ every term has two equal indices. The ground moves along $x_2$, which is east, as it should.

## Two Levi-Civita symbols

A product of two cross products brings two $\varepsilon$ symbols. When they share one index, their product reduces to deltas:
$$ \varepsilon_{ijk}\,\varepsilon_{ilm} = \delta_{jl}\,\delta_{km} - \delta_{jm}\,\delta_{kl} . $$ {#eq:tns-eps-delta}
Here $i$ is summed, and $j$, $k$, $l$, $m$ are free. A count of cases proves it. For a term of the left side to be not zero, $j$ and $k$ must differ and be the two values other than $i$, and so must $l$ and $m$. So either $l = j$ and $m = k$, and the two symbols are equal, with the product $+1$, or $l = k$ and $m = j$, and they differ in sign, with the product $-1$. The right side gives exactly $+1$, $-1$ or $0$ in the same cases. Only one $i$ contributes, since $j$ and $k$ fix it.

Two results follow at once. The first is the rule for a double cross product. Move $k$ to the front of the first symbol, which keeps its sign, and use @eq:tns-eps-delta:
$$ [\mathbf{a}\times(\mathbf{b}\times\mathbf{c})]_i = \varepsilon_{kij}\,\varepsilon_{klm}\,a_jb_lc_m = (\delta_{il}\delta_{jm} - \delta_{im}\delta_{jl})\,a_jb_lc_m = b_i\,(\mathbf{a}\cdot\mathbf{c}) - c_i\,(\mathbf{a}\cdot\mathbf{b}) . $$ {#eq:tns-bac-cab}
The second is the curl of a rigid turning, the field $\mathbf{v} = \boldsymbol{\Omega}\times\mathbf{r}$ of the ground or of a turntable. With $\boldsymbol{\Omega}$ constant and $\partial_jx_m = \delta_{jm}$,
$$ (\nabla\times\mathbf{v})_i = \varepsilon_{kij}\,\partial_j(\varepsilon_{klm}\Omega_lx_m) = (\delta_{il}\delta_{jm} - \delta_{im}\delta_{jl})\,\Omega_l\,\delta_{jm} = 3\Omega_i - \Omega_i = 2\Omega_i . $$ {#eq:tns-curl-rigid}
The curl of a rigid turning is twice its angular velocity, everywhere. Air at rest on the ground turns with the Earth, so it carries the curl $2\boldsymbol{\Omega}$. Its upright part, $2\Omega\sin\lambda$, is the spin that a storm starts with: \qty{5.23e-5}{1/s} at Hanoi, zero at the equator, and largest at the poles. A storm draws in air from a wide area and concentrates this spin. Near the equator there is little of it to concentrate, and hurricanes almost never form within about $5^\circ$ of the equator.

::: example ex:tns-light (Light from Maxwell's equations)
In empty space, with no charge and no current, Maxwell's equations read $\nabla\cdot\mathbf{E} = 0$, $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$, $\nabla\cdot\mathbf{B} = 0$ and $\nabla\times\mathbf{B} = \mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t$. Show that each component of $\mathbf{E}$ obeys a wave equation, and find its speed from $\mu_0 = \qty{1.25664e-6}{N/A^2}$ and $\varepsilon_0 = \qty{8.85419e-12}{C^2/(N m^2)}$.

*Estimate.* The product $\mu_0\varepsilon_0$ is near $1.3\times 10^{-6}\times 9\times 10^{-12}$, about $1.1\times 10^{-17}$, and its square root is near $3.3\times 10^{-9}$. If the speed is one over that, it is near \qty{3e8}{m/s}.

*Solution.* Take the curl of the second equation. The time derivative and the curl act on different variables, so they can swap:
$$ \nabla\times(\nabla\times\mathbf{E}) = -\frac{\partial}{\partial t}\,\nabla\times\mathbf{B} = -\mu_0\varepsilon_0\,\frac{\partial^2\mathbf{E}}{\partial t^2} . $$
The left side, in indices, by @eq:tns-cross and @eq:tns-eps-delta, is
$$ \varepsilon_{kij}\,\partial_j(\varepsilon_{klm}\,\partial_lE_m) = (\delta_{il}\delta_{jm} - \delta_{im}\delta_{jl})\,\partial_j\partial_lE_m = \partial_i(\partial_mE_m) - \partial_j\partial_jE_i , $$
that is, $\nabla\times(\nabla\times\mathbf{E}) = \nabla(\nabla\cdot\mathbf{E}) - \nabla^2\mathbf{E}$. The first term is zero, since $\nabla\cdot\mathbf{E} = 0$. So
$$ \nabla^2E_i = \mu_0\varepsilon_0\,\frac{\partial^2E_i}{\partial t^2} , \qquad c = \frac{1}{\sqrt{\mu_0\varepsilon_0}} = \frac{1}{\sqrt{\qty{1.25664e-6}{N/A^2}\times\qty{8.85419e-12}{C^2/(N m^2)}}} = \qty{2.9979e8}{m/s} . $$
Each component of the field obeys the wave equation @eq:pde-wave of Chapter 6, in three dimensions, with this speed.

*Check.* The units: \unit{N/A^2} times \unit{C^2/(N m^2)} is \unit{C^2/(A^2 m^2)}, and with $\unit{C} = \unit{A s}$ that is \unit{s^2/m^2}, so $1/\sqrt{\mu_0\varepsilon_0}$ is a speed. The number is the speed of light. Maxwell found it in 1864 from the two constants of electricity and magnetism, measured on a bench, before anyone knew that light is a wave of the field. The proof needed no component written out.
:::

::: check chk:tns-index
1. Find $\delta_{ij}\delta_{ij}$ and $\delta_{ij}a_ib_j$.
2. Which of these are correct as written: $a_ib_ic_i$, $a_iT_{ij}$, $a_i + b_j$, $T_{ij}b_j + c_i$?
3. Use @eq:tns-levi to find $\varepsilon_{ijk}\varepsilon_{ijk}$, the sum of the squares of all 27 entries.
:::
