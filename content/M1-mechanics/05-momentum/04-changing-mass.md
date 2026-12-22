---
title: Systems with changing mass
---

A rocket throws away most of its mass in a few minutes. A [conveyor belt]{.idx} picks up sand, and an open cart fills with rain. Until now each body kept its mass, and these do not. The second law $\mathrm{d}\mathbf{p}/\mathrm{d}t = \mathbf{F}_\text{net}$ holds for a fixed set of particles. So when particles join a body or leave it, we must choose the set with care. A body that gains or loses mass while it moves is a **system with changing mass**. This section gives one method for all of them.

## Sand on a belt

Sand falls straight down from a hopper onto a belt, as in @fig:conveyor-belt. A motor keeps the belt at a constant speed $v$. Why does the motor need to push at all, when the belt does not speed up?

::: figure fig:conveyor-belt {fig=m1-05-conveyor-belt width=1}
Sand falls from a hopper onto a belt that runs at the speed $v$. Each grain lands with no horizontal velocity, and the belt must bring it up to $v$. In a time $\mathrm{d}t$ a mass $\dot{m}\,\mathrm{d}t$ lands, and the horizontal momentum of the system grows by $\dot{m} v\,\mathrm{d}t$. The force of the motor $F$ supplies it.
:::

The belt does not speed up, but the new sand does. So take as the system the belt, the sand on it, and the sand that lands on it in the next short time $\mathrm{d}t$. This is a [fixed set of particles]{.idx}, so @eq:system-momentum holds for it. Let sand land at the rate $\dot{m}$, in kilograms each second. In the time $\mathrm{d}t$ a mass $\dot{m}\,\mathrm{d}t$ goes from zero horizontal velocity to $v$. The rest of the system keeps its velocity. So the horizontal momentum of the system grows by $\dot{m} v\,\mathrm{d}t$. The only horizontal external force is the push $F$ of the motor through the rollers, so $F\,\mathrm{d}t = \dot{m} v\,\mathrm{d}t$, and
$$ F = \dot{m} v. $$ {#eq:belt-force}

::: example ex:conveyor-belt (The force on a conveyor belt)
Sand falls onto a belt at $\dot{m} = \qty{20}{kg/s}$, and the belt runs at $v = \qty{1.5}{m/s}$. By @eq:belt-force the motor must push with $F = (\qty{20}{kg/s})(\qty{1.5}{m/s}) = \qty{30}{N}$, on top of the force that runs the empty belt. The force does not depend on how much sand rides on the belt, only on the rate at which new sand arrives. The motor works at the rate $F v = \qty{45}{W}$. The energy of motion of the sand grows at only $\tfrac12\dot{m} v^2 = \qty{22.5}{W}$. The other half warms the sand and the belt, because each grain slides on the belt for a moment before it moves with it.
:::

## Rain into a cart

An open cart rolls on a smooth level track in a shower of rain, as in @fig:rain-cart. The rain falls straight down. Does the cart speed up, slow down, or keep its speed?

::: figure fig:rain-cart {fig=m1-05-rain-cart width=1}
Left: an open cart of $\qty{2.0}{kg}$ rolls at $\qty{0.50}{m/s}$ through vertical rain and collects $\qty{10}{g}$ of water each second. Right: its speed against time. The horizontal momentum $m v$ of the cart and its water stays the same, so the speed falls as the mass grows: to half when the cart holds its own mass of water.
:::

Take as the system the cart, the water in it, and the rain that falls into it in the next $\mathrm{d}t$. The rain brings no horizontal momentum, and the smooth track gives no horizontal force. So the horizontal momentum of the system stays the same: $m v = m_0 v_0$, where $m$ is the mass of the cart and its water. The cart slows down. Each new drop must be brought up to the speed of the cart, and the cart pays for it with its own speed. A cart of $\qty{2.0}{kg}$ at $\qty{0.50}{m/s}$ moves at $\qty{0.25}{m/s}$ when it holds $\qty{2.0}{kg}$ of water.

Now the rain stops, and the water drains out through a hole in the floor of the cart. The cart gets lighter, so you may expect it to speed up again. It does not. Each drop leaves the cart with the velocity of the cart, and it carries its own share of the momentum away. Nothing pushes on the cart horizontally, so nothing changes the velocity of the rest of it. The cart keeps its speed of $\qty{0.25}{m/s}$, while its mass falls.

## A formula that fails

It is tempting to take care of a changing mass with the product rule: $\mathbf{F} = \mathrm{d}(m\mathbf{v})/\mathrm{d}t = m\,\mathrm{d}\mathbf{v}/\mathrm{d}t + \mathbf{v}\,\mathrm{d}m/\mathrm{d}t$. Try it on the cart that drains. The horizontal force is zero and the speed does not change, but $v\,\mathrm{d}m/\mathrm{d}t$ is not zero. The formula gives the wrong answer.

The formula also gives different answers in different frames. In a frame that moves with the draining cart, the term $\mathbf{v}\,\mathrm{d}m/\mathrm{d}t$ is zero. In the frame of the track it is not. A law of motion must give the same forces in all inertial frames, so the formula cannot be a law. The fault is in the choice of the system. The law $\mathrm{d}\mathbf{p}/\mathrm{d}t = \mathbf{F}$ is a law for a fixed set of particles, and the cart is not a fixed set.

## The system at $t$ and at $t + \mathrm{d}t$

The right method is the one that we used for the sand and the rain. Follow one fixed set of particles from $t$ to $t + \mathrm{d}t$, as in @fig:system-t-and-t-dt.

::: figure fig:system-t-and-t-dt {fig=m1-05-system-t-and-t-dt width=1}
The method of the fixed system. At time $t$ (top) the dashed boundary holds the body, of mass $m$ and velocity $\mathbf{v}$, and the small mass $\mathrm{d}m$ that is about to join it, with velocity $\mathbf{w}$. At time $t + \mathrm{d}t$ (bottom) the same particles form one body of mass $m + \mathrm{d}m$ and velocity $\mathbf{v} + \mathrm{d}\mathbf{v}$. The external impulse $\mathbf{F}_\text{ext}\,\mathrm{d}t$ is the change of the momentum inside the boundary.
:::

::: derivation der:changing-mass (Motion of a system with changing mass)
A body of mass $m(t)$ moves with velocity $\mathbf{v}(t)$, and an external force $\mathbf{F}_\text{ext}$ acts on it. Mass joins the body at the rate $\mathrm{d}m/\mathrm{d}t$, with the velocity $\mathbf{w}$ an instant before it joins. Then
$$ m\frac{\mathrm{d}\mathbf{v}}{\mathrm{d}t} = \mathbf{F}_\text{ext} + (\mathbf{w} - \mathbf{v})\frac{\mathrm{d}m}{\mathrm{d}t}. $$ {#eq:changing-mass}
The same holds when mass leaves the body: then $\mathrm{d}m/\mathrm{d}t < 0$, and $\mathbf{w}$ is the velocity of the mass an instant after it leaves.
:::

::: proof
At time $t$ the fixed set holds the body and the small mass $\mathrm{d}m$, so its momentum is $m\mathbf{v} + \mathrm{d}m\,\mathbf{w}$. At time $t + \mathrm{d}t$ the same particles form one body, with the momentum $(m + \mathrm{d}m)(\mathbf{v} + \mathrm{d}\mathbf{v})$. By @eq:system-momentum the change is $\mathbf{F}_\text{ext}\,\mathrm{d}t$:
$$ (m + \mathrm{d}m)(\mathbf{v} + \mathrm{d}\mathbf{v}) - m\mathbf{v} - \mathrm{d}m\,\mathbf{w} = \mathbf{F}_\text{ext}\,\mathrm{d}t. $$
Multiply out. The product $\mathrm{d}m\,\mathrm{d}\mathbf{v}$ is small of the second order, and it drops out when $\mathrm{d}t \to 0$. What is left is $m\,\mathrm{d}\mathbf{v} + (\mathbf{v} - \mathbf{w})\,\mathrm{d}m = \mathbf{F}_\text{ext}\,\mathrm{d}t$. Divide by $\mathrm{d}t$. When mass leaves, the fixed set at $t$ is the body of mass $m$, and at $t + \mathrm{d}t$ it is the body of mass $m + \mathrm{d}m$ and the piece of mass $-\mathrm{d}m$ with velocity $\mathbf{w}$. The same algebra gives the same result.
:::

Only the difference $\mathbf{w} - \mathbf{v}$ enters @eq:changing-mass. This is the velocity of the new mass relative to the body, and it is the same in all inertial frames. So @eq:changing-mass gives the same forces in all of them, as a law must. The formula of the last part is the special case $\mathbf{w} = \mathbf{0}$: it holds only when the mass joins or leaves at rest in the frame we use.

Check the three examples. For the belt, $\mathbf{v}$ is constant and $w = 0$, so $0 = F - v\dot{m}$, which is @eq:belt-force. For the rain, $F_\text{ext} = 0$ and $w = 0$ along the track, so $m\,\mathrm{d}v/\mathrm{d}t = -v\,\mathrm{d}m/\mathrm{d}t$, which says that $m v$ is constant. For the draining cart, $\mathbf{w} = \mathbf{v}$, so $m\,\mathrm{d}\mathbf{v}/\mathrm{d}t = \mathbf{0}$. The next section applies @eq:changing-mass to the most important case: a rocket, which throws its mass backward at high speed.
