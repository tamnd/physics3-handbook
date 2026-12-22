---
title: Steering geometry
---

Lean a bicycle at rest to one side, and its front wheel turns to that side. Why? The front wheel does not turn about a vertical line. Its steering axis, the line of the head tube, is tilted back, and the fork bends forward at the bottom. These two choices put the point where the tyre touches the ground a little behind the steering axis. We find that distance, the trail, and the torques that it gives on the front wheel. These torques let the bicycle steer itself into a lean.

## The head angle, the offset and the trail

@fig:bik-geometry shows the front of a bicycle from the side. The steering axis makes the head angle $\theta$ with the ground. The axle of the front wheel is not on the axis. The fork puts it ahead of the axis by the fork offset $d$, measured at right angles to the axis. The wheel, with its tyre, has the radius $r$. It touches the ground at the contact point right below the axle.

::: figure fig:bik-geometry {fig=b1-05-geometry width=0.7 interactive=bik-trail}
The steering geometry of a bicycle, from the side, with the front of the bicycle to the right. The steering axis meets the ground at the head angle $\theta$. The axle is ahead of the axis by the fork offset $d$. The contact point is the trail $c$ behind the place where the axis meets the ground. Its distance from the axis is the normal trail $c_\mathrm{n}$. In the moving figure you set the head angle and the offset, and the trail and the steer torque change.
:::

The steering axis meets the ground at one point, and the front tyre touches it at another. The distance along the ground between the two is the **trail** $c$. It is positive when the contact point is behind the point of the axis, as on nearly every bicycle [@meijaard2007]. The distance from the contact point to the steering axis, at right angles to the axis, is the normal trail $c_\mathrm{n}$. The review of Meijaard and his colleagues calls it the mechanical trail [@meijaard2007].

::: derivation der:bik-trail (The trail from the fork)
Put the contact point at the origin, with $x$ forward along the ground and $y$ up. The axle is at $(0, r)$. The steering axis runs up and back at the angle $\theta$ to the ground. So the unit vector $\mathbf{n} = (\sin\theta, \cos\theta)$ is at right angles to it and points forward. The distance of a point $\mathbf{p}$ from the axis, measured along $\mathbf{n}$, changes by $\mathbf{n} \cdot \mathbf{p}$. The axle is ahead of the axis by $d$, so each point $\mathbf{p}$ of the axis has
$$ \mathbf{n} \cdot \mathbf{p} = \mathbf{n} \cdot (0, r) - d = r\cos\theta - d . $$
At the ground, $\mathbf{p} = (x, 0)$, and $x\sin\theta = r\cos\theta - d$. The axis meets the ground at this $x$, ahead of the contact point, so the trail is
$$ c = \frac{r\cos\theta - d}{\sin\theta} . $$ {#eq:bik-trail}
The contact point, at the origin, has the distance $r\cos\theta - d$ from the axis along $\mathbf{n}$. So the normal trail is
$$ c_\mathrm{n} = c\sin\theta = r\cos\theta - d . $$ {#eq:bik-normal-trail}
:::

@eq:bik-trail shows how the design sets the trail. The trail grows with a larger wheel and with a smaller offset. It also grows with a smaller head angle, which leans the axis back more. A fork with a large offset can push the contact point ahead of the axis. This happens when $d > r\cos\theta$, and then the trail is negative. The equation holds for a thin tyre that touches the ground right below the axle. The bicycle must be upright, with the wheel pointing straight ahead.

::: example ex:bik-trail (The trail of a road bicycle)
A road bicycle has the head angle $\theta = 73°$ and a fork offset of $d = \qty{45}{mm}$. Its front wheel with the tyre has the radius $r = \qty{0.34}{m}$. These are model values. Find the trail and the normal trail.

*Estimate.* $\cos 73° \approx 0.3$, so $r\cos\theta \approx \qty{100}{mm}$. Take away the offset, $\qty{45}{mm}$, and divide by $\sin 73°$, which is near 1. The trail is about $\qty{55}{mm}$.

*Solution.* $r\cos\theta = \qty{340}{mm} \times 0.2924 = \qty{99.4}{mm}$. By @eq:bik-normal-trail,
$$ c_\mathrm{n} = \qty{99.4}{mm} - \qty{45}{mm} = \qty{54.4}{mm} , $$
and by @eq:bik-trail,
$$ c = \frac{\qty{54.4}{mm}}{\sin 73°} = \frac{\qty{54.4}{mm}}{0.9563} = \qty{56.9}{mm} . $$

*Check.* The trail is positive and a little larger than the normal trail, as it must be for a head angle below $90°$. Meijaard and his colleagues set up a model bicycle, the benchmark bicycle, to test the equations of bicycles. It has the head angle $72°$, the trail $\qty{80}{mm}$ and a front wheel of radius $\qty{0.35}{m}$ [@meijaard2007]. So a trail of some centimetres is normal.
:::

@fig:bik-trail-angle shows the trail of @eq:bik-trail against the head angle for three offsets. One degree of head angle changes the trail by about $\qty{6}{mm}$. A change of the offset by $\qty{6}{mm}$ does the same. So the makers of a frame choose the offset of the fork together with the head angle, to get the trail they want.

::: figure fig:bik-trail-angle {fig=b1-05-trail-angle width=0.8}
The trail against the head angle for a wheel of radius $\qty{0.34}{m}$ and the fork offsets $\qty{35}{mm}$, $\qty{45}{mm}$ and $\qty{55}{mm}$, from @eq:bik-trail. The dot marks the road bicycle of @ex:bik-trail, with $73°$ and $\qty{45}{mm}$. Below the dashed line at zero the trail is negative.
:::

## The torques on the front wheel

The trail matters because the front wheel and the fork turn about the steering axis. A force on the tyre at the contact point has a torque about this axis (@eq:torque). Only the part of the force at right angles to the plane of the wheel counts. Its lever arm is the normal trail $c_\mathrm{n}$, when the wheel points straight ahead. The trail puts the contact point behind the axis. So a force that pushes the contact point to one side swings the front of the wheel to the other side.

Take first a sideways force of the ground on the tyre. Say that a gust from the left pushes the bicycle to the right. The tyre does not slide, because the ground holds it with a friction force to the left, at the contact point. That force pushes the contact point to the left, so it swings the front of the wheel to the right. So the wheel turns until it rolls the way the gust pushes. The friction in a turn acts on the wheel in the same way. A front wheel of a shopping trolley does the same. Push the trolley to the right, and the floor holds the wheel with a force to the left at its contact point. The axle is behind the pivot, so the wheel swings until it rolls to the right, in line with the motion.

Then take the vertical force of the ground on the front wheel, $F_\mathrm{N,F}$, when the bicycle leans by $\phi$. The wheel leans too, so the vertical force is no longer in the plane of the wheel. Its part at right angles to the plane is $F_\mathrm{N,F}\sin\phi$, and it pushes the contact point out from the lean. The contact point is behind the axis, so this swings the front of the wheel into the lean. The torque about the steering axis is
$$ \tau = F_\mathrm{N,F}\,c_\mathrm{n}\sin\phi . $$ {#eq:bik-steer-torque}
@fig:bik-steer-torque shows the two views. @eq:bik-steer-torque holds for a thin tyre, with the wheel straight ahead. The fork and the handlebars have their weight ahead of the axis. This adds a torque in the same direction, which we leave out.

::: figure fig:bik-steer-torque {fig=b1-05-steer-torque width=0.85}
The torque of the ground on the front wheel of a leaning bicycle. (a) The front wheel from behind, leaning to the left by $\phi$. The vertical force $F_\mathrm{N,F}$ of the ground has the part $F_\mathrm{N,F}\sin\phi$ at right angles to the wheel, to the right. (b) The front wheel from above. The contact point is the normal trail $c_\mathrm{n}$ behind the steering axis. So the push to the right turns the front of the wheel to the left, into the lean.
:::

So a leaning bicycle steers itself into the lean. This is what we saw at the start, with the bicycle at rest [@fajans2000]. Steering into the lean is the balance of @sec:bik-balance-by-steering, done by the bicycle instead of the rider.

How large is the torque? Take a rider and a road bicycle of $m = \qty{80}{kg}$, with $40$ percent of the weight on the front wheel. These are model values. Take the normal trail of @ex:bik-trail. Then $F_\mathrm{N,F} = 0.40 \times \qty{80}{kg} \times \const{g} = \qty{314}{N}$. At a lean of $5°$,
$$ \tau = \qty{314}{N} \times \qty{0.0544}{m} \times \sin 5° = \qty{1.49}{N m} . $$
A hand on the bar $\qty{0.25}{m}$ from the axis holds this torque with $\qty{1.49}{N m}/\qty{0.25}{m} = \qty{6.0}{N}$, the weight of about $\qty{0.6}{kg}$. The torque is small, but the fork turns easily, so it is enough to steer the wheel.

In a steady turn the rider need not hold the handlebars against this torque, because there the two torques cancel. The total force of the ground points along the bicycle to the centre of mass (@sec:bik-turning). Take the force on the front wheel to point the same way. This holds when each wheel takes a part of the friction in proportion to its load. The force then lies in the plane of the wheel. Its part at right angles to the plane is $F_\mathrm{N,F}\sin\phi - F_\mathrm{f,F}\cos\phi$, where $F_\mathrm{f,F} = F_\mathrm{N,F}\tan\phi$ is the friction on the front wheel. This part is zero, so the force has no torque about the steering axis. In this model the rider holds the handlebars lightly in a steady turn.

## Negative trail

With negative trail, the contact point is ahead of the steering axis. A lean turns the front wheel out of the lean, and a sideways push turns the wheel away from its motion. In experiments of 1970, Jones found that a rider can balance nearly any bicycle by steering with the hands. But he could not learn to ride a bicycle with negative trail with no hands [@meijaard2007; @jones1970]. The benchmark bicycle, with the trail $\qty{80}{mm}$, rides on its own over a range of speeds [@meijaard2007]. Move its steering axis back until the trail is negative, with all else the same, and the model loses this range [@kooijman2011].

So is the trail what keeps a bicycle up? Not by itself. In 2011 Kooijman and his colleagues built a bicycle with a trail of $\qty{-4}{mm}$. Beside each of its two wheels it had an extra wheel that turned the other way, to cancel the spin of the wheels. It still rode on its own when pushed, because of the way its mass was placed [@kooijman2011]. So trail helps, but it works together with the mass of the front of the bicycle and the other parts of the design. A later section of this chapter takes up this bicycle and the speeds at which a bicycle rides on its own.

::: check chk:bik-steering-geometry
1. A city bicycle has the head angle $70°$, a fork offset of $\qty{50}{mm}$ and a wheel of radius $\qty{0.34}{m}$. Find its trail.
2. What offset gives zero trail for a head angle of $73°$ and a wheel of radius $\qty{0.34}{m}$?
3. Why does a bicycle that leans to the left turn its front wheel to the left when the handlebars are free?
:::
