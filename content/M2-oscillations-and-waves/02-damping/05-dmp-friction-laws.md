---
title: Other laws of friction
---

Pull a block on a spring across a table and let it go. It slides back and forth a few times, stops, and stays where it is. With the drag force $-b\dot{x}$ of @sec:dmp-equation it would never stop. That force takes the same fraction of the amplitude in each swing, so the amplitude falls exponentially. @sec:dmp-decay warned that the drag of air on a swinging body is seldom linear in the speed. Two other forces are more common. Dry friction, at a pivot or between a block and a table, has the same size at every speed. Quadratic drag, the drag of air on a large bob, grows as the square of the speed. In this section we find the decay that each one gives, and we see that the shape of a decay tells which force is at work.

## Dry friction

Put the block of @fig:dmp-dashpot-fbd on a table that is not smooth, and take the dashpot away. While the block slides, the table pushes on it with the [kinetic friction]{.idx key="friction!kinetic"} of M1, Chapter 4, a force of size $F_\mathrm{f} = \mu_k mg$ against the velocity. Its size does not depend on the speed, only on its direction. A loss of this kind is called **dry friction**, or [Coulomb friction]{.idx key="friction!Coulomb"}. We take the coefficient of static friction to be equal to $\mu_k$, so that the block stays at rest wherever the spring pulls it with a force smaller than $F_\mathrm{f}$.

::: derivation der:dmp-coulomb (The decay under dry friction)
Let the block start at rest at $x = A_0$, to the right of equilibrium, with $kA_0 > F_\mathrm{f}$. It moves to the left, so the friction points to the right, and Newton's second law reads
$$ m\ddot{x} = -kx + F_\mathrm{f} = -k\,(x - x_\mathrm{f}) , \qquad x_\mathrm{f} = \frac{F_\mathrm{f}}{k} . $$ {#eq:dmp-coulomb-force}
This is the equation of Chapter 1 with its centre moved to $x = x_\mathrm{f}$. The block makes half a swing of the oscillator of Chapter 1 about that point, with the same $\omega_0 = \sqrt{k/m}$. It starts $A_0 - x_\mathrm{f}$ to the right of the centre, so it stops $A_0 - x_\mathrm{f}$ to the left of it, at $x = -(A_0 - 2x_\mathrm{f})$, after the time $\pi/\omega_0$. On the way back the friction points to the left, and the centre moves to $-x_\mathrm{f}$. Each half swing is half a cycle of the free oscillator about the centre $+x_\mathrm{f}$ or $-x_\mathrm{f}$, and each one makes the turning point smaller by the same amount:
$$ A_{n+1} = A_n - 2x_\mathrm{f} = A_n - \frac{2F_\mathrm{f}}{k} . $$ {#eq:dmp-coulomb-step}
The energy gives the same result. In half a swing the block slides the distance $A_n + A_{n+1}$, and the friction takes the work $F_\mathrm{f}(A_n + A_{n+1})$. That work is the loss of the energy of the spring, $\tfrac12 k(A_n^2 - A_{n+1}^2) = \tfrac12 k(A_n - A_{n+1})(A_n + A_{n+1})$. Divide both sides by $A_n + A_{n+1}$, and @eq:dmp-coulomb-step follows.
:::

Three facts follow from @eq:dmp-coulomb-step, and each one differs from linear drag [@marchewka2004]. First, the amplitude falls by the same amount in each half swing, not by the same fraction. Its envelope is a straight line, which falls by $4x_\mathrm{f}$ in each period. Second, each half swing lasts exactly $\pi/\omega_0$, so dry friction does not change the period at all. Third, the motion stops after a finite number of swings. When a turning point lands within $x_\mathrm{f}$ of equilibrium, the spring pulls with less than $F_\mathrm{f}$, and the block stays there. The band $-x_\mathrm{f} \le x \le x_\mathrm{f}$ is the **dead zone**. The block comes to rest in it, but seldom at $x = 0$.

::: example ex:dmp-coulomb-block (A block that stops)
A block of $\qty{0.50}{kg}$ on a spring of $k = \qty{20}{N/m}$ slides on a table with $\mu_k = 0.020$. It is released from rest at $\qty{10}{cm}$. Where does it stop, and when?

*Solution.* The friction is $F_\mathrm{f} = \mu_k mg = 0.020 \times \qty{0.50}{kg} \times \const{g} = \qty{0.098}{N}$, so $x_\mathrm{f} = F_\mathrm{f}/k = \qty{0.49}{cm}$. Each half swing takes \qty{0.98}{cm} off the turning point: 10.00, 9.02, 8.04 cm, and so on, alternately on the two sides. The ninth turning point is \qty{1.17}{cm} from equilibrium, outside the dead zone, so the block moves on. The tenth is \qty{0.19}{cm} from equilibrium, inside the dead zone, and the block stops there. Ten half swings take $5T$, with $T = 2\pi\sqrt{m/k} = \qty{0.99}{s}$ for $m = \qty{0.50}{kg}$ and $k = \qty{20}{N/m}$, so it stops after \qty{5.0}{s}.

*Check.* A block with linear drag would never stop, and its last swings would be too small to see. Here the motion ends at a definite instant, \qty{2}{mm} from equilibrium, as @fig:dmp-coulomb shows.
:::

::: figure fig:dmp-coulomb {fig=m2-02-coulomb width=1}
The block of @ex:dmp-coulomb-block. (a) The position against time. The turning points lie on two straight lines, and the motion stops after ten half swings, \qty{0.19}{cm} from equilibrium. The shaded band is the dead zone, $|x| \le x_\mathrm{f} = \qty{0.49}{cm}$. (b) The same motion in the plane of $x$ and $v/\omega_0$. Each half swing is a half circle about $+x_\mathrm{f}$ or $-x_\mathrm{f}$.
:::

## Quadratic drag

A bob of a few centimetres that swings through air at some tenths of a metre per second has a Reynolds number of a thousand or more. As @sec:dmp-decay showed, its drag is close to the quadratic law of M1, Chapter 4. We write it as
$$ F = -B\,\dot{x}\,|\dot{x}| , \qquad B = \tfrac12 C_\mathrm{D}\rho S , $$ {#eq:dmp-quadratic-drag}
where $S$ is the area of the bob seen along the motion. We use $S$ and not $A$ for the area, because $A$ is the amplitude in this chapter. The product $\dot{x}|\dot{x}|$ has the size $v^2$ and the sign of the velocity, so the force always opposes the motion. The equation of motion is no longer linear, and it has no solution in closed form. When the loss in each cycle is small, the energy gives the envelope.

::: derivation der:dmp-quadratic-envelope (The envelope under quadratic drag)
When the loss in one cycle is small, the motion during that cycle is close to $x = A\cos\omega_0t$, with the velocity $\dot{x} = -A\omega_0\sin\omega_0t$. The drag takes energy at the rate $|F\dot{x}| = B|\dot{x}|^3$, so in one cycle it takes
$$ \Delta E = BA^3\omega_0^3\int_0^T|\sin\omega_0t|^3\,\mathrm{d}t = BA^3\omega_0^2\int_0^{2\pi}|\sin\theta|^3\,\mathrm{d}\theta = \frac83\,B\omega_0^2A^3 , $$
because $\int_0^\pi\sin^3\theta\,\mathrm{d}\theta = \tfrac43$ and the second half cycle gives the same. The energy is $E = \tfrac12 m\omega_0^2A^2$, so $\mathrm{d}E/\mathrm{d}t = m\omega_0^2A\,\mathrm{d}A/\mathrm{d}t$. Over many cycles $\mathrm{d}E/\mathrm{d}t = -\Delta E/T$ with $T = 2\pi/\omega_0$. Then
$$ m\omega_0^2A\,\frac{\mathrm{d}A}{\mathrm{d}t} = -\frac{\omega_0}{2\pi}\,\frac83\,B\omega_0^2A^3 , \qquad\text{so}\qquad \frac{\mathrm{d}A}{\mathrm{d}t} = -\kappa A^2 , \qquad \kappa = \frac{4B\omega_0}{3\pi m} . $$ {#eq:dmp-kappa}
Divide by $A^2$: the left side is $-\mathrm{d}(1/A)/\mathrm{d}t$. So $1/A$ grows at the constant rate $\kappa$:
$$ \frac{1}{A} = \frac{1}{A_0} + \kappa t . $$ {#eq:dmp-quadratic-envelope}
:::

The amplitude halves at the time $t_1 = 1/(\kappa A_0)$, when $1/A$ has doubled. It halves again only when $1/A$ has doubled once more, after a further $2t_1$, and then after $4t_1$. A large swing loses a large fraction of its amplitude in each cycle, and a small swing a small fraction. The decay starts fast and slows down, and it never stops.

The same method gives the loss of the linear drag of @sec:dmp-energy-q. The rate is $b\dot{x}^2$, and the mean of $\sin^2$ over a cycle is $\tfrac12$, so $\Delta E = \tfrac12 bA^2\omega_0^2T = \pi b\omega_0A^2$. With $E = \tfrac12 m\omega_0^2A^2$ this gives $2\pi E/\Delta E = m\omega_0/b = \omega_0/\gamma$, the $Q$ of @eq:dmp-q.

## Telling the laws apart

The three forces take energy from a cycle in proportion to different powers of the amplitude, $A$, $A^2$ and $A^3$. For dry friction the work in one cycle is $F_\mathrm{f}$ times the path $4A$. The table lists the three cases.

| Force | Energy lost in a cycle | Envelope | Straight line on a plot of |
| --- | --- | --- | --- |
| dry friction, $F_\mathrm{f}$ | $4F_\mathrm{f}A$ | $A_0 - (2F_\mathrm{f}\omega_0/\pi k)\,t$ | $A$ against $t$ |
| linear drag, $b\dot{x}$ | $\pi b\omega_0A^2$ | $A_0e^{-\gamma t/2}$ | $\ln A$ against $t$ |
| quadratic drag, $B\dot{x}\lvert\dot{x}\rvert$ | $\tfrac83 B\omega_0^2A^3$ | $A_0/(1 + \kappa A_0t)$ | $1/A$ against $t$ |

The rule behind the table is general. If the energy lost in a cycle grows as $A^p$, the fraction of the energy lost in a cycle grows as $A^{p-2}$, and $Q = 2\pi E/\Delta E$ goes as $A^{2-p}$. Only linear drag, $p = 2$, gives a $Q$ that does not depend on the amplitude. Under dry friction a large swing has the larger $Q$, and under quadratic drag the smaller one. For the block of @ex:dmp-coulomb-block, $2\pi E/\Delta E = \pi A/4x_\mathrm{f}$ is 16 at the start and only 3 when the amplitude is \qty{2}{cm}. So a single value of $Q$ describes a decay only when its loss is linear, or over a range of amplitudes small enough for $Q$ to stay nearly the same.

So the shape of a decay can name its force, as @sec:dmp-decay promised. @fig:dmp-friction-kinds shows the three decays from the same start. Measure the amplitude of each swing, and plot $A$, $\ln A$ and $1/A$ against time. The plot that gives a straight line names the force, as @fig:dmp-friction-tests shows. In a real oscillator two or three of the forces act together, and then no plot is straight. [Lelas]{.idx key="Lelas, K."} and [Pezer]{.idx key="Pezer, R."} give the envelope when weak forces of all three kinds act at once [@lelas2025]. To first order the rate of decay is a sum, $\mathrm{d}A/\mathrm{d}t = -2F_\mathrm{f}\omega_0/\pi k - \gamma A/2 - \kappa A^2$. Each term wins over a different range: quadratic drag at large amplitude, linear drag in the middle and dry friction at the end. The lab in @sec:dmp-decay-lab uses this sum.

::: figure fig:dmp-friction-kinds {fig=m2-02-friction-kinds width=1 interactive=dmp-friction-kinds}
The same oscillator, $T = \qty{1}{s}$, released from rest at $x_0$ under three kinds of friction. Each one is set so that the amplitude falls at the same rate at the start, by $0.1\,x_0$ per second. (a) Dry friction: a straight envelope, and the motion stops after about \qty{10}{s}. (b) Linear drag: an exponential envelope. (c) Quadratic drag: an envelope that falls fast at first and then more and more slowly. In the moving figure, the reader chooses the force and its strength.
:::

::: figure fig:dmp-friction-tests {fig=m2-02-friction-tests width=1}
The turning points of @fig:dmp-friction-kinds, one dot per half swing, plotted in three ways against time. (a) $A/x_0$ is straight for dry friction. (b) $\ln(A/x_0)$ is straight for linear drag. (c) $x_0/A$ is straight for quadratic drag. In each panel the other two laws bend away from a line.
:::

::: simulation sim:dmp-damped (A damped oscillator) {sim=damped}
The program integrates the equation of motion by the [Runge-Kutta method]{.idx} of order 4, with 1000 steps in each period, from rest at $x_0$. It is tested against the exact solutions in the three regimes of @sec:dmp-regimes. It also reproduces the number of cycles $\sqrt{Q^2 - 1/4}$ in which the amplitude falls to $e^{-\pi}$ of its start, and the turning points under dry friction, each $2x_\mathrm{f}$ closer to the centre than the one before. You set $\gamma/\omega_0$, the start, the dry friction and the quadratic drag, and you see the three envelopes of this section.
:::

::: check chk:dmp-friction-laws
1. A block under dry friction has the turning points 12.0, 10.6 and 9.2 cm. Where is the next one, and what is $x_\mathrm{f}$?
2. Under quadratic drag a swing halves its amplitude in \qty{30}{s}. How long does it take to fall to a quarter of the start?
3. A record of a decay gives a straight line when $\ln A$ is plotted against $t$, over a range of amplitudes of a factor of 5. Which law of friction does that point to?
:::
