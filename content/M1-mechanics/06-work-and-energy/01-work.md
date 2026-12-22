---
title: Work
---

You pull a sledge across flat snow with a rope, as in @fig:work-constant-force. The rope pulls up and forward at once. Only the forward part of the pull moves the sledge along; the upward part only makes the sledge press less on the snow. If you pull straight up, the sledge does not move along at all, however hard you pull. A useful measure of what a force does to the motion must count only the part of the force along the motion. It must also grow with the distance over which the force acts. That measure is the work of the force.

::: figure fig:work-constant-force {fig=m1-06-work-constant-force width=1}
(a) A sledge pulled with a rope at the angle $\theta$ above the snow moves through the displacement $\Delta\mathbf{r}$. (b) Its free-body diagram: the tension $\mathbf{F}_T$, the weight $\mathbf{F}_g$, the normal force $\mathbf{F}_N$ and the friction $\mathbf{F}_f$. Only the part $F_T\cos\theta$ of the tension lies along the motion.
:::

## Work of a constant force

::: definition def:work (Work of a constant force)
A constant force $\mathbf{F}$ acts on a body while the body moves through the displacement $\Delta\mathbf{r}$. The **work** of the force on the body is the dot product
$$ W = \mathbf{F}\cdot\Delta\mathbf{r} = F\,\lvert\Delta\mathbf{r}\rvert\cos\theta , $$ {#eq:work-constant}
where $\theta$ is the angle between $\mathbf{F}$ and $\Delta\mathbf{r}$. The SI unit of work is the [joule]{.idx}: $\qty{1}{J} = \qty{1}{N m} = \qty{1}{kg m^2/s^2}$.
:::

Both forms of @eq:work-constant count only the part of the force along the motion, as we wanted. The dot product of math3:S23, Chapter 3, is the length of one vector times the length of the shadow of the other on it. So $W$ is the size of the displacement times the part $F\cos\theta$ of the force along it, or the size of the force times the part of the displacement along it. In components, $W = F_x\Delta x + F_y\Delta y + F_z\Delta z$.

Work is a number, not a vector, and it has a sign. @fig:work-sign shows the three cases. When the force has a part along the motion ($\theta < 90^\circ$), the work is positive: the force acts to speed the body up. When the force is at a right angle to the motion, the work is zero: the force can turn the body but does not change its speed. When the force has a part against the motion ($\theta > 90^\circ$), the work is negative: the force acts to slow the body down. Whether the body speeds up depends on all the forces together. In @ex:sledge-work below, the rope does positive work, but the sledge keeps its speed. @sec:kinetic-energy makes this exact.

::: figure fig:work-sign {fig=m1-06-work-sign width=1}
The sign of work. (a) A force with a part along the displacement does positive work. (b) A force at a right angle to the displacement does no work. (c) A force with a part against the displacement does negative work.
:::

Each force on a body does its own work, so always say which force you mean, and on which body. The sledge has four forces on it, and so four works. Their sum is the [net work]{.idx} $W_\text{net}$. Since the dot product is linear, the net work is also the work of the net force when the forces are constant: $W_\text{net} = \mathbf{F}_\text{net}\cdot\Delta\mathbf{r}$.

::: example ex:sledge-work (The work on a sledge)
You pull a sledge of mass $m = \qty{20}{kg}$ through $d = \qty{50}{m}$ across flat snow at a constant speed. The rope makes $\theta = 30^\circ$ with the snow, and $\mu_k = 0.10$. Find the tension and the work of each force.

*Estimate.* The weight is about \qty{200}{N}, and friction takes a tenth of it, \qty{20}{N}. The tension must match that along the snow, so the work of the rope is about $\qty{20}{N}\times \qty{50}{m} = \qty{1000}{J}$.

*Solution.* Take the axis $x$ along the motion and $y$ up, as in @fig:work-constant-force. The speed is constant, so the net force is zero. Along $y$: $F_N + F_T\sin\theta - mg = 0$, so $F_N = mg - F_T\sin\theta$. Along $x$: $F_T\cos\theta - \mu_k F_N = 0$. Put the first into the second and solve for $F_T$:
$$ F_T = \frac{\mu_k mg}{\cos\theta + \mu_k\sin\theta} = \frac{0.10 \times \qty{20}{kg} \times \const{g}}{0.866 + 0.050} = \qty{21.4}{N} . $$
The work of the tension is $W_T = F_T d\cos\theta = 21.4 \times 50 \times \qty{0.866}{J} = \qty{927}{J}$. The friction force points against the motion, so $W_f = -\mu_k F_N d = -\qty{927}{J}$. The weight and the normal force are at right angles to the motion, so they do no work. The net work is zero.

*Check.* The units: $\mathrm{N}\times\mathrm{m} = \mathrm{J}$. The tension is close to the estimate. The net work is zero, and the speed does not change: @sec:kinetic-energy shows that this is no accident.
:::

## Work of a force that changes

Most forces change as the body moves. A spring pulls harder the more you stretch it, and a car on a hill feels its weight at a new angle to the road at each point. We cut the path into short pieces, small enough that the force is nearly constant on each piece. The work on the piece $\Delta\mathbf{r}_i$ is close to $\mathbf{F}_i\cdot\Delta\mathbf{r}_i$, and the work on the whole path is close to the sum. As the pieces shrink, the sum becomes an integral along the path.

::: definition def:work-line-integral (Work along a path)
A force $\mathbf{F}(\mathbf{r})$ acts on a body that moves along a path $C$ from the point A to the point B. The work of the force is the [line integral]{.idx}
$$ W_{A\to B} = \int_C \mathbf{F}\cdot\mathrm{d}\mathbf{r} = \int_C (F_x\,\mathrm{d}x + F_y\,\mathrm{d}y + F_z\,\mathrm{d}z) . $$ {#eq:work-line-integral}
:::

math3:N2, Chapter 12, defines the line integral and shows how to compute it: write the path as $\mathbf{r}(u)$ for a parameter $u$, and integrate $\mathbf{F}(\mathbf{r}(u))\cdot\mathbf{r}'(u)$ over $u$. For a body that moves along the axis $x$ under a force $F_x(x)$, the integral is an ordinary one,
$$ W = \int_{x_A}^{x_B} F_x(x)\,\mathrm{d}x , $$ {#eq:work-one-dimension}
and the work is the signed area under the graph of $F_x$ against $x$, as @fig:force-distance-area shows. The area counts as positive above the axis and as negative below it.

::: figure fig:force-distance-area {fig=m1-06-force-distance-area width=1}
(a) The work of a force that changes along the axis $x$ is the area under the graph of $F_x(x)$. The thin strips are the pieces $F_x\,\Delta x$ of the sum. (b) The force $kx$ of a hand that stretches a spring with $k = \qty{200}{N/m}$ is a straight line. The work that the hand does from \qty{0.10}{m} to \qty{0.30}{m} is the area of the shaded trapezoid, \qty{8.0}{J}.
:::

::: example ex:spring-work (The work to stretch a spring)
A spring with $k = \qty{200}{N/m}$ is stretched by $x_1 = \qty{0.10}{m}$. You stretch it further, slowly, to $x_2 = \qty{0.30}{m}$. How much work do you do, and how much does the spring do on your hand?

*Estimate.* The force grows from \qty{20}{N} to \qty{60}{N}, so its mean is about \qty{40}{N}, over \qty{0.20}{m}: about \qty{8}{J}.

*Solution.* To hold the end still at any $x$, your hand pulls with $F_x = +kx$ (Chapter 4, Hooke's law). By @eq:work-one-dimension,
$$ W_\text{hand} = \int_{x_1}^{x_2} kx\,\mathrm{d}x = \tfrac12 k\left(x_2^2 - x_1^2\right) = \tfrac12 \times 200 \times (0.090 - 0.010)\,\mathrm{J} = \qty{8.0}{J} . $$ {#eq:work-spring}
The spring pulls on your hand with $-kx$, by the third law, and does $W_\text{spring} = -\qty{8.0}{J}$.

<!-- phb:allow U002 a check of the units with no numbers; phb reads \mathrm{N\,m} as a symbol -->
*Check.* $\mathrm{N/m}\times\mathrm{m^2} = \mathrm{N\,m} = \mathrm{J}$. The result is the area of the trapezoid in @fig:force-distance-area(b), and it matches the estimate because the force is linear in $x$.
:::

From \qty{0.10}{m} to \qty{0.30}{m} the spring stretches by twice as much as from 0 to \qty{0.10}{m}. Yet the work is not twice as large. It is eight times as large, because the force is larger where the spring is longer.

## The work of gravity on any path

Does a long, gentle path up a hill cost less work against gravity than a short, steep one? Near the ground the weight $\mathbf{F}_g = m\mathbf{g} = -mg\,\hat{\mathbf{y}}$ is the same at every point. A ball goes from A to B along any path, as in @fig:work-gravity-path. On each short piece $\mathrm{d}\mathbf{r} = (\mathrm{d}x, \mathrm{d}y, \mathrm{d}z)$ the work is $\mathbf{F}_g\cdot\mathrm{d}\mathbf{r} = -mg\,\mathrm{d}y$, because the weight has no part along $x$ or $z$. Add the pieces:
$$ W_g = \int_C (-mg)\,\mathrm{d}y = -mg\,(y_B - y_A) = -mg\,\Delta y . $$ {#eq:work-gravity}
The sideways parts of the path do not count. A ball that falls \qty{2}{m} straight down and a ball that rolls \qty{2}{m} down a long winding ramp get the same work from gravity, $mg \times \qty{2}{m}$. A path that goes up and comes back down gets positive work on the way down and the same amount of negative work on the way up.

::: figure fig:work-gravity-path {fig=m1-06-work-gravity-path width=1 interactive=work-gravity-path}
Two paths from A to B in a vertical plane. On each short piece the weight does the work $-mg\,\mathrm{d}y$, so the work of gravity is $-mg\,\Delta y$ on both paths. On the site you draw your own path; the work of gravity stays the same, and the work of friction does not.
:::

## The work of friction depends on the path

Push a heavy box across the room, and then push it back. The box is where it started, but you had to work against friction on both trips. The work of [kinetic friction]{.idx key="friction!work of"} does not cancel on the way back as the work of gravity does. Its size on a flat floor is $F_{f,k} = \mu_k F_N$, and it always points against the velocity. On each piece of the path it does the work $-F_{f,k}\,\lvert\mathrm{d}\mathbf{r}\rvert = -F_{f,k}\,\mathrm{d}s$, where $\mathrm{d}s$ is the length of the piece. When $F_{f,k}$ is the same at every point,
$$ W_f = -F_{f,k}\,s , $$ {#eq:work-friction}
where $s$ is the distance travelled along the path, not the size of the displacement. @fig:work-friction-path shows a box pushed across a floor from A to B along two paths. The longer path costs more work against friction. When the box comes back to A, its displacement is zero, but friction has done negative work on every piece of the path.

::: figure fig:work-friction-path {fig=m1-06-work-friction-path width=1}
A box moved across a rough floor from A to B, seen from above. The straight path has length \qty{4}{m} and the bent path \qty{6}{m}. Friction does work in proportion to the length of the path: $-F_{f,k} s$.
:::

This difference between gravity and friction is the subject of @sec:conservative-forces. It decides whether a force can store energy.

## Limits of the model

@eq:work-constant and @eq:work-line-integral treat the body as a point: the force acts where the body is, and the body moves through $\mathrm{d}\mathbf{r}$. For a body that bends or turns, we must use the displacement of the point where the force acts. When you push off a wall, the wall pushes on your hands, but your hands do not move while they touch it. The wall does no work on you, though your body speeds up. @sec:energy-of-systems treats such systems.

::: check chk:work
1. You carry a box of \qty{10}{kg} at constant height across a room, at constant speed. How much work does the force of your arms do on the box?
2. A force $\mathbf{F} = (3, 4)\,\mathrm{N}$ acts while a body moves through $\Delta\mathbf{r} = (2, -1)\,\mathrm{m}$. Find the work.
3. A hiker of mass \qty{70}{kg} climbs \qty{600}{m} up a winding path of length \qty{5}{km}. What work does gravity do on the hiker?
4. A force on the axis $x$ is $F_x = \qty{6}{N}$ from $x = 0$ to $x = \qty{2}{m}$, and then falls along a straight line to zero at $x = \qty{4}{m}$. Find its work from 0 to \qty{4}{m}.
:::
