---
title: Energy of systems
---

So far each body was a point, and the work of a force on it was the force times the displacement of the body. A person, a car or a sliding block is not a point. Its parts move relative to each other, and energy can hide inside it. This section splits the energy of a system into the part that shows in the motion of its centre of mass and the rest.

## The kinetic energy of a system

A system of particles of masses $m_i$ and velocities $\mathbf{v}_i$ has the total mass $M$ and the centre of mass $\mathbf{R}_\mathrm{cm}$, which moves with the velocity $\mathbf{v}_\mathrm{cm}$ (Chapter 5).

::: derivation der:k-cm-rel (The kinetic energy of a system)
Write the velocity of each particle as $\mathbf{v}_i = \mathbf{v}_\mathrm{cm} + \mathbf{v}_i'$, where $\mathbf{v}_i'$ is its velocity relative to the centre of mass. The relative velocities have $\sum_i m_i\mathbf{v}_i' = \mathbf{0}$, because the centre of mass does not move relative to itself. Then
$$ K = \sum_i \tfrac12 m_i \lvert\mathbf{v}_\mathrm{cm} + \mathbf{v}_i'\rvert^2 = \tfrac12 M v_\mathrm{cm}^2 + \mathbf{v}_\mathrm{cm}\cdot\sum_i m_i\mathbf{v}_i' + \sum_i \tfrac12 m_i v_i'^2 . $$
The middle term is zero. So
$$ K = K_\mathrm{cm} + K_\text{rel} , \qquad K_\mathrm{cm} = \tfrac12 M v_\mathrm{cm}^2 , \qquad K_\text{rel} = \sum_i \tfrac12 m_i v_i'^2 . $$ {#eq:k-cm-rel}
:::

The [kinetic energy of a system]{.idx key="kinetic energy!of a system"} is that of its whole mass moving with the centre of mass, plus the kinetic energy of the motion relative to the centre of mass. @fig:km-and-krel shows the split for two carts.

::: figure fig:km-and-krel {fig=m1-06-km-and-krel width=1}
(a) A cart of \qty{1.0}{kg} moves at \qty{4.0}{m/s} toward a cart of \qty{3.0}{kg} at rest. The centre of mass moves at \qty{1.0}{m/s}. (b) The same carts seen from the centre of mass: they move toward each other at \qty{3.0}{m/s} and \qty{1.0}{m/s}. (c) The energy bars: the total $K = \qty{8.0}{J}$ splits into $K_\mathrm{cm} = \qty{2.0}{J}$ and $K_\text{rel} = \qty{6.0}{J}$.
:::

::: example ex:k-cm-rel (Two carts)
A cart of \qty{1.0}{kg} moves at \qty{4.0}{m/s} on a straight track toward a cart of \qty{3.0}{kg} at rest, as in @fig:km-and-krel. Find $K$, $K_\mathrm{cm}$ and $K_\text{rel}$.

*Solution.* $K = \tfrac12 \times 1.0 \times 4.0^2\,\mathrm{J} = \qty{8.0}{J}$. The centre of mass moves at $v_\mathrm{cm} = (1.0 \times 4.0/4.0)\,\mathrm{m/s} = \qty{1.0}{m/s}$, so $K_\mathrm{cm} = \tfrac12 \times 4.0 \times 1.0^2\,\mathrm{J} = \qty{2.0}{J}$. Relative to the centre of mass the carts move at $+\qty{3.0}{m/s}$ and $-\qty{1.0}{m/s}$, so $K_\text{rel} = \tfrac12 \times 1.0 \times \qty{9.0}{J} + \tfrac12 \times 3.0 \times \qty{1.0}{J} = \qty{6.0}{J}$.

*Check.* $2.0 + 6.0 = 8.0$. No outside force acts along the track, so the momentum and $v_\mathrm{cm}$ stay the same in any collision of the carts, and so does $K_\mathrm{cm}$. A collision can turn at most $K_\text{rel}$, here \qty{6.0}{J}, into internal energy. Chapter 7 uses this.
:::

## The centre-of-mass equation

Chapter 5 gives the motion of the centre of mass: $M\,\mathrm{d}\mathbf{v}_\mathrm{cm}/\mathrm{d}t = \mathbf{F}_\text{ext}$, the sum of the outside forces. Take the dot product with $\mathbf{v}_\mathrm{cm}$ and integrate in time, as in @der:work-energy:

::: derivation der:cm-energy (The centre-of-mass equation)
$$ \Delta\left(\tfrac12 M v_\mathrm{cm}^2\right) = \int \mathbf{F}_\text{ext}\cdot\mathrm{d}\mathbf{R}_\mathrm{cm} . $$ {#eq:cm-energy}
:::

@eq:cm-energy looks like the work-energy theorem, but its right side is not the work of the outside forces. The work of a force uses the displacement of the point where the force acts. @eq:cm-energy uses the displacement of the centre of mass for every force. The two agree for a point body and for a rigid body that does not turn. For a person, a car with turning wheels or a block that rubs a floor, they differ.

## The person who jumps

A person crouches and jumps straight up, as in @fig:jumper-forces. The forces on the person are the weight and the normal force of the floor. While the person pushes, the normal force is larger than the weight, and the centre of mass speeds up. Yet the floor does no work on the person: its force acts on the soles of the feet, and the soles do not move while they touch the floor. Where does the kinetic energy come from? From inside. The muscles turn chemical energy into the kinetic energy of the body and into its potential energy.

::: figure fig:jumper-forces {fig=m1-06-jumper-forces width=1}
(a) The free-body diagram of a person who pushes off the floor: the weight $\mathbf{F}_g$ at the centre of mass and the normal force $\mathbf{F}_N$ on the feet. The feet do not move, so $\mathbf{F}_N$ does no work. (b) A model of the jump of @ex:jumper with a constant push of \qty{0.26}{s}: the normal force against time (top) and the speed of the centre of mass (bottom). A force plate gives a smooth hump in place of the step, with the same area above the line $mg$.
:::

::: example ex:jumper (A jump from a crouch)
A person of \qty{70}{kg} crouches, then pushes off. The centre of mass rises \qty{0.40}{m} while the feet push, and then \qty{0.50}{m} more in the air. Find the speed at take-off, the average normal force during the push and the energy that the muscles supply.

<!-- phb:allow N001 the text gives the mass m in words, as 70 kg, and \bar F_N is the unknown of the equation; they are not inputs with a qty value -->
*Solution.* After take-off only the weight acts, so $\tfrac12 v^2 = g \times \qty{0.50}{m}$ and $v = \qty{3.1}{m/s}$. Then $K_\mathrm{cm} = \tfrac12 \times 70 \times 3.13^2\,\mathrm{J} = \qty{343}{J}$. During the push the outside forces are $F_N$ up and $mg$ down. @eq:cm-energy over the \qty{0.40}{m} of the push gives $(\bar F_N - mg) \times \qty{0.40}{m} = \qty{343}{J}$, where $\bar F_N$ is the average of $F_N$ over that distance. So
$$ \bar F_N = mg + \frac{\qty{343}{J}}{\qty{0.40}{m}} = (687 + 858)\,\mathrm{N} = \qty{1.5}{kN} , $$
<!-- phb:allow N001 the text gives the mass m in words, as 70 kg; it is not an input with a qty value -->
2.25 times the weight. The floor does no work, so the muscles supply all the energy that the body gains up to the top of the jump: $mg \times \qty{0.90}{m} = \qty{618}{J}$, or \qty{0.62}{kJ}.

<!-- phb:allow N001 the text gives the mass m in words, as 70 kg; it is not an input with a qty value -->
*Check.* The answer does not depend on the shape of the push in time. A force plate under the feet gives $F_N(t)$, and the area of $F_N - mg$ against time is the momentum at take-off, $mv = \qty{219}{N s}$ (Chapter 5).
:::

## The energy of a system

The jump shows that a system can have energy that its centre of mass does not show. We collect it in one term.

::: definition def:internal-energy-of-a-system (Internal energy of a system)
The **internal energy of a system** is the energy of the random motion of its atoms, of the forces between them and of the chemical bonds of its molecules. We write it $E_\text{int}$.
:::

::: definition def:energy (Energy)
The **energy** of a system is the sum of the kinetic energy of its parts, the potential energy of the conservative forces between its parts, and its internal energy:
$$ E_\text{sys} = K + U + E_\text{int} . $$ {#eq:energy-of-system}
:::

Experiment after experiment, from [Joule's paddle wheel]{.idx} to the crash test of @lab:crash-pulse, gives the same result. The energy of a system changes only by the work of outside forces on it, and by [heat]{.idx} that flows in, which the volume T1 adds:
$$ \Delta E_\text{sys} = W_\text{ext} . $$ {#eq:energy-system-balance}
This is the [conservation of energy]{.idx}. Take the person and the Earth as the system of a jump. Then $W_\text{ext}$ is zero during the push, so $\Delta K + \Delta U = -\Delta E_\text{int}$. The chemical energy of the muscles falls by \qty{618}{J} and more, since the muscles also warm up.

## Where the energy of friction goes

A block of mass $M$ slides on a floor and stops after the distance $s$, as in @fig:friction-internal-energy. @eq:cm-energy gives the loss of its kinetic energy exactly: $\Delta(\tfrac12 Mv_\mathrm{cm}^2) = -F_{f,k} s$. Now take the system of the block and the floor. No outside force does work on it, because the floor is fixed and the weight and the normal force are at right angles to the motion. So by @eq:energy-system-balance the internal energy of the block and the floor together grows by $F_{f,k} s$, as @eq:energy-with-friction said.

::: figure fig:friction-internal-energy {fig=m1-06-friction-internal-energy width=1}
(a) A block slides on a rough floor and stops after the distance $s$. The friction $\mathbf{F}_{f,k}$ of the floor on the block and the equal and opposite force of the block on the floor act on the rough contact. (b) The energy bars before and after: the kinetic energy $K$ of the block becomes the internal energy of the block and the floor together. Mechanics does not tell how it splits between them (dashed line).
:::

How the energy $F_{f,k} s$ splits between the block and the floor is not a question that the centre-of-mass equation can answer. It depends on the contact of the two rough surfaces, on how fast heat flows in each material, and on the time. The volume T1 takes it up. A car that brakes is the same. The brakes turn the kinetic energy of the car into internal energy of the discs and the pads. The road gets almost none of it, because its force on the rolling tyres does no work.

::: check chk:energy-of-systems
1. A skater pushes off a wall and glides away. Does the wall do work on her? Where does her kinetic energy come from?
2. Two balls of \qty{2.0}{kg} move toward each other, each at \qty{3.0}{m/s}. What are $K_\mathrm{cm}$ and $K_\text{rel}$? What is the most energy that a collision of the two can turn into internal energy?
3. A person stands up from a chair. Which outside forces act on the person? Which of them does work?
4. A block slides down a rough ramp. Take the block, the ramp and the Earth as the system. What is $W_\text{ext}$, and which energies change?
:::
