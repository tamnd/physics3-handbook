---
title: Euler's equations
---

The paths of @sec:rgd-kinetic-energy came from two quantities that a free body keeps. They say where $\mathbf{L}$ can go inside the body, but not how fast it goes there. For that we need the equations of motion. The law of the turn, $\mathrm{d}\mathbf{L}/\mathrm{d}t = \boldsymbol\tau$ about the centre of mass (@eq:torque-l-cm), holds in the axes of the room. The inertia tensor stays the same only in body axes. Euler's way out was to write the law in body axes and to pay for their turning with one extra term.

## The rate of change in a turning frame

M1 found how the rate of change of a vector looks from a turning frame (@eq:rotating-derivative). The rate seen in the room is the rate seen in the frame, plus the cross product of the frame's angular velocity with the vector. Take the body axes as the frame. They turn with the body, at the angular velocity $\boldsymbol\omega$. For the angular momentum about the centre of mass this gives

$$ \Bigl(\frac{\mathrm{d}\mathbf{L}}{\mathrm{d}t}\Bigr)_\mathrm{room} = \Bigl(\frac{\mathrm{d}\mathbf{L}}{\mathrm{d}t}\Bigr)_\mathrm{body} + \boldsymbol\omega\times\mathbf{L} = \boldsymbol\tau . $$ {#eq:rgd-body-rate}

The first term on the right is the rate of change of the three parts $L_1$, $L_2$ and $L_3$ along the body axes. It is what an ant on the body would measure. The second term is the price of the turning axes.

For a free body $\boldsymbol\tau = \mathbf{0}$, and $\mathbf{L}$ stays put in the room. The ant still sees it move, at the rate $-\boldsymbol\omega\times\mathbf{L}$. It turns backward about the axis of the turn, as the stars turn backward over the turning Earth (@fig:rgd-euler a). The change has no part along $\mathbf{L}$, so the length of $\mathbf{L}$ stays the same in the body as well.

::: figure fig:rgd-euler {fig=m3-07-euler width=1}
(a) The angular momentum $\mathbf{L}$ of a free body stays put in the room, while the body axes turn with $\boldsymbol\omega$. In the body, $\mathbf{L}$ moves at the rate $-\boldsymbol\omega\times\mathbf{L}$, at right angles to both. (b) The three parts of $\mathbf{L}$ along the body axes for the toss of @fig:rgd-opening, as shares of $L$. They change all the time, while the sum of their squares stays at one.
:::

## The three equations

Use the principal axes as the body axes. Then $L_i = I_i\omega_i$, and the moments $I_i$ do not change with time. So the rate of $L_i$ in the body is just $I_i\dot\omega_i$. The cross product has the first part $\omega_2L_3 - \omega_3L_2 = (I_3 - I_2)\,\omega_2\omega_3$, and the other two follow by turning the numbers round. Put them into @eq:rgd-body-rate:

$$ I_1\dot\omega_1 = (I_2 - I_3)\,\omega_2\omega_3 + \tau_1 , \qquad I_2\dot\omega_2 = (I_3 - I_1)\,\omega_3\omega_1 + \tau_2 , \qquad I_3\dot\omega_3 = (I_1 - I_2)\,\omega_1\omega_2 + \tau_3 . $$ {#eq:rgd-euler}

These are **Euler's equations** of a rigid body [@euler1765]. Each one ties the change of one part of the spin to the product of the other two. The products are what make a body tumble. For a ball or a cube all three moments are equal, and the products drop out. Then $I\dot{\boldsymbol\omega} = \boldsymbol\tau$, just as for a wheel on a fixed axle. A body with three different moments behaves quite differently, even with no torque at all.

The torque in @eq:rgd-euler is written in body axes too. Gravity on a thrown body gives no torque about the centre of mass, so the equations hold with $\boldsymbol\tau = \mathbf{0}$ for the whole flight. In other body axes, not the principal ones, the products of inertia add more terms. That is why the principal axes are worth the work of @sec:rgd-principal-axes. Chapter 8 gets the same equations from the Lagrangian, with three angles as coordinates.

::: example ex:rgd-disc-euler (The crooked disc again)
*Problem.* The grinder disc of @ex:rgd-crooked-disc turns at $\omega = \qty{1152}{rad/s}$ on a shaft $1.0^\circ$ from its axis. Use @eq:rgd-euler to find the torque that the bearings give.

*Estimate.* The torque should be the \qty{2.26}{N m} of @ex:rgd-crooked-disc, since the same physics stands behind it.

*Solution.* The shaft is fixed in the disc, so in body axes $\boldsymbol\omega = \omega(\sin\alpha, 0, \cos\alpha)$ stays the same. All three $\dot\omega_i$ are zero, and the equations give the torque directly. With $I_1 = I_2$, $\tau_1 = (I_3 - I_2)\,\omega_2\omega_3 = 0$ and $\tau_3 = (I_2 - I_1)\,\omega_1\omega_2 = 0$. The middle equation gives
$$ \tau_2 = -(I_3 - I_1)\,\omega_3\omega_1 = -(I_3 - I_1)\,\omega^2\sin\alpha\cos\alpha . $$
With $I_3 - I_1 = \qty{9.77e-5}{kg m^2}$ this is \qty{-2.26}{N m}, along body axis 2.

*Check.* Body axis 2 is at right angles to both the shaft and the axis of the disc. It turns round with the disc, so the torque turns round once in each turn, as @ex:rgd-crooked-disc found. The size matches.
:::

## With no torque

Now let the body fly freely. Spin it about one principal axis only, say $\boldsymbol\omega = (0, \Omega, 0)$. Every product on the right of @eq:rgd-euler holds a zero, so no part changes, and the spin goes on for ever. The converse holds too. Let two parts be nonzero, say $\omega_1$ and $\omega_2$, with $I_1 \ne I_2$. The third equation then makes $\omega_3$ change. So a free body with three different moments spins steadily only about a principal axis, as @sec:rgd-principal-axes found from $\mathbf{L} = \mathsf{I}\boldsymbol\omega$.

Steady is not the same as stable. A real toss never starts exactly on an axis, and the small parts across it feed on the large one through the products. Do they stay small? @fig:rgd-opening gave the answer for one toss. It was made by stepping @eq:rgd-euler forward in time with $\boldsymbol\tau = \mathbf{0}$, from $\boldsymbol\omega = (0.10, 10, 0.10)\,\unit{rad/s}$. @sec:rgd-intermediate-axis finds the answer for every toss.

## Two quantities that stay the same

Multiply each equation of @eq:rgd-euler by its own $\omega_i$ and add the three. On the left stands the rate of change of $\tfrac12\sum I_i\omega_i^2$, the kinetic energy of @eq:rgd-principal. On the right the products give $(I_2 - I_3 + I_3 - I_1 + I_1 - I_2)\,\omega_1\omega_2\omega_3 = 0$. The torques are left:

$$ \frac{\mathrm{d}K}{\mathrm{d}t} = \boldsymbol\omega\cdot\boldsymbol\tau , \qquad \frac{\mathrm{d}}{\mathrm{d}t}\Bigl(\tfrac12L^2\Bigr) = \mathbf{L}\cdot\boldsymbol\tau . $$ {#eq:rgd-conserved}

The second comes the same way. Multiply each equation by $L_i = I_i\omega_i$ instead. The products now give $\bigl(I_1(I_2 - I_3) + I_2(I_3 - I_1) + I_3(I_1 - I_2)\bigr)\,\omega_1\omega_2\omega_3$, and the six terms cancel in pairs.

The first rule says that a torque does work at the rate $\boldsymbol\omega\cdot\boldsymbol\tau$. With no torque both rates are zero. So Euler's equations keep $\mathbf{L}$ on the sphere and on the energy ellipsoid of @sec:rgd-kinetic-energy. Their solutions run along the crossing curves of @fig:rgd-ellipsoid, as @fig:rgd-euler (b) shows for the phone.

A free body keeps more than these two numbers. Its $\mathbf{L}$ is fixed in the room, which is three numbers, but the body axes can show only its length. The direction of $\mathbf{L}$ fixes how the body turns in the room, which is the part of the motion that @eq:rgd-euler leaves out.

The two rules also make a good test of any computer solution. The opening toss was stepped with a time step of \qty{1}{ms} for \qty{6}{s}. Over that time $K$ and $L^2$ changed by less than one part in $10^{10}$, so the steps were small enough.

::: check chk:rgd-euler-equations
1. Write the first of Euler's equations for a free body with $I_2 = I_3$. What can you say about $\omega_1$?
2. A body spins with $\boldsymbol\omega = (3, 4, 0)\,\unit{rad/s}$, and $I_1 = 1$, $I_2 = 2$, $I_3 = 4$ in units of \unit{kg m^2}. No torque acts. Find $\dot\omega_3$.
3. A torque always at right angles to $\boldsymbol\omega$ acts on a body. Which of $K$ and $L$ stays the same?
:::
