---
title: Running fast
---

A sprinter at top speed covers ten metres or more in each second. What sets this speed? The first guess of most people is that a fast runner moves the legs faster. In this section we see that the measurements say something else: fast runners push down harder on the ground, in a shorter contact. We build a model of one step from the impulse of @sec:jmp-standing-jump, and we use it to estimate the force under the feet of Usain Bolt.

## One step

Running is a series of jumps from one leg to the other. Each step has two parts. In the contact, one foot is on the ground for the contact time $t_\mathrm{c}$. In the flight, no foot touches the ground, for the aerial time $t_\mathrm{a}$. Then the other foot lands, and the next step starts. The step length $L_\mathrm{s}$ is the distance that the body moves in one step, and the step frequency $f_\mathrm{s}$ is the number of steps in each second. At a steady speed $v$,
$$ f_\mathrm{s} = \frac{1}{t_\mathrm{c} + t_\mathrm{a}} , \qquad v = L_\mathrm{s} f_\mathrm{s} . $$ {#eq:jmp-step}
A runner can go faster with longer steps, with more steps in each second, or with both. The equation does not say which. For that we need the forces.

@fig:jmp-stride-forces shows the forces on a runner at five instants of one step. In the flight only the weight $W = mg$ acts, and the centre of mass moves on a parabola, as in @mod:projectile. In the contact the ground also pushes on the foot. At touch-down the foot lands ahead of the hip, and the ground force points up and back: it brakes the runner. Near the middle of the contact the foot is under the hip, and the force points straight up and is largest. At the end of the contact the foot is behind the hip, and the force points up and forward.

::: figure fig:jmp-stride-forces {fig=b1-02-stride-forces width=1}
The forces on a runner at five instants of one step, from the spring-mass model of @sec:jmp-legs-as-springs, a model and not a measurement: a body of $\qty{70}{kg}$ on a spring leg at $\qty{5}{m/s}$. The arrow $F$ along the leg is the ground force on the body, and $W$ is the weight, drawn to the same scale. The ground brakes the body in the first half of the contact and pushes it forward in the second half. In the flight only the weight acts. The five drawings are set side by side, not at their true places along the track.
:::

At a steady speed the braking and the forward push cancel over a step, apart from a small push that makes up for the drag of the air. The forward force matters most at the start of a race, when the runner speeds up; M1 modelled it with @mod:sprinter. At top speed the large force is the vertical one, the force that keeps the runner off the ground. This section is about that force.

## The force of a step

::: derivation der:jmp-step-force (The mean force in the contact)
Take one step of a runner at a steady speed on level ground, from one touch-down to the next. At the start and at the end of the step the centre of mass is at the same height and has the same vertical velocity. So the vertical momentum does not change over the step, and by @eq:impulse-momentum the vertical impulse of all the forces on the runner is zero. The weight acts for the whole step, the time $t_\mathrm{c} + t_\mathrm{a}$. The vertical ground force $F_\mathrm{N}$ acts only during the contact. Let $\bar F_\mathrm{c}$ be the mean of $F_\mathrm{N}$ over the contact. Then
$$ \bar F_\mathrm{c}\, t_\mathrm{c} - W (t_\mathrm{c} + t_\mathrm{a}) = 0 , $$
so
$$ \frac{\bar F_\mathrm{c}}{W} = 1 + \frac{t_\mathrm{a}}{t_\mathrm{c}} . $$ {#eq:jmp-step-force}
:::

The result holds for a steady run on level ground, with each step like the last. It says nothing about the muscles, so it holds for a jogger, for a sprinter and for a hopping kangaroo. In the short contact the ground must give all the upward impulse that the weight takes away over the whole step. A runner who spends twice as long in the air as on the ground needs a mean force of three times the weight during the contact.

Weyand and his colleagues measured the vertical force of seven athletes at their top speed, on a treadmill with a force plate under the belt [@weyand2010]. The mean force over the contact was $2.08\,W$, and the contact time was $\qty{0.108}{s}$. By @eq:jmp-step-force, $t_\mathrm{a}/t_\mathrm{c} = 2.08 - 1 = 1.08$, so
$$ t_\mathrm{a} = 1.08 \times \qty{0.108}{s} = \qty{0.117}{s} . $$
These athletes were in the air for a little more than half of each step.

The force in the contact is not constant. It rises from zero at touch-down to a peak and falls to zero at take-off. A half sine is a simple model of this shape, and @sec:jmp-legs-as-springs shows where it comes from. The mean of a half sine is $2/\pi$ of its peak, so the peak is $\pi/2 = 1.571$ times the mean. For the mean of $2.08\,W$ this gives a peak of $3.27\,W$. The measured peak was $3.62\,W$ [@weyand2010], so the real force is more peaked than a half sine. The model gives the size of the peak to about 10 percent.

## Legs that swing in the same time

The swing time $t_\mathrm{sw}$ of a leg is the time from its toe-off to its next touch-down. While this leg swings forward through the air, the body flies, the other foot makes its contact, and the body flies again. So
$$ t_\mathrm{sw} = t_\mathrm{c} + 2 t_\mathrm{a} . $$ {#eq:jmp-swing}
For the athletes of Weyand and his colleagues, $t_\mathrm{sw} = \qty{0.108}{s} + 2 \times \qty{0.117}{s} = \qty{0.341}{s}$.

In an earlier study Weyand and his colleagues compared 33 runners with top speeds from $\qty{6.2}{m/s}$ to $\qty{11.1}{m/s}$ [@weyand2000]. At the top speed of each runner they measured the swing time and the mean vertical force over the contact. The swing time did not change with the top speed. The force did: their fit gave a mean force per weight 1.26 times larger for a runner with a top speed of $\qty{11.1}{m/s}$ than for one with $\qty{6.2}{m/s}$ [@weyand2000]. Fast runners do not swing their legs forward faster than slow runners. They push down harder.

::: model mod:jmp-runner (The runner at top speed)
A runner of weight $W$ runs at a steady top speed $v$ on level ground. The model assumes that:

- every step is the same, so @eq:jmp-step-force holds;
- while the foot is on the ground the body moves a fixed contact length $L_\mathrm{c}$, about the length of the leg, so that $t_\mathrm{c} = L_\mathrm{c}/v$;
- the swing time $t_\mathrm{sw}$ is the same for all runners at all speeds, so that $t_\mathrm{a} = (t_\mathrm{sw} - t_\mathrm{c})/2$ by @eq:jmp-swing;
- the two legs do the same work.

We take the model values $t_\mathrm{sw} = \qty{0.34}{s}$, from the measurements above, and $L_\mathrm{c} = \qty{1.0}{m}$.
:::

Put $t_\mathrm{c}$ and $t_\mathrm{a}$ of the model into @eq:jmp-step-force:
$$ \frac{\bar F_\mathrm{c}}{W} = 1 + \frac{t_\mathrm{sw} - t_\mathrm{c}}{2 t_\mathrm{c}} = \frac{t_\mathrm{sw} + t_\mathrm{c}}{2 t_\mathrm{c}} = \frac{v\, t_\mathrm{sw} + L_\mathrm{c}}{2 L_\mathrm{c}} . $$
Solve for the speed:
$$ v = \frac{L_\mathrm{c}}{t_\mathrm{sw}} \left( \frac{2 \bar F_\mathrm{c}}{W} - 1 \right) . $$ {#eq:jmp-top-speed}
In the model the top speed grows on a straight line with the mean force per weight. A faster runner has a shorter contact, but the leg needs the same time to swing, so the body must fly for longer. Only a larger force in the shorter contact gives the longer flight. The step length follows from @eq:jmp-step and @eq:jmp-step-force:
$$ L_\mathrm{s} = v (t_\mathrm{c} + t_\mathrm{a}) = v\, t_\mathrm{c} \left(1 + \frac{t_\mathrm{a}}{t_\mathrm{c}}\right) = \frac{\bar F_\mathrm{c}}{W}\, L_\mathrm{c} . $$ {#eq:jmp-step-length}
A runner who pushes with a mean force of $2\,W$ moves two contact lengths in each step: one on the ground and one in the air.

@fig:jmp-grf-speeds shows the force of the model runner over one step at three top speeds. At $\qty{6.2}{m/s}$ the contact lasts $\qty{0.161}{s}$ and the flight $\qty{0.089}{s}$, and the mean force is $1.55\,W$. At $\qty{11.1}{m/s}$ the contact lasts $\qty{0.090}{s}$ and the flight $\qty{0.125}{s}$, and the mean force is $2.39\,W$. The faster runner is on the ground for a shorter time and in the air for a longer time.

::: figure fig:jmp-grf-speeds {fig=b1-02-grf-speeds width=0.9}
The vertical ground force per weight over one step of the model runner of @mod:jmp-runner, with $L_\mathrm{c} = \qty{1.0}{m}$ and $t_\mathrm{sw} = \qty{0.34}{s}$, at three top speeds; a model, not a measurement. Each contact is a half sine with the mean force of @eq:jmp-step-force, and the dot marks the end of the step. The dashed line is the weight. At $\qty{11.1}{m/s}$ the contact is shorter and the peak higher than at $\qty{6.2}{m/s}$.
:::

The model gives a mean force 1.54 times larger at $\qty{11.1}{m/s}$ than at $\qty{6.2}{m/s}$, but the measured ratio is 1.26. The two values differ by 22 percent. The model takes the same contact length at all speeds, and the contact length of real runners changes with speed. So the model gets the direction of the change right but not its size. A test with fewer unknowns comes from the same study. Five runners ran at top speed on a treadmill tilted down by $\qty{6}{°}$ and up by $\qty{9}{°}$ [@weyand2000]. Downhill they reached $\qty{9.96}{m/s}$ with a mean force of $2.30\,W$; uphill, $\qty{7.10}{m/s}$ with $1.76\,W$. Their swing times differed by 8 percent [@weyand2000]. For the same runner $L_\mathrm{c}$ and $t_\mathrm{sw}$ are nearly the same on the two slopes, so by @eq:jmp-top-speed the ratio of the speeds is
$$ \frac{2 \times 2.30 - 1}{2 \times 1.76 - 1} = \frac{3.60}{2.52} = 1.43 , $$
against the measured $9.96/7.10 = 1.40$. On a slope the mean force on the belt balances the part of the weight across the belt, $W\cos\theta$, not $W$. For these angles $\cos\theta$ is more than 0.98, so the correction is small. @fig:jmp-top-speed shows the top speed that @eq:jmp-top-speed gives for each mean force, for two contact lengths.

::: figure fig:jmp-top-speed {fig=b1-02-top-speed width=0.9}
The top speed against the mean force over the contact per weight, from @eq:jmp-top-speed with $t_\mathrm{sw} = \qty{0.34}{s}$, for $L_\mathrm{c} = \qty{1.0}{m}$ and $\qty{1.2}{m}$; the lines are a model. The two black dots are measured: runners at top speed downhill and uphill on a tilted treadmill [@weyand2000]. The dot labelled Bolt is the model value of @ex:jmp-bolt-force. The dashed lines mark $\qty{6.2}{m/s}$ and $\qty{11.1}{m/s}$, the range of the top speeds of the 33 runners of the same study.
:::

::: example ex:jmp-bolt-force (The force under Bolt's foot)
Usain Bolt ran from 60 to $\qty{70}{m}$ of his world record in $\qty{0.81}{s}$, at $\qty{12.35}{m/s}$ (M1, @ex:bolt-intervals). Use @mod:jmp-runner with $t_\mathrm{sw} = \qty{0.34}{s}$. Find the mean and the peak force per weight in his contact, his step length and his step frequency, first with $L_\mathrm{c} = \qty{1.0}{m}$ and then with $L_\mathrm{c} = \qty{1.2}{m}$ for his long legs.

With $L_\mathrm{c} = \qty{1.0}{m}$ the contact time is $t_\mathrm{c} = \qty{1.0}{m}/\qty{12.35}{m/s} = \qty{0.0810}{s}$, and the aerial time is
$$ t_\mathrm{a} = \frac{\qty{0.34}{s} - \qty{0.0810}{s}}{2} = \qty{0.1295}{s} . $$
By @eq:jmp-step-force, $\bar F_\mathrm{c}/W = 1 + 0.1295/0.0810 = 2.60$, and a half sine has the peak $1.571 \times 2.60 = 4.08$ times the weight. By @eq:jmp-step-length the step length is $2.60 \times \qty{1.0}{m} = \qty{2.60}{m}$, and the step frequency is $1/(\qty{0.2105}{s}) = \qty{4.75}{1/s}$.

<!-- phb:allow N004 the second case of the example, with L_c = 1.2 m, gives t_c and t_a new values -->
With $L_\mathrm{c} = \qty{1.2}{m}$, $t_\mathrm{c} = \qty{0.0972}{s}$ and $t_\mathrm{a} = \qty{0.1214}{s}$, so $\bar F_\mathrm{c}/W = 2.25$ and the peak is $3.53\,W$. The step length is $\qty{2.70}{m}$ and the frequency $\qty{4.57}{1/s}$. As a check, $\qty{2.70}{m} \times \qty{4.57}{1/s} = \qty{12.3}{m/s}$.

The longer leg needs a mean force of $2.25\,W$ in place of $2.60\,W$ for the same speed. A long contact length gives a long contact time at the same speed, and with it a smaller force.
:::

What stops a runner from going faster? By @eq:jmp-top-speed, a larger force would give a larger speed. Weyand and his colleagues asked whether the legs reach the largest force that they can give. Their athletes also hopped forward on one leg at top speed. In the hop the mean force was $2.71\,W$ and the peak $4.20\,W$, both larger than in running [@weyand2010]. So the legs can push harder than they do in a sprint. The difference was in the time: the hopping contacts lasted $\qty{0.160}{s}$, against $\qty{0.108}{s}$ in running. They concluded that the limit to speed is the shortest time in which a leg can give a large force, not the largest force [@weyand2010]. In @mod:jmp-runner, a faster run needs a larger force in a shorter contact, and the muscles cannot raise the force fast enough.

The model also shows why the guess of faster legs is not right. A shorter swing time would raise the speed too, by @eq:jmp-top-speed. But the swing times of slow and fast runners were the same [@weyand2000]. Swinging a leg forward is something that most people can do about as fast as a sprinter. Pushing $2.5$ times the body weight into the ground in less than a tenth of a second is not.

::: check chk:jmp-running
1. A jogger has $t_\mathrm{c} = \qty{0.25}{s}$ and $t_\mathrm{a} = \qty{0.10}{s}$. What is the mean vertical force in the contact, as a multiple of the weight? What is the step frequency?
2. In @mod:jmp-runner with $L_\mathrm{c} = \qty{1.0}{m}$ and $t_\mathrm{sw} = \qty{0.34}{s}$, what mean force per weight does a runner need for a top speed of $\qty{8}{m/s}$? For $\qty{10}{m/s}$?
3. At a steady top speed, why does the forward part of the ground force add up to nearly zero over a step, while the vertical part adds up to the weight times the step time?
4. A runner on the Moon, where the weight is one sixth of that on the Earth, keeps the same contact and swing times. By @eq:jmp-step-force, what happens to the mean force in the contact?
:::
