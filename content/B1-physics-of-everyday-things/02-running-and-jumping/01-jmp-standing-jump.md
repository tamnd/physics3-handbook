---
title: The standing jump
---

A jump from a stand is the simplest jump to study. The jumper starts at rest, and the motion is straight up and down. In this section we find the height of the jump in three ways: from the speed at take-off, from the time in the air and from the force on the floor. Each method has its conditions, and each one is used in sport and in the lab.

## The phases of a jump

The floor pushes on the feet. The force of the ground on the body through the feet is the **ground reaction force**. In a straight jump its horizontal part is small, and we use only its vertical part, $F_\mathrm{N}$. A force plate reads $F_\mathrm{N}$ against the time. The other force on the jumper is the weight $mg$. The push of the air is less than a hundredth of the weight at the speeds of a jump, so we leave it out.

Let $y$ be the height of the centre of mass above its height in the still stand, with $y$ up. Newton's second law for the vertical motion of the centre of mass is
$$ m\frac{\mathrm{d}^2 y}{\mathrm{d}t^2} = F_\mathrm{N} - mg . $$
So the curve of @fig:jmp-opening tells us the acceleration at each instant. Where the curve is above the line of the weight, the acceleration is up. Where it is below the line, the acceleration is down. The record of a jump from a stand with a dip has five phases.

- Still. The person stands at rest, and $F_\mathrm{N} = mg$.
- Dip. The knees bend and the body starts to move down. In the record of the figure $F_\mathrm{N}$ falls to $0.30\,mg$, and the centre of mass gains speed down. This part is also called unweighting.
- Braking and push. When $F_\mathrm{N}$ is again above $mg$, the downward motion slows. The centre of mass stops at the bottom of the dip, and then the legs push it up. In the model record the largest downward speed is $\qty{1.17}{m/s}$, at $\qty{0.74}{s}$, the bottom is $\qty{0.292}{m}$ below the stand, at $\qty{0.865}{s}$, and the force reaches $2.6\,mg$.
- Flight. At take-off the force falls to zero. From then on only the weight acts. In the model the take-off is at $\qty{1.10}{s}$, with the centre of mass $\qty{0.110}{m}$ above its height in the stand, because the jumper is on the toes with the body straight.
- Landing. The feet touch the floor, and the legs stop the fall. The force rises to a peak of several times the weight.

A jump of this kind, with a dip before the push, is a countermovement jump. A jump that starts at rest in a crouch, with no dip, is a squat jump. Both are standard tests in sport.

## The height from the take-off speed

After take-off only the weight acts on the jumper. The centre of mass moves as a projectile, as in @mod:projectile, with the acceleration $\const{g}$ down. Let $v_0$ be its vertical speed at take-off. It rises until its speed is zero. Energy gives $\tfrac12 m v_0^2 = mgh$, where $h$ is the rise of the centre of mass from take-off to the top:
$$ h = \frac{v_0^2}{2g} . $$ {#eq:jmp-height-speed}

In this chapter $h$ is always the rise of the centre of mass after take-off. It is not the rise of the feet, and it is not the rise of the head. We return to this point at the end of the section. For the model record of @fig:jmp-opening, $v_0 = \qty{2.81}{m/s}$, and @eq:jmp-height-speed gives $h = \qty{0.401}{m}$.

The take-off speed is hard to measure. The feet leave the floor at an instant, and a video gives the speed of a marker on the body, not of the centre of mass. Two other methods use what is easier to measure: a time and a force.

## The height from the flight time

The **flight time** $t_\mathrm{f}$ of a jump is the time from take-off to landing, while the feet are off the ground. A clock can measure it: a mat with a switch under the feet, a phone at the waist, or a video at a known frame rate.

::: derivation der:jmp-flight-time (The height from the flight time)
Take $t = 0$ at take-off and $y = 0$ at the height of the centre of mass at take-off. In the flight the only force is the weight, so
$$ y(t) = v_0 t - \tfrac12 g t^2 . $$
Let the jumper land with the centre of mass at the same height as at take-off, $y = 0$. This happens at $t = 0$ and at $t_\mathrm{f} = 2v_0/g$. So $v_0 = g t_\mathrm{f}/2$. Put this into @eq:jmp-height-speed:
$$ h = \frac{1}{2g}\left(\frac{g t_\mathrm{f}}{2}\right)^2 = \frac{g t_\mathrm{f}^2}{8} . $$ {#eq:jmp-height-flight}
The top comes at $t_\mathrm{f}/2$: the rise and the fall take the same time.
:::

@eq:jmp-height-flight holds under two conditions: the centre of mass is at the same height at landing as at take-off, and the air does no work. The second condition holds well for a person. The first one depends on the jumper.

The height grows as the square of the flight time. This answers the first question of @fig:jmp-predict. Person A, with $t_\mathrm{f} = \qty{0.30}{s}$, rises $\qty{0.110}{m}$. Person B, with twice the flight time, rises four times as high, $\qty{0.441}{m}$.

::: example ex:jmp-flight-time (The height from a flight time of 0.55 s)
A contact mat shows a flight time of $t_\mathrm{f} = \qty{0.55}{s}$ for a jump from a stand. The jumper takes off and lands with straight legs. Find the height of the jump and the take-off speed.

By @eq:jmp-height-flight,
$$ h = \frac{\const{g} \times (\qty{0.55}{s})^2}{8} = \qty{0.371}{m} . $$
The take-off speed is $v_0 = \const{g} t_\mathrm{f}/2 = \qty{2.698}{m/s}$, or $\qty{2.70}{m/s}$. Check with @eq:jmp-height-speed: $(\qty{2.698}{m/s})^2/(2\const{g}) = \qty{0.371}{m}$, the same height.
:::

What if the jumper lands in a different posture? A jumper who bends the knees or pulls the legs up before the feet touch the floor lands with the centre of mass lower than at take-off. The fall is then longer than the rise, and the flight time is longer than $2v_0/g$. The formula takes the longer time for a higher jump. Take the jumper of @ex:jmp-flight-time, with $v_0 = \qty{2.70}{m/s}$ and a true height of $\qty{0.371}{m}$, and let the centre of mass be $\qty{5}{cm}$ lower at landing. The rise takes $v_0/g = \qty{0.275}{s}$. The fall from the top is $\qty{0.421}{m}$ and takes $\qty{0.293}{s}$. The flight time is $\qty{0.568}{s}$, and @eq:jmp-height-flight gives $\qty{0.396}{m}$, which is 6.6 percent too high. @fig:jmp-height-compare shows the two methods side by side, with this error.

::: figure fig:jmp-height-compare {fig=b1-02-height-compare width=1}
Two ways to the height $h$ of a jump, the rise of the centre of mass after take-off. (a) The height against the flight time, from @eq:jmp-height-flight (solid). The dashed curve is the true height of a jumper who lands with the centre of mass $\qty{5}{cm}$ lower than at take-off, against the flight time of this jumper. (b) The height against the take-off speed, from @eq:jmp-height-speed. The dots are @ex:jmp-flight-time.
:::

So a test with a mat needs a rule for the landing: legs straight, toes first. With this rule the error of the posture is small. A flight time to $\qty{0.01}{s}$ then gives the height of a jump near $\qty{0.4}{m}$ to about 3.5 percent, since $h$ grows as $t_\mathrm{f}^2$ and a relative error of the time counts twice.

## The impulse of the ground reaction force

The flight time tells us what happens after take-off. The force plate tells us how the take-off speed came to be. @fig:jmp-free-body shows the forces on the jumper in the push.

::: figure fig:jmp-free-body {fig=b1-02-free-body width=0.6}
The forces on a jumper in the push. (a) The ground reaction force $F_\mathrm{N}$ acts up on the feet, and the weight $mg$ acts down at the centre of mass. (b) The free-body diagram, with the body as a point at its centre of mass. Here $F_\mathrm{N} = 2.0\,mg$, so the net force is $mg$ up. The person is not to scale.
:::

::: derivation der:jmp-impulse (The take-off speed from the impulse)
The vertical part of @eq:impulse-momentum for the centre of mass, from an instant $t_1$ to the take-off $t_\mathrm{off}$, is
$$ m v(t_\mathrm{off}) - m v(t_1) = \int_{t_1}^{t_\mathrm{off}} \left(F_\mathrm{N} - mg\right) \mathrm{d}t . $$
Let the body be at rest at $t_1$. This is true at the still start, and it is true again at the bottom of the dip. Then $v(t_1) = 0$ and $v(t_\mathrm{off}) = v_0$, so
$$ m v_0 = \int_{t_1}^{t_\mathrm{off}} \left(F_\mathrm{N} - mg\right) \mathrm{d}t . $$ {#eq:jmp-impulse}
Let $t_\mathrm{p} = t_\mathrm{off} - t_1$ be the time of the push, and let $J = \int_{t_1}^{t_\mathrm{off}} F_\mathrm{N}\,\mathrm{d}t$ be the impulse of the ground force only (@eq:impulse). The weight is constant, and its impulse is $-mg\,t_\mathrm{p}$. So $m v_0 = J - mg\,t_\mathrm{p}$, and
$$ v_0 = \frac{J}{m} - g\,t_\mathrm{p} . $$ {#eq:jmp-takeoff-speed}
:::

The result holds for a vertical jump in which $F_\mathrm{N}$ and the weight are the only vertical forces, and for an interval that starts at rest. The shape of the force over the time does not enter. Only its area counts.

In a graph of $F_\mathrm{N}$ against the time, @eq:jmp-impulse is an area. It is the area between the curve and the line of the weight, with a minus sign where the curve is below the line. @fig:jmp-impulse-area shows it for the model record. The dip gives a negative part. The push gives a positive part, and the last few hundredths of a second before take-off, where $F_\mathrm{N}$ falls below $mg$, give a small negative part. For the record from the still start to take-off the negative parts add to $\qty{-91.6}{N s}$ and the positive part is $\qty{288.0}{N s}$. Their sum is $m v_0 = \qty{196.4}{N s}$, so $v_0 = \qty{196.4}{N s}/\qty{70}{kg} = \qty{2.81}{m/s}$.

::: figure fig:jmp-impulse-area {fig=b1-02-impulse-area width=0.9 interactive=jmp-force-plate}
The model force plate record of @fig:jmp-opening from the still start to take-off, for a person of $\qty{70}{kg}$. The area between the curve and the line of the weight, times $mg$, is the impulse of the net force. Below the line it is negative, $\qty{-91.6}{N s}$ in total; above it, it is $\qty{288.0}{N s}$. The sum is $m v_0 = \qty{196.4}{N s}$. In the moving figure, sliders set the lowest force of the dip, the highest force of the push and the time of take-off, and the impulse, the take-off speed and the height change with them.
:::

The push must pay back the negative area of the dip. The dip makes the body move down, and the push must first stop that motion before it can lift the body. Why do people dip at all, then? One reason is that the legs stop the fall with a large force, so the push starts at a large force at the bottom of the dip, as in the model record. Another is that a muscle that is stretched shortly before it shortens gives more force. In tests of the same person, the countermovement jump is usually a little higher than the squat jump.

::: example ex:jmp-impulse (The take-off speed from a force plate)
A person of $m = \qty{70}{kg}$ does a squat jump: the person starts at rest in a crouch. The force plate shows a push of $t_\mathrm{p} = \qty{0.30}{s}$ with a mean force of $\bar F = 2.0\,mg$ over that time. Find the take-off speed, the height of the jump and the distance that the centre of mass rises in the push, if the force is constant.

The impulse of the ground force is $J = \bar F t_\mathrm{p} = 2.0 \times \qty{70}{kg} \times \const{g} \times \qty{0.30}{s} = \qty{412.0}{N s}$. By @eq:jmp-takeoff-speed,
$$ v_0 = \frac{\qty{412.0}{N s}}{\qty{70}{kg}} - \const{g} \times \qty{0.30}{s} = \qty{5.886}{m/s} - \qty{2.943}{m/s} = \qty{2.94}{m/s} . $$
By @eq:jmp-height-speed the height is $h = v_0^2/(2g) = \qty{0.441}{m}$.

With a constant force the acceleration in the push is constant, $(\bar F - mg)/m = g$ up. The speed grows evenly from $0$ to $v_0$, so the mean speed is $v_0/2$, and the push distance is $d = v_0 t_\mathrm{p}/2 = \qty{0.441}{m}$.
:::

The squat jump of @ex:jmp-impulse has the push distance equal to the height. This is not a chance result. It follows from the mean force, as the next part shows.

## The height from the work of the push

The impulse uses the force over the time. The work uses the force over the distance. Let $d$ be the push distance: the rise of the centre of mass from the bottom of the crouch, where it is at rest, to take-off.

::: derivation der:jmp-push-work (The height from the work of the push)
In the push the floor does no work on the feet, since the feet do not move; the energy comes from the muscles. But @eq:cm-energy of M1 holds: the integral of the external forces along the path of the centre of mass is the change of the kinetic energy of the centre of mass. Let $\bar F$ be the mean of $F_\mathrm{N}$ over the push distance, $\bar F = \frac{1}{d}\int F_\mathrm{N}\,\mathrm{d}y$. From rest at the bottom to take-off,
$$ \left(\bar F - mg\right) d = \tfrac12 m v_0^2 . $$
In the flight, $\tfrac12 m v_0^2 = mgh$ by @eq:jmp-height-speed. Equate the two and divide by $mg$:
$$ h = d\left(\frac{\bar F}{mg} - 1\right) . $$ {#eq:jmp-push-height}
:::

@eq:jmp-push-height holds for a vertical push from rest, with $\bar F$ the mean over the distance and no air. For a constant force the mean over the distance and the mean over the time are the same number. In @ex:jmp-impulse, $\bar F = 2.0\,mg$, so $h = d$, as we found. @ex:jumper of M1 used the same idea from the other end: from a rise of $\qty{0.50}{m}$ after a push of $\qty{0.40}{m}$ it found a mean force of $2.25\,mg$.

For a force that changes, the two means differ. In the model record the push from the bottom of the dip to take-off lasts $t_\mathrm{p} = \qty{0.236}{s}$ and rises $d = \qty{0.401}{m}$. The mean force over the time is $2.21\,mg$, but the mean over the distance is $2.00\,mg$. The force is largest early in the push, when the body still moves slowly and covers little distance; late in the push the body moves fast and the force is smaller. With the mean over the distance, @eq:jmp-push-height gives $h = \qty{0.401}{m} \times 1.00 = \qty{0.401}{m}$, the same as the take-off speed gives.

@fig:jmp-push-distance shows what a jumper can change. A force of $2\,mg$ over $\qty{0.40}{m}$ gives $\qty{0.40}{m}$. The same force over $\qty{0.50}{m}$ gives $\qty{0.50}{m}$: a lower crouch or longer legs give a longer push. But a low crouch has a limit. With the knees bent far, the muscles of the thigh pull at a poor angle, and the force that they can give falls. Each person has a best depth, and trained jumpers find it by practice.

::: figure fig:jmp-push-distance {fig=b1-02-push-distance width=0.7}
The height of a jump against the mean force of the push over the distance, divided by the weight, from @eq:jmp-push-height, for three push distances $d$. The dot marked model is the record of @fig:jmp-opening, and the dot marked M1 is @ex:jumper. Both lie on the line of $d = \qty{0.40}{m}$.
:::

## The centre of mass, not the feet

The three methods give the rise of the centre of mass after take-off. A sports test often measures something else. In the jump-and-reach test the jumper reaches up and marks a wall at the top of the jump. The score is the height of the mark less the height of the standing reach, with the feet flat.

This score is larger than $h$. At take-off the jumper is already on the toes, with the body straight, so the centre of mass is above its height in the stand. In the model record it is $\qty{0.110}{m}$ above. If the hand keeps the same height above the centre of mass, the reach score is about $\qty{0.110}{m} + \qty{0.401}{m} = \qty{0.511}{m}$, a quarter more than $h$. A video of the feet gives a third number. The feet rise by $h$ only if the legs keep their shape of take-off; a jumper who pulls the legs up lifts the feet more than the centre of mass.

Each of these numbers is correct for what it measures. A height of a jump without a statement of what rose, and from where, cannot be compared with another. A relation that uses a jump height, like the one of @sec:jmp-power, holds only for the height that it was made with.

::: check chk:jmp-standing
1. A jumper is in the air for $\qty{0.45}{s}$ and lands in the posture of take-off. Find the height of the jump and the take-off speed.
2. A jumper pulls the knees up before landing. Does @eq:jmp-height-flight then give a height that is too large or too small? Why?
3. A force plate shows that the ground force on a person of $\qty{65}{kg}$ gives an impulse of $\qty{400}{N s}$ in a push of $\qty{0.35}{s}$ from rest. Find the take-off speed.
4. The person of @ex:jumper in M1 crouches deeper, to a push distance of $\qty{0.50}{m}$, with the same mean force of $2.25\,mg$ over the distance. How high is the jump now?
5. In @fig:jmp-impulse-area, is the area of the dip below the line lost to the jump? What does the push do with the motion that the dip makes?
:::
