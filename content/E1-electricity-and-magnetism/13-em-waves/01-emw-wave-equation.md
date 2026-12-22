---
title: The wave equation
---

On a clear night, look at a star. Its light left it years ago, and all that time the light crossed empty space, with no charge near it to make a field. Something must have kept it going. The four [equations of Maxwell]{.idx key="Maxwell's equations!in empty space"} of @sec:mxw-equations can tell us what. In a region with no charges and no currents, they are (@eq:mxw-vacuum)
$$ \nabla\cdot\mathbf{E} = 0 , \qquad \nabla\cdot\mathbf{B} = 0 , \qquad \nabla\times\mathbf{E} = -\frac{\partial\mathbf{B}}{\partial t} , \qquad \nabla\times\mathbf{B} = \mu_0\varepsilon_0\frac{\partial\mathbf{E}}{\partial t} . $$ {#eq:emw-vacuum}
The last two equations tie the two fields together. A magnetic field that changes in time makes an electric field that circles it (Faraday's law, Chapter 10). An electric field that changes in time makes a magnetic field that circles it (the displacement current of @sec:mxw-displacement). So a changing $\mathbf{E}$ makes a changing $\mathbf{B}$, which makes a changing $\mathbf{E}$, and so on. This section shows that the two fields can keep each other going in this way, far from any charge. Their pattern then moves through space, at a speed that the equations fix.

## A step that moves

Start with the simplest pattern we can think of. In @fig:emw-step a plane, the front, moves along the $z$ axis at a speed $v$. Behind the front the fields are uniform: $\mathbf{E}$ has the size $E$ and points along $x$, and $\mathbf{B}$ has the size $B$ and points along $y$. Ahead of the front there is no field. A large flat sheet of metal far behind, in which a current starts at $t = 0$, makes such a front. We ask only whether the laws allow it, and at which speed.

::: figure fig:emw-step {fig=e1-13-step width=1}
A front of field moves to the right at the speed $v$. Behind it (left), $\mathbf{E}$ (ink) points along $x$ and $\mathbf{B}$ (accent) along $y$; ahead of it (right) both are zero. (a) The view with $x$ up: $\mathbf{E}$ is drawn as arrows and $\mathbf{B}$ points out of the page. The loop $C_1$ for Faraday's law crosses the front. (b) The view with $y$ up: $\mathbf{B}$ is drawn as arrows and $\mathbf{E}$ points into the page. The loop $C_2$ for the Ampère-Maxwell law crosses the front. Each loop has the length $\ell$ along the front.
:::

Gauss's law and the law of no magnetic charge hold at once. Both fields lie in the plane of the front, so no field line ends on it, and the flux out of each closed surface is zero. The two other laws give two conditions.

::: derivation der:emw-step-speed (The speed of a moving front)
*Faraday's law.* Take the loop $C_1$ of @fig:emw-step (a), in the plane of $x$ and $z$. Its two sides along $x$ have the length $\ell$; one is behind the front and one ahead of it. Go round it in the sense of the arrows, so that by the right-hand rule its normal points along $-y$. Along the side behind the front, $\mathbf{E}$ points along the path, so this side gives $E\ell$. The side ahead gives zero, and on the two short sides $\mathbf{E}$ is at a right angle to the path. So the circulation is $E\ell$. The flux of $\mathbf{B}$ through the loop is $-B$ times the area behind the front. In the time $\mathrm{d}t$ the front moves by $v\,\mathrm{d}t$, so this area grows by $\ell v\,\mathrm{d}t$, and $\mathrm{d}\Phi_B/\mathrm{d}t = -B\ell v$. Faraday's law, circulation $= -\mathrm{d}\Phi_B/\mathrm{d}t$, gives $E\ell = B\ell v$, or
$$ E = vB . $$ {#eq:emw-step-faraday}

*The Ampère-Maxwell law.* Take the loop $C_2$ of @fig:emw-step (b), in the plane of $y$ and $z$, with its normal along $+x$. In the same way, the circulation of $\mathbf{B}$ is $B\ell$, and the flux of $\mathbf{E}$ grows at the rate $\mathrm{d}\Phi_E/\mathrm{d}t = E\ell v$. No current crosses the loop, so the law gives $B\ell = \mu_0\varepsilon_0 E\ell v$, or
$$ B = \mu_0\varepsilon_0\,vE . $$ {#eq:emw-step-ampere}

*Both together.* Put @eq:emw-step-faraday into @eq:emw-step-ampere: $B = \mu_0\varepsilon_0 v^2 B$. A front with a field has $B \neq 0$, so
$$ v = \frac{1}{\sqrt{\mu_0\varepsilon_0}} , \qquad E = vB . $$ {#eq:emw-step-speed}
:::

So we cannot choose the speed of the front. Faraday's law needs a moving $\mathbf{B}$ to make the $\mathbf{E}$, and the Ampère-Maxwell law needs a moving $\mathbf{E}$ to make the $\mathbf{B}$. The two agree at one speed only. Nor can the front stand still, because with $v = 0$ both laws give zero fields. This step is the first electromagnetic wave of the chapter.

## The wave equation in one dimension

A step is a special pattern, and a radio signal or a flash of light has another shape. Does the speed depend on the shape? To find out, take any pattern of the same kind: $\mathbf{E}$ along $x$ and $\mathbf{B}$ along $y$, with sizes that depend on $z$ and $t$ but not on $x$ or $y$,
$$ \mathbf{E} = E_x(z, t)\,\hat{\mathbf{x}} , \qquad \mathbf{B} = B_y(z, t)\,\hat{\mathbf{y}} . $$
The divergences are zero, because $E_x$ does not change along $x$ and $B_y$ does not change along $y$. In the curl of $\mathbf{E}$, written in components as in @eq:mxw-curl-cartesian, the only term that is not zero is $\partial E_x/\partial z$, in the $y$ component. In the curl of $\mathbf{B}$ the only term is $-\partial B_y/\partial z$, in the $x$ component. So the two curl equations of @eq:emw-vacuum become
$$ \frac{\partial E_x}{\partial z} = -\frac{\partial B_y}{\partial t} , \qquad \frac{\partial B_y}{\partial z} = -\mu_0\varepsilon_0\,\frac{\partial E_x}{\partial t} . $$ {#eq:emw-curl-1d}
Each equation says how a change in space of one field goes with a change in time of the other. But each equation contains both fields. To get an equation for $E_x$ only, we remove $B_y$ from the pair.

::: derivation der:emw-wave-1d (The wave equation in one dimension)
Take the derivative of the first equation of @eq:emw-curl-1d with respect to $z$:
$$ \frac{\partial^2 E_x}{\partial z^2} = -\frac{\partial}{\partial z}\frac{\partial B_y}{\partial t} = -\frac{\partial}{\partial t}\frac{\partial B_y}{\partial z} . $$
The order of the two derivatives does not matter for a smooth field (math3:N2, Chapter 6). Now the second equation gives $\partial B_y/\partial z$, so
$$ \frac{\partial^2 E_x}{\partial z^2} = \mu_0\varepsilon_0\,\frac{\partial^2 E_x}{\partial t^2} . $$ {#eq:emw-wave-1d}
Take the derivative of the second equation with respect to $z$ and use the first, and you get the same equation for $B_y$.
:::

An equation of the form $\partial^2 f/\partial z^2 = (1/v^2)\,\partial^2 f/\partial t^2$ is the **wave equation** in one dimension. The waves on a stretched string and the waves of sound in a pipe obey it too, each with its own speed $v$. For the fields, $1/v^2 = \mu_0\varepsilon_0$, the same speed as for the step, so the shape does not matter. We write this speed $c$:
$$ c = \frac{1}{\sqrt{\mu_0\varepsilon_0}} . $$ {#eq:emw-c}

## Patterns that keep their shape

What does the wave equation do to a pattern? Take any smooth function $f$ of one variable, and set $E_x(z, t) = f(z - ct)$. At $t = 0$ the field along the $z$ axis has the shape of $f$. At a later time $t$ the field at $z$ is the value of $f$ at $z - ct$: the same shape, moved by $ct$ along $+z$. @fig:emw-pulse shows a pulse at three times.

::: figure fig:emw-pulse {fig=e1-13-pulse width=0.9}
A pulse of the field $E_x = f(z - ct)$ along the $z$ axis at three times. Compare the copies: the shape is the same, and the dot, which marks one value of $z - ct$, moves the same distance in each equal step of time.
:::

::: derivation der:emw-traveling (A pattern that moves at c solves the wave equation)
Write $s = z - ct$ and $f'$, $f''$ for the derivatives of $f$ with respect to $s$. By the chain rule, $\partial s/\partial z = 1$ and $\partial s/\partial t = -c$, so
<!-- phb:allow U003 f is any function of s, with no unit fixed -->
$$ \frac{\partial f}{\partial z} = f'(s) , \quad \frac{\partial^2 f}{\partial z^2} = f''(s) , \qquad \frac{\partial f}{\partial t} = -c\,f'(s) , \quad \frac{\partial^2 f}{\partial t^2} = c^2 f''(s) . $$
So $\partial^2 f/\partial z^2 = (1/c^2)\,\partial^2 f/\partial t^2$, which is @eq:emw-wave-1d. In the same way, $g(z + ct)$ is a solution for any $g$: a pattern that moves along $-z$.
:::

The wave equation is linear, so a sum of two solutions is a solution. Every solution in one dimension is a sum $f(z - ct) + g(z + ct)$ of one pattern that moves to the right and one that moves to the left. This is d'Alembert's solution, which Math 3.0 derives (math3:N9). A pulse, a step and a sine wave are all allowed. The equation fixes the speed, not the shape.

The two curl equations @eq:emw-curl-1d give more than the wave equation: they also give $B_y$ when $E_x$ is known. For $E_x = f(z - ct)$, the first equation says $\partial B_y/\partial t = -\partial E_x/\partial z = -f'(s)$. The function $B_y = f(s)/c$ has this time derivative, because $\partial f(s)/\partial t = -c f'(s)$. So a wave that moves along $+z$ has
$$ B_y = \frac{E_x}{c} , $$ {#eq:emw-b-equals-e-over-c}
at every point and every time. The two fields have the same shape and are at their largest at the same place. The step had the same result, $E = cB$. For a wave that moves along $-z$, $E_x = g(z + ct)$ gives $B_y = -E_x/c$. Then $\mathbf{B}$ points the other way, and the pair $\mathbf{E}$, $\mathbf{B}$ still turns toward the direction of travel by the right-hand rule. This answers the question of @fig:emw-predict for a wave that moves in one direction: picture (a) is right.

## The speed is the speed of light

Now put numbers into the formula for $c$. With the values of the two constants, $\mu_0 = \const[4]{mu_0}$ and $\varepsilon_0 = \const[4]{epsilon_0}$,
$$ c = \frac{1}{\sqrt{\mu_0\varepsilon_0}} = \const[4]{c} . $$
Check the unit. The newton is a kg m/s$^2$, the tesla is a N/(A m) (Chapter 7), and $\mu_0$ has the unit $\mathrm{N/A^2}$. The unit of $\varepsilon_0$ is the F/m, which is a $\mathrm{C^2/(N\,m^2)}$ by Coulomb's law, and a coulomb is an A s. So $\mu_0\varepsilon_0$ has the unit $\mathrm{C^2/(A^2\,m^2)} = \mathrm{s^2/m^2}$, and $1/\sqrt{\mu_0\varepsilon_0}$ has the unit m/s, a speed.

This is the measured speed of light. [Fizeau]{.idx key="Fizeau, Hippolyte"} had measured it in 1849 with a turning [toothed wheel]{.idx key="speed of light!toothed wheel"}, and found a value near \qty{3.15e8}{m/s}. Now look at where the two constants come from: $\varepsilon_0$ from the force between charges at rest, and $\mu_0$ from the force between currents. Neither experiment uses light, and yet together they give its speed. So light must be a wave of $\mathbf{E}$ and $\mathbf{B}$. Maxwell drew this conclusion in the 1860s, and @sec:emw-spectrum shows that light is one part of a much wider family.

An **electromagnetic wave** is a pattern of electric and magnetic fields that obeys the equations of Maxwell with no charges near it, and that moves through space at the speed $c$. The **speed of light** in vacuum is this speed $c$. It is the same for radio waves, light and X-rays. Since 2019 the SI fixes $c$ exactly, and so $\mu_0$ and $\varepsilon_0$ are measured; their product is always $1/c^2$.

## The wave equation in three dimensions

A lamp sends its light in every direction. The fields of such a wave cannot all lie along $x$ and $y$, and they depend on all three coordinates. The same steps still work, with one identity for the curl of a curl. For any smooth vector field,
$$ \nabla\times(\nabla\times\mathbf{E}) = \nabla(\nabla\cdot\mathbf{E}) - \nabla^2\mathbf{E} , $$ {#eq:emw-curl-curl}
where $\nabla^2\mathbf{E}$ is the [Laplacian]{.idx} of each component, $\partial^2 E_x/\partial x^2 + \partial^2 E_x/\partial y^2 + \partial^2 E_x/\partial z^2$ for the $x$ component and so on. Math 3.0 derives the identity by writing out the components (math3:N2, Chapter 15).

::: derivation der:emw-wave-3d (The wave equation in three dimensions)
Take the curl of Faraday's law in @eq:emw-vacuum. On the left, use @eq:emw-curl-curl and $\nabla\cdot\mathbf{E} = 0$:
$$ \nabla\times(\nabla\times\mathbf{E}) = -\nabla^2\mathbf{E} . $$
On the right, the curl acts on space and $\partial/\partial t$ on time, so their order does not matter:
$$ \nabla\times\left(-\frac{\partial\mathbf{B}}{\partial t}\right) = -\frac{\partial}{\partial t}(\nabla\times\mathbf{B}) = -\mu_0\varepsilon_0\frac{\partial^2\mathbf{E}}{\partial t^2} , $$
by the Ampère-Maxwell law. Set the two sides equal:
$$ \nabla^2\mathbf{E} = \mu_0\varepsilon_0\frac{\partial^2\mathbf{E}}{\partial t^2} , \qquad \nabla^2\mathbf{B} = \mu_0\varepsilon_0\frac{\partial^2\mathbf{B}}{\partial t^2} . $$ {#eq:emw-wave-3d}
The equation for $\mathbf{B}$ comes in the same way from the curl of the Ampère-Maxwell law, with $\nabla\cdot\mathbf{B} = 0$ and Faraday's law.
:::

@fig:emw-chain shows the steps as a chain. Each Cartesian component of each field obeys the same wave equation, with the same speed $c$. But we cannot choose the six components freely. The two divergence equations and the two curl equations still hold, and @sec:emw-plane-waves shows what they demand of a wave.

::: figure fig:emw-chain {fig=e1-13-chain width=1}
From the equations of Maxwell to the wave equation for $\mathbf{E}$. Follow the arrows: each one names the law or identity used in that step.
:::

## A computer steps the fields forward

The two curl equations @eq:emw-curl-1d say how each field changes in time from how the other field changes in space. A computer can use them as they stand. It cuts the $z$ axis into short cells of length $\Delta z$ and time into steps $\Delta t$. It keeps $E_x$ at the ends of the cells and $B_y$ at their middles. In each step it changes each $B_y$ by the difference of the two $E_x$ beside it, and then each $E_x$ by the difference of the two $B_y$ beside it. This is the [method of Yee]{.idx key="Yee method"} [@yee1966], used today to design antennas, phones and microwave ovens. It needs $c\,\Delta t \leq \Delta z$: in one step the wave must not cross more than one cell, or the numbers grow without limit.

@fig:emw-fdtd shows a pulse computed in this way. In the slab on the right, $\varepsilon_0$ is replaced by $4\varepsilon_0$, as in a material whose charges respond to the field (Chapter 9 treats such materials). Part of the pulse goes back, upside down. The part that goes in moves at half the speed, because $1/\sqrt{\mu_0 \cdot 4\varepsilon_0} = c/2$, and it is half as long. Volume E3, Optics, calls the factor 2 the refractive index of the slab.

::: figure fig:emw-fdtd {fig=e1-13-fdtd width=1 interactive=maxwell1d}
A pulse of $E_x$ computed with the method of Yee, at three times. Grey band: a slab in which $\varepsilon_0$ is replaced by $4\varepsilon_0$. (a) The pulse in vacuum. (b) The pulse has met the face of the slab. (c) Look at the sign of the pulse that goes back, and at the length of the pulse inside the slab.
:::

::: simulation sim:emw-maxwell1d (A pulse of light, step by step) {sim=maxwell1d}
The program `sims/E1/maxwell1d` makes @fig:emw-fdtd. It has 1600 cells of \qty{1}{mm} and the step $c\,\Delta t = \Delta z/2$, and it starts a pulse 30 cells wide. In vacuum the pulse moves at 0.99990 of $c$: on the grid a short wave is a little slower than light. At the slab, the pulse that goes back has the height $-0.3337$, and the pulse that goes on has the height $0.6662$ and half the length. These are $-1/3$ and $2/3$. The two pulses carry 0.111 and 0.889 of the energy, which are $1/9$ and $8/9$, and the method keeps the sum to $3\times10^{-15}$. With $c\,\Delta t$ a little above $\Delta z$, at $1.001\,\Delta z$, a spike grows by a factor 1.044 in each step and is $3\times10^{7}$ times larger after 400 steps. Change the slab with the flags `-eps` and `-mu`, and the step with `-courant`.
:::

::: check chk:emw-wave-equation
1. In @fig:emw-step, why must the front move? What would Faraday's law give for a front at rest?
2. Which of these solve the wave equation @eq:emw-wave-1d: $\sin(kz - kct)$, $(z - ct)^3$, $z^2 - c^2t^2$, $\sin(kz)\cos(kct)$, $\mathrm{e}^{-z^2}\cos(kct)$?
3. A pulse of $E_x$ moves along $-z$. At one point $E_x = \qty{3.0}{V/m}$. Find $B_y$ there, in size and sign.
4. Show that the unit of $1/\sqrt{\mu_0\varepsilon_0}$ is m/s, using only $\mathrm{T} = \mathrm{N/(A\,m)}$ and the units of the two constants.
:::
