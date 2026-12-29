---
title: The milestone check
---

The milestone of this book is a choice. Before you solve a problem of mechanics, you choose between forces, energy, momentum and torque, and you say why. @sec:cen-choosing asked the question first, for forces and energy. This page gives three problems, one for energy, one for momentum and one for angular momentum. Each solution starts with the choice and its reason, and each ends with a check of what the other choice would give. Make the choice on paper before you read it. If a step is difficult, read the section in brackets again.

Three questions decide the choice. Does the problem ask for a time, or only for a speed at a place? Do you know the forces at every moment, or only at the start and the end? And for the system that you choose, which quantity stays the same, and under which condition?

## A speed after a curved slide

::: example ex:s15-ms-slide (A curved water slide)
A child of \qty{25}{kg} starts down a curved water slide at \qty{1.0}{m/s}. The bottom of the slide is \qty{3.2}{m} lower than the top. The water makes friction too small to count. Find the speed of the child at the bottom.

*The choice.* Energy. The slide curves, so the normal force changes its size and its direction all the way down. With forces you would need the shape of the slide at every point, and the problem does not give it. Energy needs only the change of height. The normal force does no work, because it is always perpendicular to the motion. So for the system of the child and the Earth, with no friction, the mechanical energy stays the same (@sec:cen-mechanical-energy).

Inputs: $m = \qty{25}{kg}$; $v_0 = \qty{1.0}{m/s}$; $h = \qty{3.2}{m}$; $g = \const{g}$.

Estimate: take \qty{10}{m/s^2} for the gravitational field and \qty{3}{m} for the drop. Twice their product is \qty{60}{m^2/s^2}, and the start speed adds little, so the speed at the bottom is about \qty{8}{m/s}.

*The energy.* The kinetic energy at the bottom is the kinetic energy at the top plus the loss of gravitational potential energy: $\tfrac12 m v^2 = \tfrac12 m v_0^2 + m g h$. The mass cancels, so
$$ v = \sqrt{v_0^2 + 2 g h} = \sqrt{(\qty{1.0}{m/s})^2 + 2 \times \const{g} \times \qty{3.2}{m}} = \sqrt{\qty{63.784}{m^2/s^2}} = \qty{7.9865}{m/s} \approx \qty{8.0}{m/s} . $$

Units: $\mathrm{m/s^2}$ times a metre is $\mathrm{m^2/s^2}$, and its square root is a speed in m/s.

Check: the result is close to the estimate. On a dry slide the same child reaches only \qty{6.0}{m/s}. Then the energy at the top, $\qty{12.5}{J} + \qty{784.8}{J} = \qty{797.3}{J}$, is more than the kinetic energy at the bottom, \qty{450}{J}. Friction turned the difference, \qty{347.3}{J} or about \qty{350}{J}, into thermal energy $E_\text{th}$ (@sec:cen-friction). Forces could give neither speed without the shape of the slide.
:::

## A speed after a collision

::: example ex:s15-ms-carts (Two carts that stick)
A cart of \qty{3.0}{kg} rolls at \qty{4.0}{m/s} along a level track and hits a cart of \qty{2.0}{kg} at rest. The two carts stick together. Friction is too small to count. Find their speed just after the collision, and the kinetic energy that the collision turns into other forms.

*The choice.* Momentum. The force between the carts lasts a few milliseconds and changes all the time, and nobody knows it. Momentum does not need it. Take the two carts as the system. By the third law, the forces that they exert on each other are equal and opposite, so they cancel in the sum. The weight and the normal force balance, and friction is too small to count. With no net outside force, the total momentum stays the same (@sec:mom-sticky). Energy is the wrong choice for the speed: when bodies stick, the kinetic energy does not stay the same.

Inputs: $m_1 = \qty{3.0}{kg}$; $v_1 = \qty{4.0}{m/s}$; $m_2 = \qty{2.0}{kg}$; $v_2 = 0$. Take the first direction of motion as positive.

Estimate: the same momentum is shared by \qty{5}{kg} instead of \qty{3}{kg}, so the speed is three fifths of \qty{4}{m/s}, a little more than \qty{2}{m/s}.

*The momentum.* Before the collision, $p = m_1 v_1 = \qty{3.0}{kg} \times \qty{4.0}{m/s} = \qty{12}{kg m/s}$. After it, the carts move together, so
$$ v = \frac{m_1 v_1}{m_1 + m_2} = \frac{\qty{12}{kg m/s}}{\qty{5.0}{kg}} = \qty{2.4}{m/s} . $$

*The energy.* Before the collision, $K = \tfrac12 \times \qty{3.0}{kg} \times (\qty{4.0}{m/s})^2 = \qty{24}{J}$. After it, $K = \tfrac12 \times \qty{5.0}{kg} \times (\qty{2.4}{m/s})^2 = \qty{14.4}{J}$. So the collision turns \qty{9.6}{J}, two fifths of the kinetic energy, into thermal energy, sound and the work that squashes the sticky pads.

Units: kg m/s divided by kg is m/s, and kg times $\mathrm{m^2/s^2}$ is J.

Check: the speed after is between zero and \qty{4.0}{m/s}, and the carts move on in the first direction. Now try energy for the speed. If the kinetic energy stayed \qty{24}{J}, the carts would move at $\sqrt{2 \times \qty{24}{J}/\qty{5.0}{kg}} = \qty{3.10}{m/s}$. Their momentum would then be \qty{15.5}{kg m/s}, more than the \qty{12}{kg m/s} that they had. No outside force gave them that, so the energy answer is wrong.
:::

## A spin that speeds up

::: example ex:s15-ms-chair (Arms in on a swivel chair)
A student sits on a swivel chair with a bottle in each hand and the arms held out. A helper starts the chair at \qty{2.0}{rad/s}, one turn in about \qty{3.1}{s}, and steps back. The moment of inertia of the student, the bottles and the chair about the axis is \qty{3.6}{kg m^2}. The student pulls the arms in, and the moment of inertia falls to \qty{2.4}{kg m^2}. Find the new angular velocity.

*The choice.* Angular momentum. The arms pull the bottles in with forces that change as they move, and nobody knows them. They are inside the system of the student, the bottles and the chair, so they cannot change its angular momentum. The bearing of the chair turns freely, so the outside forces have no torque about the axis. With no net outside torque, the angular momentum about the axis stays the same (@sec:amo-conservation). Energy is the wrong choice: the muscles of the arms do work, so the kinetic energy grows.

Inputs: $I_1 = \qty{3.6}{kg m^2}$; $\omega_1 = \qty{2.0}{rad/s}$; $I_2 = \qty{2.4}{kg m^2}$. Take the sense of the turn as positive.

Estimate: the moment of inertia falls to two thirds, so the angular velocity grows by half, to about \qty{3}{rad/s}.

*The angular momentum.* Before, $L = I_1 \omega_1 = \qty{3.6}{kg m^2} \times \qty{2.0}{rad/s} = \qty{7.2}{kg m^2/s}$. After, $I_2 \omega_2 = L$, so
$$ \omega_2 = \frac{I_1 \omega_1}{I_2} = \frac{\qty{7.2}{kg m^2/s}}{\qty{2.4}{kg m^2}} = \qty{3.0}{rad/s} . $$
That is one turn in $2\pi/\qty{3.0}{rad/s} = \qty{2.09}{s}$, a little slower than the limit of one turn in \qty{2}{s} of the safety rules.

Units: $\mathrm{kg\,m^2/s}$ divided by $\mathrm{kg\,m^2}$ is $\mathrm{s^{-1}}$, the unit of rad/s.

Check: the result is the estimate. The kinetic energy grows from $\tfrac12 \times \qty{3.6}{kg m^2} \times (\qty{2.0}{rad/s})^2 = \qty{7.2}{J}$ to $\tfrac12 \times \qty{2.4}{kg m^2} \times (\qty{3.0}{rad/s})^2 = \qty{10.8}{J}$. The arms supply the \qty{3.6}{J}, as they pull the bottles in against their tendency to move on in a straight line (@sec:amo-spin-energy). If you kept the energy at \qty{7.2}{J} instead, you would get only \qty{2.45}{rad/s}, and the angular momentum would fall with no outside torque.
:::

## Check yourself

For each problem, choose forces, energy, momentum or torque, and say why. Do not solve it.

1. A stone is thrown from a cliff at \qty{12}{m/s}, at an angle above the horizontal, and falls into the sea \qty{20}{m} below. Find its speed when it reaches the water.
2. A skater pushes off from a wall and glides on the ice. Find the time until the skater stops.
3. A girl on skates throws a heavy ball forward while she stands still on the ice. Find her speed after the throw.
4. A painter stands on a plank that rests on two trestles. Find the force of each trestle on the plank.

Answers. 1. Energy: the problem asks for a speed at a height, the angle does not matter, and drag is small. 2. Forces: the problem asks for a time, so you need the acceleration from the friction force and the second law. Energy gives the distance to stop, but not the time. 3. Momentum: the push between the girl and the ball is not known, but it is inside the system, and the ice is smooth. 4. Torque and forces: the plank is at rest, so the torques about any axis balance, and so do the forces. Take the torques about one trestle, which leaves the force of the other trestle as the one unknown.
