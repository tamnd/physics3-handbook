---
title: Using the second law
---

The second law, @eq:snd-second-law, links the net force on one body to its acceleration. A problem gives some of the forces and asks for the motion, or it gives the motion and asks for a force. One method in five steps solves both kinds, and this section shows it on four bodies: a car, a sprinter, a skater and a sled.

## The method in five steps

@fig:snd-method shows the five steps for a box that a person pushes along a floor.

1. *One body.* Say which body you study. Only the forces on this body go into the sum; a force that the body exerts on something else does not (@sec:inr-force).
2. *Its forces.* Find every force on the body, and name each one by the body that exerts it. Examples are the push of the hand, the friction of the floor, the weight (the pull of the Earth) and the push of the floor. Each thing that touches the body can push or pull on it. Draw each force as an arrow from the body.
3. *An axis.* Choose a line for the motion and a positive direction along it. A force in the positive direction gets a plus sign, and a force the other way gets a minus sign.
4. *The sum.* Add the signed forces along the axis to get the net force, $F_\text{net} = F_1 + F_2 + \dots$, as in @eq:inr-net-line. Forces at right angles to the axis do not go into this sum. For a body that stays on a level floor, the forces up and down balance.
5. *Solve.* Write $F_\text{net} = m a$ and solve it for the unknown. Check the unit and the sign of the answer, and ask if its size makes sense.

The law holds in an inertial frame (@sec:inr-frames), and in this section the frame is the ground, which is inertial to a good approximation. Chapter 8 turns step 2 into a full free-body diagram.

::: figure fig:snd-method {fig=s14-07-method width=1}
The five steps for a box that a person pushes along a floor. (1) The box is the one body. (2) The four forces on the box, each named by the body that exerts it. (3) An axis along the floor, with the forces along it signed plus or minus. (4) The two forces along the axis, head to tail, give the net force. (5) The acceleration points the same way as the net force, and its size is $F_\text{net}/m$.
:::

## A car that speeds up

::: example ex:snd-car (A car that speeds up)
The car of @ex:inr-car has a mass $m = \qty{1300}{kg}$. It drives at a steady \qty{100}{km/h}, with a drag of the air of \qty{320}{N} and a rolling resistance of \qty{130}{N}. The driver presses the pedal, and the forward push of the road on the tyres grows to \qty{1750}{N} (made-up values). Find the acceleration of the car, and the time it needs to reach \qty{110}{km/h} if the forces stay the same.

*One body:* the car (@fig:snd-car). *Its forces:* the forward push of the road, the drag of the air, the rolling resistance, the weight and the upward push of the road. *An axis:* along the road, positive forward. The car stays on the road, so its weight and the push of the road up balance.

*The sum:* $F_\text{net} = \qty{1750}{N} - \qty{320}{N} - \qty{130}{N} = \qty{1300}{N}$.

*Solve:* $a = F_\text{net}/m = \qty{1300}{N} / \qty{1300}{kg} = \qty{1.00}{m/s^2}$, forward. The change of speed is $\qty{110}{km/h} - \qty{100}{km/h} = \qty{10}{km/h} = \qty{2.78}{m/s}$. By @eq:acc-definition, the time is $\Delta t = \Delta v / a = \qty{2.78}{m/s} / \qty{1.00}{m/s^2} = \qty{2.78}{s}$.

Check: a newton is a $\mathrm{kg\,m/s^2}$ (@sec:snd-law), so newtons divided by kilograms give $\mathrm{m/s^2}$. The answer is positive, so the acceleration points forward, the same way as the net force.
:::

::: figure fig:snd-car {fig=s14-07-car width=1}
The car of @ex:snd-car. (a) The car on the road, with its velocity (open arrow) and its acceleration (thin arrow). (b) The forces on the car. The three forces along the road are to scale; the weight and the push of the road up are equal and not to scale. (c) The three forces along the road head to tail, and the net force.
:::

A real car takes a little longer than \qty{2.78}{s}, because the drag of the air grows with the speed (Chapter 11). At \qty{110}{km/h} it is about \qty{390}{N}, so the net force and the acceleration fall a little as the car speeds up.

## Bolt at the start

The second law also works in the other direction: from a measured motion it gives the net force. In the 100 m final in Berlin in 2009, Usain Bolt pushed off from the blocks \qty{0.146}{s} after the gun. He passed the 10 m mark \qty{1.88}{s} after the gun [@graubner2011], and these are the data of @sec:msr-graphs.

::: example ex:snd-bolt (The net force on Bolt at the start)
Take Bolt's mass as $m = \qty{94}{kg}$ (an estimate; the data set does not give his mass). Assume that his acceleration was constant over the first 10 m. Find this acceleration and the net force on him.

*One body:* Bolt. *Its forces:* along the track, the forward push of the track on his feet (friction, Chapter 10) and the backward drag of the air. The drag is small at these speeds (Chapter 11). Up and down, his weight and the push of the track up. *An axis:* along the track, positive forward.

Bolt did not move during his reaction time. So his motion started at the push, and the time for the first 10 m is $t = \qty{1.88}{s} - \qty{0.146}{s} = \qty{1.734}{s}$. He started from rest, so @eq:acc-x with $v_0 = 0$ gives $\Delta x = \frac{1}{2} a t^2$, and
$$ a = \frac{2\,\Delta x}{t^2} = \frac{2 \times \qty{10}{m}}{(\qty{1.734}{s})^2} = \qty{6.65}{m/s^2}. $$

*Solve:* $F_\text{net} = m a = \qty{94}{kg} \times \qty{6.65}{m/s^2} = \qty{625}{N}$, forward.

Check: with the time from the gun, \qty{1.88}{s}, the same steps give \qty{5.66}{m/s^2} and \qty{532}{N}, about 15 % less. That answer is wrong, because the reaction time is part of the race but not part of the motion.
:::

Was the acceleration constant? With $a = \qty{6.65}{m/s^2}$ for \qty{1.734}{s}, Bolt would pass 10 m at $\qty{6.65}{m/s^2} \times \qty{1.734}{s} = \qty{11.5}{m/s}$. But the next 10 m took him \qty{1.00}{s}, a mean speed of \qty{10.0}{m/s}, and he was still speeding up then, @fig:snd-bolt-speed. So at the 10 m mark his speed was below \qty{10.0}{m/s}, and the model is wrong in detail. His acceleration was largest at the push and smaller near 10 m. The \qty{625}{N} is the constant net force that would carry him through the first 10 m in the same time. The real net force was larger than this at the push and smaller at 10 m.

::: figure fig:snd-bolt-speed {fig=s14-07-bolt-speed width=0.9}
Bolt's mean speed over each 10 m of the Berlin final, from the split times of Graubner and Nixdorf (2011), plotted halfway through each split. The straight line is the model of @ex:snd-bolt, a constant acceleration from the push. Look at the second point: it lies far below the line, so the acceleration fell after the start.
:::

## Stopping a skater

::: example ex:snd-skater (The force that stops a skater)
A skater of mass $m = \qty{60}{kg}$ glides at \qty{5.0}{m/s} on level ice. She turns her blades across her path and stops in \qty{2.0}{s}. Assume a constant net force. Find it, and find how far she slides as she stops.

*One body:* the skater. *Its forces:* along the ice, the friction of the ice on her blades, backward (Chapter 10). Up and down, her weight and the push of the ice up, which balance, @fig:snd-skater. *An axis:* along her path, positive forward.

Her velocity changes from $v_0 = \qty{5.0}{m/s}$ to $v = 0$ in $t = \qty{2.0}{s}$, so by @eq:acc-definition
$$ a = \frac{v - v_0}{t} = \frac{0 - \qty{5.0}{m/s}}{\qty{2.0}{s}} = \qty{-2.5}{m/s^2}. $$

*Solve:* $F_\text{net} = m a = \qty{60}{kg} \times (\qty{-2.5}{m/s^2}) = \qty{-150}{N}$. The net force is \qty{150}{N}, backward. By @eq:acc-x-mean, she slides $\Delta x = \frac{1}{2}(v_0 + v)\,t = \frac{1}{2} \times \qty{5.0}{m/s} \times \qty{2.0}{s} = \qty{5.0}{m}$.

Check: the net force points backward, against her velocity, so she slows down, as she does. The distance is the area under the velocity-time graph, a triangle (@sec:acc-area).
:::

::: figure fig:snd-skater {fig=s14-07-skater width=1}
The skater of @ex:snd-skater. (a) She slides forward (open arrow), and her acceleration (thin arrow) points backward. (b) The forces on her: the friction of the ice on her blades points backward; her weight and the push of the ice up balance. (c) Her velocity against the time falls in a straight line to zero; the shaded triangle is the distance she slides.
:::

## A sled pulled on snow

::: example ex:snd-sled (A sled pulled against friction)
A child pulls a sled of mass $m = \qty{20}{kg}$ across level snow with a rope parallel to the ground. The pull of the rope on the sled is \qty{60}{N}, and the friction of the snow on the sled is \qty{20}{N}. The sled starts from rest. Find its acceleration and its speed after \qty{3.0}{s}.

*One body:* the sled, not the child and not the rope. *Its forces:* the pull of the rope, forward; the friction of the snow, backward; the weight, down; and the push of the snow, up, @fig:snd-sled-pull. *An axis:* along the ground, positive forward. The weight and the push of the snow balance.

*The sum:* $F_\text{net} = \qty{60}{N} - \qty{20}{N} = \qty{40}{N}$.

*Solve:* $a = F_\text{net}/m = \qty{40}{N} / \qty{20}{kg} = \qty{2.0}{m/s^2}$, forward. By @eq:acc-v with $v_0 = 0$, after \qty{3.0}{s} the speed is $v = a t = \qty{2.0}{m/s^2} \times \qty{3.0}{s} = \qty{6.0}{m/s}$.

Check: with no friction, the acceleration would be $\qty{60}{N} / \qty{20}{kg} = \qty{3.0}{m/s^2}$. The friction makes the acceleration smaller, as it must.
:::

::: figure fig:snd-sled-pull {fig=s14-07-sled-pull width=1}
The sled of @ex:snd-sled. (a) A child pulls the sled across level snow with a rope parallel to the ground. (b) The four forces on the sled, each named by the body that exerts it. The pull of the rope and the friction of the snow are to scale.
:::

A common error is to put only the pull of the rope into $F = m a$ and get \qty{3.0}{m/s^2}. The second law needs the net force, the sum of all the forces on the body, and the pull of the rope is only one.

::: check chk:snd-method
1. A person pushes a box of \qty{25}{kg} across a level floor with a force of \qty{80}{N}. The friction of the floor on the box is \qty{55}{N}. Follow the five steps and find the acceleration of the box.
2. A car of \qty{1500}{kg} brakes from \qty{20}{m/s} to rest in \qty{4.0}{s}. Find the net force on it, with its sign, when forward is positive.
3. The child of @ex:snd-sled now walks slowly at a steady speed, and the friction of the snow is still \qty{20}{N}. What is the pull of the rope? Which law gives the answer?
4. In @ex:snd-bolt, why must you start the time at the push from the blocks and not at the gun?
:::
