---
title: Conservation
---

A diver leaves the board with a slow turn and the body straight. In the air, the diver pulls the knees to the chest and turns two or three times in a moment. Then the diver opens out again and enters the water straight, with almost no turn. In the air, the only outside force is the weight, if we leave out the air. The weight acts at the centre of gravity, which is the centre of mass, @sec:cmo-balance. So it gives no torque about an axis through that point. How can a body in the air change the rate of its turn?

## When no outside torque acts

Take a system of bodies, as Chapter 7 did for momentum. The parts of the system push and pull on each other with internal forces, @sec:trd-systems. By Newton's third law, two parts push on each other with equal and opposite forces along the same line. These two forces have the same lever arm about any axis, so their torques are equal and opposite. All the torques between parts of the system add to zero. So only an outside torque can change the total angular momentum of the system, by @eq:amo-torque.

With no outside net torque about an axis, $\Delta L = 0$. This is the **conservation of angular momentum** [@urone2022, Section 10.5; @ling2016, Chapter 11]. When no outside net torque acts on a system about an axis, its angular momentum about that axis stays the same. A body that changes its moment of inertia from $I_1$ to $I_2$ changes its angular velocity from $\omega_1$ to $\omega_2$, with
$$ I_1\omega_1 = I_2\omega_2 \qquad \text{(no outside net torque)} . $$ {#eq:amo-conservation}
The law sits beside the conservation of momentum of Chapter 7, @eq:mom-conservation. A closed system keeps its momentum, and a system with no outside net torque keeps its angular momentum.

The law holds even when the body changes its shape. The pull of the arms of a skater and the bend of the knees of a diver are internal forces. They can change $I$, but they cannot change $L$. When $I$ falls, $\omega$ grows by the same factor, so the product stays the same. This answers the question of the chapter. With the arms in, the mass of the arms is closer to the axis, so the moment of inertia of the skater is smaller. The angular momentum stays the same, so the angular velocity is larger.

A spin also needs no push to keep going. With no outside torque, a spin keeps its angular momentum, as a puck with no outside force keeps its momentum. Only an outside torque, such as the friction of the ice, can slow it.

## The skater

::: example ex:amo-skater (A skater pulls the arms in)
A skater spins on one skate with the arms out, then pulls the arms in to the chest. The skater turns counterclockwise, seen from above, and no outside net torque acts about the axis of the spin. Find the angular velocity with the arms in. The numbers are round values for a skater, an estimate.

Inputs: a moment of inertia of \qty{3.5}{kg m^2} with the arms out and \qty{1.0}{kg m^2} with the arms in; a start rate of 1.00 turn each second.

Estimate: the moment of inertia falls by a factor of 3.5, so the angular velocity grows by about the same factor. The skater goes from 1 turn to about 3.5 turns each second.

*The start.* One turn each second is $\omega_1 = 2\pi \times 1.00 = \qty{6.28}{rad/s}$, @eq:rot-period. By @eq:amo-l,
$$ L = I_1\omega_1 = \qty{3.5}{kg m^2} \times \qty{6.28}{rad/s} = \qty{22.0}{kg m^2/s} . $$

*The arms in.* By @eq:amo-conservation, $L$ stays the same:
$$ \omega_2 = \frac{L}{I_2} = \frac{\qty{22.0}{kg m^2/s}}{\qty{1.0}{kg m^2}} = \qty{22.0}{rad/s} , $$
or $22.0/(2\pi) = 3.50$ turns each second.

Units: $\mathrm{kg\,m^2/s}$ divided by $\mathrm{kg\,m^2}$ gives $\mathrm{1/s}$, which is rad/s for an angle in radians.

Check: $\omega_2/\omega_1 = 22.0/6.28 = 3.50$, the same as $I_1/I_2 = 3.5/1.0$. If the skater kept the same shape, $I_2 = I_1$, and the rate would not change. The moment of inertia cannot fall to zero, since the body has a width, so the rate cannot grow without limit.
:::

::: figure fig:amo-skater-curve {fig=s15-12-skater-curve width=0.7}
The angular velocity of the skater of @ex:amo-skater against the moment of inertia, with the angular momentum fixed at \qty{22.0}{kg m^2/s}. Look at how the point moves along the curve when the arms come in: $I$ falls, $\omega$ grows, and their product stays the same.
:::

Each point of the curve in @fig:amo-skater-curve has the same product $I\omega$. A skater who lets the arms out moves back up the curve and slows down again. The skater can repeat this many times in one spin.

How well does the condition hold on ice? The friction of the ice on the blade is small [@urone2022, Section 10.5], and the air presses on the body as it turns. Together they give a small outside torque against the turn. It changes $L$ only a little during the short pull, so @eq:amo-conservation works well for the pull. Over many turns, though, the same small torque takes away the angular momentum, and the spin slowly runs down.

## The diver and the cat

The diver of the opening uses the same law, @fig:amo-diver. A rough estimate with round values shows the size of the effect. Take a diver of \qty{60}{kg} and \qty{1.7}{m}. In the layout, with the body straight, treat the diver as a thin rod about its middle. Write $\ell$ for its length, since $L$ is now the angular momentum. By @tbl:moi-shapes, $I = \frac{1}{12} m \ell^2 = \frac{1}{12} \times \qty{60}{kg} \times (\qty{1.7}{m})^2 \approx \qty{14}{kg m^2}$. In the tuck, treat the diver as a solid ball of radius \qty{0.38}{m}, about the size of the tuck. Then $I = \frac{2}{5} m r^2 \approx \qty{3.5}{kg m^2}$. The tuck makes $I$ about four times smaller, so the turn is about four times faster. A layout turn of \qty{2}{rad/s} becomes about \qty{8}{rad/s}, more than one turn each second. Before the entry, the diver opens out, $I$ grows again, and the turn slows.

::: figure fig:amo-diver {fig=s15-12-diver width=0.85}
A diver in the air, with the axis of the turn through the middle of the body. (a) In the layout, much of the mass is far from the axis. (b) In the tuck, the mass is close to the axis. Look at the two moments of inertia of the estimate, and at the lengths of the arrows.
:::

The same law works on a swivel chair that turns freely. A person sits on it with a heavy bottle in each hand and the arms out, and turns slowly. When the person pulls the bottles in to the chest, $I$ falls and the chair turns faster. The bearing of the chair gives a small friction torque, so this spin also runs down after some turns.

A cat that falls upside down shows the law in a surprising form. It starts with no turn, so $L = 0$ about the long axis of its body. Nothing outside gives it a torque about that axis, but it still lands on its feet. The cat does not gain any angular momentum: $L$ is zero at the start, during the fall and at the end. The cat bends in the middle and turns its two halves in opposite directions. First it tucks its front legs in, which makes the $I$ of its front half small. At the same time it stretches its back legs out, which makes the $I$ of its back half large. The front half turns a long way, and the back half turns a short way in the opposite direction. The two angular momenta are equal and opposite, so they add to zero. Then the cat stretches its front legs and tucks its back legs, and the back half turns to follow. At the end, both halves face down, and the total angular momentum is still zero.

::: check chk:amo-conservation
1. A body turns at \qty{4.0}{rad/s} with a moment of inertia of \qty{2.0}{kg m^2}. With no outside torque, it changes its shape, and its moment of inertia falls to \qty{0.80}{kg m^2}. Find its new angular velocity.
2. A disc with $I = \qty{0.030}{kg m^2}$ turns at \qty{12}{rad/s} on a smooth axle. A second disc with $I = \qty{0.010}{kg m^2}$, at rest, drops onto it on the same axle, and the two turn together. Find their angular velocity.
3. A skater spins with the arms in and keeps that shape. Say why the spin still runs down after many turns.
4. A diver makes the moment of inertia three times smaller in the tuck. Find the factor by which the angular velocity changes, and state the condition you use.
5. A cat falls upside down with no turn and lands on its feet. Give its angular momentum at the landing, and say how it turned.
:::
