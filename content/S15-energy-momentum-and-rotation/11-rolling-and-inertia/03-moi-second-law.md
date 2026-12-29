---
title: The second law for turning
---

Wind a string round a wheel, hang a small mass from its end, and let go. The mass falls, but much more slowly than a dropped stone. At the same time, the wheel turns faster and faster. How much more slowly does the mass fall? The answer needs one law that links a net torque to the angular acceleration it gives.

## Torque and angular acceleration

@sec:moi-mass-and-place pushed one small body on a light rod and found $\alpha = \tau/(m r^2)$. A real wheel is made of many small pieces at many distances from the axis. Each piece obeys the same reasoning, and all the pieces share one angular acceleration, as in @sec:rot-angular-acceleration. The pieces also push and pull on each other. These inner forces come in pairs of equal size and opposite direction along one line, by the third law (@sec:trd-systems), so their torques cancel. Only the torques of outside forces are left. Add up the pieces, and the sum of their $m r^2$ is the moment of inertia of @eq:moi-sum. So the net torque on a body and its angular acceleration are linked by
$$ \tau_\text{net} = I\alpha . $$ {#eq:moi-second-law}

This is **Newton's second law for rotation** [@urone2022, Section 10.3; @ling2016, Section 10.7]. The net torque $\tau_\text{net}$ is the sum of the torques of all outside forces, as in @sec:trq-balance, with counterclockwise torques positive. The law holds for a rigid body that turns about a fixed axis, when $I$ and the torques are taken about that same axis. A net torque of \qty{0.30}{N m} on a wheel with $I = \qty{0.060}{kg m^2}$ gives $\alpha = \qty{5.0}{rad/s^2}$.

Compare S14's law for a push, @eq:snd-second-law, $F_\text{net} = m a$, in @sec:snd-law. The net force gives the acceleration, and the mass says how hard the body is to speed up. In the same way, the net torque gives the angular acceleration. The moment of inertia says how hard the body is to turn faster, @tbl:moi-twins. The same torque gives half the angular acceleration to a body with twice the moment of inertia. When the net torque is zero, $\alpha = 0$, and the body keeps its angular velocity. A body at rest stays at rest, which is the balance of @eq:trq-torque-balance.

| a push along a line | a turn about a fixed axis |
| --- | --- |
| force $F$, in N | torque $\tau$, in N m |
| mass $m$, in kg | moment of inertia $I$, in kg m² |
| acceleration $a$, in m/s² | angular acceleration $\alpha$, in rad/s² |
| $F_\text{net} = m a$ | $\tau_\text{net} = I\alpha$ |

: The second law for a push and its twin for a turn. Compare @tbl:rot-twins. {#tbl:moi-twins}

## A wheel and a hanging mass

Take a wheel that is a solid disc of mass $M$ and radius $R$, on a fixed axle with no friction. A light string is wound on its rim, and a mass $m$ hangs from the free end, @fig:moi-pulley. The Atwood machine of @sec:nla-atwood had a light pulley that needed no torque to turn. This wheel has mass, so the string must make it turn faster. Treat the two bodies apart, each with its own free-body diagram, and link them through the string.

The mass has two forces on it: its weight $m g$ down and the tension $F_T$ of the string up, as in @sec:spr-tension. It speeds up downward, so take down as positive. By @eq:snd-second-law,
$$ m g - F_T = m a . $$

What does the string do to the wheel? The wheel has three forces on it. The tension $F_T$ pulls down at the rim. Its weight $M g$ acts down at the centre, and the axle pushes up at the centre with a force $F_A$. The weight and the push of the axle act at the axis, so their torques are zero. The string leaves the rim along a tangent, so the tension has the lever arm $R$, by @eq:trq-torque. By @eq:moi-second-law,
$$ F_T R = I\alpha . $$

The string does not slip or stretch. So the mass moves as far as a point of the rim. Its acceleration is the tangential acceleration of the rim, $a = \alpha R$, by @eq:rot-tangential. Put $\alpha = a/R$ into the equation of the wheel, and $F_T = (I/R^2)\,a$. Add this to the equation of the mass, and $m g = (m + I/R^2)\,a$, so
$$ a = \frac{m g}{m + I/R^2} . $$ {#eq:moi-pulley}

The quantity $I/R^2$ has the unit of mass. It acts as an extra mass that the weight must also speed up, though only $m g$ pulls. Three checks show that the result makes sense. A light wheel, with $I \to 0$, gives $a = g$, as in free fall. As $I$ grows without limit, $a \to 0$, and the mass hardly moves. And $F_T = m g - m a$ is less than $m g$ while the mass speeds up. The net force on the mass points down.

::: figure fig:moi-pulley {fig=s15-11-pulley width=0.9 interactive=moi-pulley}
A mass of 0.20 kg hangs from a string wound on a solid disc of 1.0 kg and radius 0.10 m. (a) The mass speeds up downward, and the wheel turns faster. (b) The forces on the mass, to scale. (c) The forces on the wheel, not to scale: the tension at the rim, the weight and the push of the axle at the centre.
:::

::: example ex:moi-pulley (A mass that falls from a wheel)
A mass of \qty{0.20}{kg} hangs from a light string wound on a solid disc of \qty{1.0}{kg} and radius \qty{0.10}{m}, on a fixed axle with no friction, @fig:moi-pulley. Find the acceleration of the mass, the tension in the string and the angular acceleration of the wheel.

Inputs: $m = \qty{0.20}{kg}$; $M = \qty{1.0}{kg}$; $R = \qty{0.10}{m}$; a solid disc has $I = \frac{1}{2} M R^2$, by @tbl:moi-shapes.

Estimate: $I/R^2$ is half of $M$, about \qty{0.5}{kg}. So $a$ is $g$ times $0.2/0.7$, about a third of 10, or \qty{3}{m/s^2}.

*The wheel.* The moment of inertia and the extra mass are
$$ I = \frac{1}{2} M R^2 = \frac{1}{2} \times \qty{1.0}{kg} \times (\qty{0.10}{m})^2 = \qty{0.0050}{kg m^2} , \qquad \frac{I}{R^2} = \qty{0.50}{kg} . $$

*The acceleration.* By @eq:moi-pulley,
$$ a = \frac{m g}{m + I/R^2} = \frac{\qty{0.20}{kg} \times \qty{9.81}{m/s^2}}{\qty{0.20}{kg} + \qty{0.50}{kg}} = \qty{2.803}{m/s^2} , $$
or \qty{2.80}{m/s^2} to three figures.

*The tension.* From the equation of the mass,
$$ F_T = m (g - a) = \qty{0.20}{kg} \times (\qty{9.81}{m/s^2} - \qty{2.803}{m/s^2}) = \qty{1.40}{N} . $$

*The angular acceleration.* By @eq:rot-tangential,
$$ \alpha = \frac{a}{R} = \frac{\qty{2.803}{m/s^2}}{\qty{0.10}{m}} = \qty{28}{rad/s^2} . $$

Units: $\mathrm{kg} \times (\mathrm{m/s^2})/\mathrm{kg} = \mathrm{m/s^2}$; $\mathrm{kg} \times \mathrm{m/s^2} = \mathrm{N}$; $(\mathrm{m/s^2})/\mathrm{m} = \mathrm{rad/s^2}$, since the radian is a ratio of two lengths.

Check: the equation of the wheel gives $F_T = (I/R^2)\,a = \qty{0.50}{kg} \times \qty{2.803}{m/s^2} = \qty{1.40}{N}$ too. The tension is less than the weight of the mass, $m g = \qty{1.96}{N}$, so the mass speeds up downward. With a light wheel, the mass would fall at \qty{9.81}{m/s^2}.
:::

The wheel itself does not move as a whole, so the forces on it add to zero. The push of the axle is $F_A = M g + F_T = \qty{9.81}{N} + \qty{1.40}{N} = \qty{11.2}{N}$, @fig:moi-pulley (c). It is larger than the weight of the wheel, because the axle also holds the string.

@fig:moi-pulley-a shows how the acceleration falls as the extra mass $I/R^2$ grows, for the same hanging mass. A wheel with $I/R^2 = \qty{0.20}{kg}$, equal to the hanging mass, halves the acceleration of free fall. In the moving version of @fig:moi-pulley, you can set the moment of inertia of the wheel and watch the acceleration change.

::: figure fig:moi-pulley-a {fig=s15-11-pulley-a width=0.6}
The acceleration of a hanging mass of 0.20 kg against the extra mass $I/R^2$ of the wheel. The dashed line is $g$, for a light wheel. The point marks the disc of the example, at 0.50 kg and 2.80 m/s².
:::

The law $\tau_\text{net} = I\alpha$ gives the angular acceleration of any rigid body on a fixed axis, once its moment of inertia is known. A wheel that rolls along the ground has no fixed axis, and @sec:moi-rolling treats it with energy instead. Chapter 12 builds on the same moment of inertia, for the angular momentum $L = I\omega$ of a turning body.

::: check chk:moi-second-law
1. A net torque of \qty{0.60}{N m} acts on a wheel with $I = \qty{0.040}{kg m^2}$. Find its angular acceleration.
2. The same torque acts on a wheel with twice that moment of inertia. Find its angular acceleration.
3. A grinding wheel is a solid disc of \qty{2.0}{kg} and radius \qty{0.10}{m}. Friction at its axle gives a torque of \qty{0.050}{N m} against its turn. Find $I$ and the angular acceleration.
4. Explain in one sentence why the tension in the string is less than $m g$ while the mass of @ex:moi-pulley falls.
5. The disc of @ex:moi-pulley is swapped for a ring of the same mass and radius. Find the new acceleration of the mass. Is it larger or smaller?
:::
