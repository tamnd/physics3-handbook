---
title: Steering geometry
---

The front wheel of a bicycle does not turn about a vertical line. Its steering axis, the line of the head tube, is tilted back, and the fork bends forward at the bottom. These two choices put the point where the tyre touches the ground a little behind the steering axis. In this section we find that distance, the trail, and the torques that it gives on the front wheel. They let the bicycle steer itself into a lean.

## The head angle, the offset and the trail

@fig:bik-geometry shows the front of a bicycle from the side. The steering axis makes the head angle $\theta$ with the ground. The axle of the front wheel is not on the axis: the fork puts it ahead of the axis by the fork offset $d$, measured at right angles to the axis. The wheel, with its tyre, has the radius $r$, and it touches the ground at the contact point right below the axle.

::: figure fig:bik-geometry {fig=b1-05-geometry width=0.7 interactive=bik-trail}
The steering geometry of a bicycle, from the side, with the front of the bicycle to the right. The steering axis meets the ground at the head angle $\theta$. The axle is ahead of the axis by the fork offset $d$. The contact point is behind the place where the axis meets the ground by the trail $c$, and its distance from the axis is the normal trail $c_\mathrm{n}$. In the moving figure you set the head angle and the offset, and the trail and the steer torque change.
:::

The **trail** $c$ is the distance along the ground from the place where the steering axis meets the ground to the contact point of the front wheel. It is positive when the contact point is behind that place, as on nearly every bicycle [@meijaard2007]. The distance from the contact point to the steering axis, at right angles to the axis, is the normal trail $c_\mathrm{n}$. The review of Meijaard and his colleagues calls it the mechanical trail [@meijaard2007].

::: derivation der:bik-trail (The trail from the fork)
Put the contact point at the origin, with $x$ forward along the ground and $y$ up. The axle is at $(0, r)$. The steering axis runs up and back at the angle $\theta$ to the ground, so the unit vector $\mathbf{n} = (\sin\theta, \cos\theta)$ is at right angles to it and points forward. The distance of a point $\mathbf{p}$ from the axis, measured along $\mathbf{n}$, changes by $\mathbf{n} \cdot \mathbf{p}$. The axle is ahead of the axis by $d$, so each point $\mathbf{p}$ of the axis has
$$ \mathbf{n} \cdot \mathbf{p} = \mathbf{n} \cdot (0, r) - d = r\cos\theta - d . $$
At the ground, $\mathbf{p} = (x, 0)$, and $x\sin\theta = r\cos\theta - d$. The axis meets the ground at this $x$, ahead of the contact point, so the trail is
$$ c = \frac{r\cos\theta - d}{\sin\theta} . $$ {#eq:bik-trail}
The contact point, at the origin, has the distance $r\cos\theta - d$ from the axis along $\mathbf{n}$. So the normal trail is
$$ c_\mathrm{n} = c\sin\theta = r\cos\theta - d . $$ {#eq:bik-normal-trail}
:::

@eq:bik-trail holds for a thin tyre that touches the ground right below the axle, with the bicycle upright and the wheel pointing straight ahead. The trail grows when the wheel is larger, when the head angle is smaller, so that the axis leans back more, and when the offset is smaller. A fork with a large offset can push the contact point ahead of the axis: when $d > r\cos\theta$, the trail is negative.

::: example ex:bik-trail (The trail of a road bicycle)
A road bicycle has the head angle $\theta = 73°$ and a fork offset of $d = \qty{45}{mm}$. Its front wheel with the tyre has the radius $r = \qty{0.34}{m}$. These are model values. Find the trail and the normal trail.

*Estimate.* $\cos 73° \approx 0.3$, so $r\cos\theta \approx \qty{100}{mm}$. Take away the offset, $\qty{45}{mm}$, and divide by $\sin 73°$, which is near 1. The trail is about $\qty{55}{mm}$.

*Solution.* $r\cos\theta = \qty{340}{mm} \times 0.2924 = \qty{99.4}{mm}$. By @eq:bik-normal-trail,
$$ c_\mathrm{n} = \qty{99.4}{mm} - \qty{45}{mm} = \qty{54.4}{mm} , $$
and by @eq:bik-trail,
$$ c = \frac{\qty{54.4}{mm}}{\sin 73°} = \frac{\qty{54.4}{mm}}{0.9563} = \qty{56.9}{mm} . $$

*Check.* The trail is positive and a little larger than the normal trail, as it must be for a head angle below $90°$. Meijaard and his colleagues set up a model bicycle, the benchmark bicycle, to test the equations of bicycles. It has the head angle $72°$, the trail $\qty{80}{mm}$ and a front wheel of radius $\qty{0.35}{m}$ [@meijaard2007]. So a trail of some centimetres is normal.
:::

@fig:bik-trail-angle shows the trail of @eq:bik-trail against the head angle for three offsets. A change of one degree in the head angle changes the trail by about $\qty{6}{mm}$, as much as a change of the offset by $\qty{6}{mm}$. So the makers of a frame choose the offset of the fork with the head angle, to get the trail they want.

::: figure fig:bik-trail-angle {fig=b1-05-trail-angle width=0.8}
The trail against the head angle for a wheel of radius $\qty{0.34}{m}$ and the fork offsets $\qty{35}{mm}$, $\qty{45}{mm}$ and $\qty{55}{mm}$, from @eq:bik-trail. The dot marks the road bicycle of @ex:bik-trail, with $73°$ and $\qty{45}{mm}$. Below the dashed line at zero the trail is negative.
:::

## The torques on the front wheel

The front wheel and the fork turn about the steering axis. A force on the tyre at the contact point has a torque about this axis (@eq:torque). Only the part of the force at right angles to the plane of the wheel counts, and its lever arm is the normal trail $c_\mathrm{n}$, when the wheel points straight ahead. The trail puts the contact point behind the axis. So a force that pushes the contact point to one side swings the front of the wheel to the other side.

Take first a sideways force of the ground on the tyre, for example from a gust that pushes the bicycle, or the friction in a turn. The contact point is pushed to one side, and the wheel turns until it rolls along the direction in which it is pushed. The wheel of a shopping trolley does the same: its axle is behind its pivot, and it lines up with the motion.

Then take the vertical force of the ground on the front wheel, $F_\mathrm{N,F}$, when the bicycle leans by $\phi$. The wheel leans too, so the vertical force is no longer in the plane of the wheel. Its part at right angles to the plane is $F_\mathrm{N,F}\sin\phi$, and it pushes the contact point out from the lean. With the contact point behind the axis, this swings the front of the wheel into the lean. The torque about the steering axis is
$$ \tau = F_\mathrm{N,F}\,c_\mathrm{n}\sin\phi . $$ {#eq:bik-steer-torque}
@eq:bik-steer-torque holds for a thin tyre, with the wheel straight ahead. The weight of the fork and the handlebars, which is ahead of the axis, adds a torque in the same direction, which we leave out. @fig:bik-steer-torque shows the two views.

::: figure fig:bik-steer-torque {fig=b1-05-steer-torque width=0.85}
The torque of the ground on the front wheel of a leaning bicycle. (a) The front wheel from the front, leaning to the left by $\phi$. The vertical force $F_\mathrm{N,F}$ of the ground has the part $F_\mathrm{N,F}\sin\phi$ at right angles to the wheel, to the right. (b) The front wheel from above. The contact point is the normal trail $c_\mathrm{n}$ behind the steering axis, so the push to the right turns the front of the wheel to the left, into the lean.
:::

So a leaning bicycle steers itself into the lean. You can see it beside a bicycle at rest: lean it to one side, and the front wheel turns to that side [@fajans2000]. Steering into the lean is the balance of @sec:bik-balance-by-steering, done by the bicycle instead of the rider.

How large is the torque? Take a rider and a road bicycle of $m = \qty{80}{kg}$ with $40$ percent of the weight on the front wheel, model values, and the normal trail of @ex:bik-trail. Then $F_\mathrm{N,F} = 0.40 \times \qty{80}{kg} \times \const{g} = \qty{314}{N}$. At a lean of $5°$,
$$ \tau = \qty{314}{N} \times \qty{0.0544}{m} \times \sin 5° = \qty{1.49}{N m} . $$
A hand on the bar $\qty{0.25}{m}$ from the axis holds this torque with a force of $\qty{1.49}{N m}/\qty{0.25}{m} = \qty{6.0}{N}$, the weight of about $\qty{0.6}{kg}$. The torque is small, but the fork turns easily, so it is enough to steer the wheel.

In a steady turn the two torques cancel. The total force of the ground points along the bicycle to the centre of mass (@sec:bik-turning). Take the force on the front wheel to point the same way, which holds when each wheel takes a part of the friction in proportion to its load. The force then lies in the plane of the wheel. Its part at right angles to the plane is $F_\mathrm{N,F}\sin\phi - F_\mathrm{f,F}\cos\phi$, where $F_\mathrm{f,F} = F_\mathrm{N,F}\tan\phi$ is the friction on the front wheel. This part is zero, so the force has no torque about the steering axis. In this model the rider holds the handlebars lightly in a steady turn.

## Negative trail

A bicycle with negative trail has the contact point ahead of the steering axis. Then a lean turns the front wheel out of the lean, and a sideways push turns the wheel away from its motion. In experiments of 1970, Jones found that a rider can balance nearly any bicycle by steering with the hands. But he could not learn to ride a bicycle with negative trail with no hands, as the review of Meijaard and his colleagues reports [@meijaard2007; @jones1970]. The benchmark bicycle of that review, with the trail $\qty{80}{mm}$, rides on its own over a range of speeds [@meijaard2007]. In the same model, the range is lost when the steering axis is moved back so that the trail becomes negative, with all else the same [@kooijman2011].

So is the trail what keeps a bicycle up? Not by itself. In 2011 Kooijman and his colleagues built a bicycle with a trail of $\qty{-4}{mm}$. Beside each of its two wheels it had an extra wheel that turned the other way, to cancel the spin of the wheels. It still rode on its own when pushed, because of the way its mass was placed [@kooijman2011]. Trail helps, but it works together with the mass of the front of the bicycle and the other parts of the design. A later section of this chapter takes up this bicycle and the speeds at which a bicycle rides on its own.

::: check chk:bik-steering-geometry
1. A city bicycle has the head angle $70°$, a fork offset of $\qty{50}{mm}$ and a wheel of radius $\qty{0.34}{m}$. Find its trail.
2. What offset gives zero trail for a head angle of $73°$ and a wheel of radius $\qty{0.34}{m}$?
3. Why does a bicycle that leans to the left turn its front wheel to the left when the handlebars are free?
:::
