---
title: Kinetic energy
---

In @ex:sledge-work the net work on the sledge was zero, and its speed did not change. That is a general rule, and it has a second half: when the net work is not zero, it tells you how much the speed changes. To see why, we follow a body along its path and use Newton's second law on each short piece of it. One combination of mass and speed will appear in that sum, $\tfrac12 mv^2$, so we give it a name first.

## The work-energy theorem

::: definition def:kinetic-energy (Kinetic energy)
A body of mass $m$ that moves with speed $v$ has the **kinetic energy**
$$ K = \tfrac12 m v^2 . $$ {#eq:kinetic-energy}
Its SI unit is the joule, the same as the unit of work.
:::

::: derivation der:work-energy (From the second law to the work-energy theorem)
A body of mass $m$ moves along a path from A to B under the net force $\mathbf{F}_\text{net}$. In a short time $\mathrm{d}t$ it moves through $\mathrm{d}\mathbf{r} = \mathbf{v}\,\mathrm{d}t$. The net work on this piece is
$$ \mathbf{F}_\text{net}\cdot\mathrm{d}\mathbf{r} = m\frac{\mathrm{d}\mathbf{v}}{\mathrm{d}t}\cdot\mathbf{v}\,\mathrm{d}t . $$
The product rule for the dot product (math3:N1, Chapter 7) gives $\frac{\mathrm{d}}{\mathrm{d}t}(\mathbf{v}\cdot\mathbf{v}) = 2\,\mathbf{v}\cdot\frac{\mathrm{d}\mathbf{v}}{\mathrm{d}t}$. Since $\mathbf{v}\cdot\mathbf{v} = v^2$,
$$ \mathbf{F}_\text{net}\cdot\mathrm{d}\mathbf{r} = \frac{\mathrm{d}}{\mathrm{d}t}\left(\tfrac12 m v^2\right)\mathrm{d}t = \mathrm{d}K . $$
Each piece of net work equals the change of $\tfrac12 mv^2$ on that piece. Add the pieces from A to B. The left side becomes the net work, and the right side becomes $K_B - K_A$.
:::

::: theorem thm:work-energy (Work-energy theorem)
The net work on a particle, that is a body that moves as a point, between two points of its path equals the change of its kinetic energy:
$$ W_\text{net} = \Delta K = \tfrac12 m v_B^2 - \tfrac12 m v_A^2 . $$ {#eq:work-energy}
:::

::: lean def:kinetic-energy
Lean defines the kinetic energy of a body of mass $m$ with the velocity $\mathbf{v}$ as $\tfrac12 m\lvert\mathbf{v}\rvert^2$, with the speed $v = \lvert\mathbf{v}\rvert$, as in @eq:kinetic-energy.
:::

::: lean der:work-energy
Lean checks the step of the derivation at each instant. For a body of fixed mass $m$ that obeys the second law, the rate of change of $K = \tfrac12 m v^2$ is the power $\mathbf{F}_\text{net}\cdot\mathbf{v}$. The sum of the pieces from A to B is @thm:work-energy.
:::

::: lean thm:work-energy
Lean checks @eq:work-energy for a body that obeys the second law. It takes the net work from $t_A$ to $t_B$ as the integral of the power, $W_\text{net} = \int_{t_A}^{t_B} \mathbf{F}_\text{net}\cdot\mathbf{v}\,\mathrm{d}t$, and it assumes that this integral exists. The body passes A at the time $t_A$ and B at the time $t_B$.
:::

We call @thm:work-energy the **work-energy theorem**. The derivation uses one velocity $\mathbf{v}$ for the whole body, so the theorem holds for a particle. A car or a person whose parts move in different ways needs the form of @sec:energy-of-systems. @fig:work-energy-derivation shows the idea of the proof. Only the part of the net force along the velocity does work, and only that part changes the speed. The part at a right angle to the velocity turns the body, as in the circular motion of Chapter 2, but it leaves $v$ and $K$ the same. The theorem contains no new physics. It is the second law, integrated along the path.

::: figure fig:work-energy-derivation {fig=m1-06-work-energy-derivation width=0.9}
The net force on a body that moves along a curved path, split into a part along the velocity and a part at a right angle to it. The part along $\mathbf{v}$ changes the speed and does the work. The part at a right angle bends the path and does no work.
:::

The theorem is useful because it skips time. The second law gives the acceleration, and you must integrate twice to find where the body is and how fast it goes. When you know the forces as functions of position, the work-energy theorem gives the speed at each point in one step. You lose the information about when the body gets there, but often you do not need it.

Kinetic energy has three properties to keep in mind. It is never negative. It does not depend on the direction of motion, only on the speed. And it depends on the frame. A cup at rest on the table of a moving train has zero kinetic energy in the train, but a large kinetic energy for someone on the platform. The work done on the cup depends on the frame in the same way, so the theorem holds in every inertial frame.

::: example ex:fall-speed (The speed after a fall)
A stone falls from rest through $h = \qty{20}{m}$. Air drag is small. How fast does it hit the ground?

<!-- phb:allow U003 the estimate uses the numbers of g in m/s^2 and of h in m -->
*Estimate.* With $g \approx \qty{10}{m/s^2}$, $v^2 \approx 2 \times 10 \times 20 = 400$, so $v \approx \qty{20}{m/s}$.

*Solution.* Only the weight acts. By @eq:work-gravity its work is $W_g = -mg\,\Delta y = mgh$. The work-energy theorem gives $mgh = \tfrac12 mv^2 - 0$, so
<!-- phb:allow N002 the result keeps three figures to show the rounding; the drop of 20 m is exact in the example -->
$$ v = \sqrt{2gh} = \sqrt{2 \times \const{g} \times \qty{20}{m}} = \qty{19.8}{m/s} . $$

*Check.* The mass cancels, so without the air a heavy stone and a light one hit the ground at the same speed. This agrees with Galileo's experiments. The same result comes from the constant-acceleration equation $v^2 = v_0^2 + 2a\Delta x$ of Chapter 1, which is the work-energy theorem for a constant force.
:::

## Braking distance

A car brakes hard on a flat dry road. The wheels lock, or the [anti-lock brakes]{.idx key="anti-lock brake"} hold them close to the limit, and the road pushes back on the tyres with a friction force of about $\mu mg$. @fig:braking-fbd shows the free-body diagram.

::: figure fig:braking-fbd {fig=m1-06-braking-fbd width=0.9}
(a) A car brakes on a flat road. (b) Its free-body diagram as a point: the weight $\mathbf{F}_g$, the normal force $\mathbf{F}_N$ of the road and the friction $\mathbf{F}_f$ against the motion. Only friction does work.
:::

::: example ex:braking-distance (How far does a car slide?)
A car moves at $v_0 = \qty{30}{m/s}$ (\qty{108}{km/h}) on a dry road with $\mu = 0.7$ between tyres and road. The driver brakes hard. How far does the car go before it stops? Ignore the reaction time of the driver.

*Estimate.* Friction gives a deceleration of about $\qty{7}{m/s^2}$. At \qty{30}{m/s} the car needs about \qty{4}{s} to stop, at a mean speed of \qty{15}{m/s}: about \qty{60}{m}.

*Solution.* The weight and the normal force are at right angles to the motion and do no work. Friction does $W_f = -\mu mg\,d$. The work-energy theorem gives $-\mu mg\,d = 0 - \tfrac12 mv_0^2$, so
$$ d = \frac{v_0^2}{2\mu g} = \frac{(\qty{30}{m/s})^2}{2 \times 0.7 \times \const{g}} = \qty{65.5}{m} . $$ {#eq:braking-distance}

*Check.* The units are $\mathrm{m^2/s^2}$ over $\mathrm{m/s^2}$, which is metres. The mass cancels: a heavy truck with the same tyres and the same $\mu$ stops in the same distance.
:::

A driver who goes a little faster needs a lot more road to stop. By @eq:braking-distance the [braking distance]{.idx} grows as the square of the speed, as @fig:braking-distance-vs-v shows. Twice the speed needs four times the distance. At \qty{25}{m/s} instead of \qty{30}{m/s} the distance falls from \qty{65.5}{m} to \qty{45.5}{m}. Suppose that a car which brakes from \qty{25}{m/s} stops right in front of a child. If the same car brakes at the same place from \qty{30}{m/s}, it still moves at $\sqrt{30^2 - 25^2} = \qty{16.6}{m/s}$, about \qty{60}{km/h}, when it reaches the child.

::: figure fig:braking-distance-vs-v {fig=m1-06-braking-distance-vs-v width=0.9}
The braking distance $d = v_0^2/(2\mu g)$ against the starting speed for a dry road ($\mu = 0.7$) and a wet road ($\mu = 0.4$), without the reaction time of the driver. The distance grows as the square of the speed.
:::

The model has limits. The friction coefficient is not a constant: it changes with speed, with the temperature of the tyres and with the road. The driver needs about one second to react, and the car moves at full speed during that time. @exr:stopping-distance adds the reaction distance.

::: check chk:kinetic-energy
1. A car goes from \qty{10}{m/s} to \qty{20}{m/s}. By what factor does its kinetic energy grow?
2. A ball moves in a circle at constant speed on a string. What work does the string do on it during one turn?
3. A box of \qty{2.0}{kg} slides on a floor with $\mu_k = 0.25$ and stops after \qty{3.0}{m}. How fast was it moving?
4. Two bodies have the same momentum, but one has twice the mass of the other. Which has more kinetic energy, and by what factor?
:::
