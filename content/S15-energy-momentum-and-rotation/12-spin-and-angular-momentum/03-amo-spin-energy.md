---
title: Energy in a spin
---

In @ex:amo-skater, the skater pulled the arms in and then turned 3.5 times faster, with the same angular momentum. It is the same body, but it now turns much faster. Nothing outside pushed on the skater, and the ice gave almost no grip. This section finds the kinetic energy of the spin before and after the pull, and the place where any new energy comes from.

## Kinetic energy at a fixed angular momentum

A body that turns about a fixed axis has the rotational kinetic energy of @eq:moi-krot. By @eq:amo-l, its angular velocity is $\omega = L/I$. Put this into @eq:moi-krot:
$$ K_\text{rot} = \frac{1}{2} I\omega^2 = \frac{1}{2} I \left(\frac{L}{I}\right)^2 = \frac{L^2}{2I} . $$ {#eq:amo-krot}
Here $I$ and $L$ are taken about the same axis.

With no outside net torque, $L$ stays the same, by @eq:amo-conservation. Then the top of the fraction in @eq:amo-krot stays the same, and only $I$ at the bottom changes. When $I$ falls by some factor, $K_\text{rot}$ grows by the same factor. So the angular momentum is conserved, but the rotational kinetic energy is not. Chapter 7 found a split of the same kind: in a sticky collision the momentum stayed the same, and kinetic energy was lost, @sec:mom-sticky. In the spin, kinetic energy is gained.

::: example ex:amo-skater-energy (The energy of the skater)
The skater of @ex:amo-skater pulls the arms in, with no outside net torque about the axis of the spin. Find the rotational kinetic energy with the arms out and with the arms in.

Inputs: $I_1 = \qty{3.5}{kg m^2}$ and $I_2 = \qty{1.0}{kg m^2}$, round values for a skater, an estimate; $L = \qty{22.0}{kg m^2/s}$, from @ex:amo-skater.

Estimate: $\omega_1$ is about \qty{6}{rad/s}, so $K_1$ is about $\frac{1}{2} \times 3.5 \times 6^2$, or about \qty{60}{J}. With $L$ fixed, $K_\text{rot}$ grows 3.5 times, to about \qty{220}{J}.

*Arms out.* By @eq:amo-krot,
$$ K_1 = \frac{L^2}{2 I_1} = \frac{(\qty{22.0}{kg m^2/s})^2}{2 \times \qty{3.5}{kg m^2}} = \qty{69.1}{J} . $$

*Arms in.* With the same $L$,
$$ K_2 = \frac{L^2}{2 I_2} = \frac{(\qty{22.0}{kg m^2/s})^2}{2 \times \qty{1.0}{kg m^2}} = \qty{242}{J} . $$

*The gain.* The skater gains $K_2 - K_1 = \qty{242}{J} - \qty{69.1}{J} = \qty{173}{J}$, and $K_2/K_1 = 3.50$.

Units: $(\mathrm{kg\,m^2/s})^2$ divided by $\mathrm{kg\,m^2}$ gives $\mathrm{kg\,m^2/s^2}$, which is $\mathrm{N\,m}$, or $\mathrm{J}$, by @eq:wrk-joule.

Check: @eq:moi-krot with $\omega_2 = \qty{22.0}{rad/s}$ gives $\frac{1}{2} \times \qty{1.0}{kg m^2} \times (\qty{22.0}{rad/s})^2 = \qty{242}{J}$ too. The ratio 3.50 equals $I_1/I_2$. If the skater kept the same shape, $I$ and $K_\text{rot}$ would not change.
:::

@fig:amo-skater sets the four quantities side by side. The two bars of $L$ have the same length, while the bars of $\omega$ and $K_\text{rot}$ grow 3.5 times. In the moving version, you pull the arms in and out, and $I$, $\omega$, $L$ and $K_\text{rot}$ change with them.

::: figure fig:amo-skater {fig=s15-12-skater width=0.9 interactive=amo-skater}
The skater of @ex:amo-skater-energy seen from above, (a) with the arms out and (b) with the arms in, with bars of $I$, $\omega$, $L$ and $K_\text{rot}$ under each drawing. Look at the bars of $L$: they are the same. The bars of $\omega$ and $K_\text{rot}$ grow by the factor by which the bar of $I$ shrinks.
:::

## The work of the arms

Where does the extra \qty{173}{J} come from? Nothing outside does work on the skater, so the energy must come from inside the body. The pull of the arms is an internal force, so it gives no net torque and cannot change $L$, @sec:amo-conservation. An internal force can still do work, though, and work changes the kinetic energy, by @eq:kpe-work-energy.

Look at one hand. While the skater spins, the hand goes round on a circle, and the arm must pull it toward the axis to keep it there. The skater feels this pull as a tug in the shoulder. To bring the arms in, the muscles pull harder, and each hand moves inward while it goes round. Its path becomes a spiral, @fig:amo-arms-work. The velocity of the hand now has a part toward the axis, along the pull. So the angle between the pull and the motion is less than 90°, and the pull does positive work, by @eq:wrk-angle. The muscles supply this work from the energy that the body stores, and it becomes the extra rotational kinetic energy.

::: figure fig:amo-arms-work {fig=s15-12-arms-work width=0.55}
One hand of the skater seen from above while the arm pulls it in, not to scale. The hand goes round the axis and moves inward along a spiral. Look at the angle between the pull of the arm, toward the axis, and the velocity $v$ of the hand: it is less than 90°.
:::

When the skater lets the arms out again, each hand moves outward while the arm still pulls it toward the axis. The angle between the pull and the motion is now more than 90°, so the pull does negative work. The skater holds the arms back as they swing out, and the muscles take the energy in and turn it into heat. The spin slows down, and $K_\text{rot}$ falls back toward \qty{69.1}{J}.

This answers the Predict of the opening. The skater gains kinetic energy when the arms come in, \qty{173}{J} in @ex:amo-skater-energy, so the energy grows 3.5 times. The angular momentum stays the same, because the pull of the arms gives no outside torque. The kinetic energy grows, because the same pull does positive work, and the muscles supply that energy. So a conserved angular momentum does not mean a conserved kinetic energy.

::: check chk:amo-spin-energy
1. A wheel has an angular momentum of \qty{2.0}{kg m^2/s} and a moment of inertia of \qty{0.40}{kg m^2}. Find its rotational kinetic energy.
2. With no outside torque, a body changes its shape, and its moment of inertia falls from \qty{4.0}{kg m^2} to \qty{2.0}{kg m^2}. By what factor does its rotational kinetic energy change?
3. Two wheels have the same angular momentum. Wheel A has twice the moment of inertia of wheel B. Which wheel has more rotational kinetic energy, and how many times more?
4. The pull of the arms of a skater cannot change the angular momentum of the skater, but it changes the kinetic energy. Say why.
5. A skater with the arms in has \qty{100}{J} of rotational kinetic energy. The skater lets the arms out, and the moment of inertia becomes three times larger. Find the new rotational kinetic energy and the work of the pull of the arms.
:::
