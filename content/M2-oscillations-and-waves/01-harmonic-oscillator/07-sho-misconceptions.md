---
title: Misconceptions
---

Five [wrong ideas]{.idx key="misconceptions!about the oscillator"} about the oscillator are common, also among students who can solve the problems of this chapter. Each one below comes with the evidence against it.

::: misconception mis:sho-larger-swing-longer (A larger swing takes longer)
A larger swing has a longer path, but the force at each point is larger in the same proportion, and the two effects cancel. On a linear spring the period does not depend on the amplitude at all. A pull twice as large gives the same curve twice as tall, with its zeros at the same times (@fig:sho-scaling, @sec:sho-restoring-force). The idea is right for a pendulum, whose force is not linear in the angle, but the effect is small: at $60^\circ$ the period is 7 percent longer than for a small swing (@ex:sho-pendulum-60, @fig:sho-pendulum-amplitude).
:::

::: misconception mis:sho-force-at-middle (The force is largest in the middle, where the speed is largest)
The force of a spring is $-kx$. It is zero in the middle, at $x = 0$, and largest in size at the turning points (@eq:sho, @sec:sho-restoring-force). With the speed it is the other way round: it is largest in the middle and zero at the turning points, as @eq:sho-energy shows. @fig:sho-misc-speed-force draws the two against the position. The force does not follow the speed. It follows the displacement and changes the speed. On the way to the middle it speeds the body up, and on the way out it slows it down.
:::

::: figure fig:sho-misc-speed-force {fig=m2-01-misc-speed-force width=0.8}
The speed and the force of an oscillator against its position, each as a fraction of its largest value. The dots mark the middle and the two turning points.
:::

::: misconception mis:sho-turning-point-at-rest (At a turning point the acceleration is zero, because the body is at rest)
At a turning point the velocity is zero for an instant, but it is changing at its fastest rate: from a velocity toward the turning point to a velocity away from it. The acceleration is $-\omega_0^2 x$, largest in size at $x = \pm A$ (@eq:sho-velocity, @sec:sho-solution). In @fig:sho-xva, the second dashed line crosses the velocity at zero and the acceleration at its crest. A body that is at rest for an instant is not a body in equilibrium. A phone at the bottom of its swing shows its largest acceleration, as in @fig:sho-opening.
:::

::: misconception mis:sho-phase-angle (The phase constant is an angle in space)
A body on a spring moves on a straight line, and nothing in it turns. The phase constant is a time, measured in the unit $T/2\pi$: it says when the body reaches $x = +A$ (@sec:sho-solution). The four motions of @fig:sho-phase-family have the same path and differ only in their timing. The angle in the circle of reference (@fig:sho-circle) and the angle of the arrow in the complex plane (@sec:sho-complex) are pictures of this time, not directions in the room. A pendulum does turn, but its phase constant is not its angle either: the angle of a pendulum is $\theta$, and its amplitude is $\theta_0$.
:::

::: misconception mis:sho-heavy-faster (A heavier body on the same spring swings faster, because gravity pulls it harder)
The period on a spring is $2\pi\sqrt{m/k}$, with no $g$ in it (@eq:sho). Gravity on a hanging body moves the position of rest down by $mg/k$ and does nothing else (@der:sho-hanging, @fig:sho-hanging-spring). A heavier body has more inertia for the same spring force, so it swings more slowly. @lab:sho-phone-spring shows this: $T^2$ grows in a straight line with the hanging mass (@fig:sho-lab-fit). The same spring gives the same period on the Moon, and in orbit, where @exr:sho-space-scale uses it to measure a mass.
:::
