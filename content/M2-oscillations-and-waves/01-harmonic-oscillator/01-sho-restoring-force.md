---
title: The linear restoring force
---

Pull a soft spring a little, then pull it twice as far. The second pull takes about twice the force. M1 Chapter 4 put a block of mass $m$ on such a spring, of constant $k$, on a level table with no friction (@fig:mass-on-spring). [Hooke's law]{.idx}, @eq:hooke, gives the force $F_x = -kx$ when the spring is stretched by $x$, and Newton's second law then gives @eq:oscillator, $m\ddot{x} = -kx$. @der:oscillator-solution showed that $x = A\cos(\omega t - \varphi)$ solves this equation for every $A$ and every $\varphi$, with $\omega = \sqrt{k/m}$ (@eq:oscillator-omega). We take those results as known, and ask what they mean, how far they reach, and whether there are other solutions.

## Forces that pull back

The force of the spring always points toward the position $x = 0$, where the block can stay at rest, and its size grows in proportion to the distance from that position. A force that pushes a body back toward a position of equilibrium is a **restoring force**. When its size is proportional to the displacement, it is a [linear restoring force]{.idx key="restoring force!linear"}. The motion that a linear restoring force gives is **simple harmonic motion**. Divide @eq:oscillator by $m$:
$$ \ddot{x} = -\omega_0^2 x , \qquad \omega_0 = \sqrt{\frac{k}{m}} . $$ {#eq:sho}
The equation says that the acceleration is proportional to the displacement and opposite to it. The constant $\omega_0$ is the [natural angular frequency]{.idx} of the oscillator, the angular frequency with which it moves when nothing drives it. M1 wrote $\omega$ for it. This volume writes $\omega_0$, because Chapter 3 drives oscillators at other angular frequencies, and $\omega$ is the angular frequency of the drive there.

Few real forces are exactly linear. But near a stable position of equilibrium, almost every restoring force is close to linear. @der:small-oscillations in M1 Chapter 6 showed why. Near a minimum $x_0$ of the potential energy $U$, the graph of $U$ is close to a parabola, so the force $-\mathrm{d}U/\mathrm{d}x$ is close to a straight line through $x_0$. The curvature of the potential at its minimum takes the place of $k$. So @eq:sho describes the small motions of almost every system near a stable equilibrium. That is why this chapter is the first chapter of a volume on oscillations and waves.

Compare the three restoring forces of @fig:sho-force-curves. The steel spring follows its straight line far out. The [rubber band]{.idx} gets stiffer when it is stretched far, so its force grows faster than the line. The pendulum gets softer: its restoring force is $mg\sin\theta$, which grows slower than $\theta$. Near zero all three are straight lines, and for small motions all three are simple harmonic.

::: figure fig:sho-force-curves {fig=m2-01-force-curves width=1}
The restoring force against the displacement for three systems: a steel spring, a rubber band that holds a weight, and the weight of a pendulum bob along its arc. Each force is divided by its slope at zero, so the three curves have the same tangent there (dashed). Look at where each curve leaves the tangent, and in which direction.
:::

## The hanging spring

In the lab of this chapter the phone hangs from the spring, so gravity acts too (@fig:sho-hanging-spring). Does gravity change the motion?

::: figure fig:sho-hanging-spring {fig=m2-01-hanging-spring width=1}
(a) The spring with no load; its lower end is at $y = 0$. (b) A body of mass $m$ hangs at rest; the spring is stretched by $\Delta = mg/k$. (c) The body is moved up by $x$ from its new position of rest. The free-body diagrams show the two forces on the body in (b) and (c).
:::

::: derivation der:sho-hanging (A body on a vertical spring)
Let the axis $y$ point up, with $y = 0$ at the lower end of the spring with no load, as in @fig:sho-hanging-spring. A body of mass $m$ on the spring feels the spring force $-ky$ and its weight $-mg$. Newton's second law gives
$$ m\ddot{y} = -ky - mg . $$
The body can stay at rest where the right side is zero, at $y_\text{eq} = -mg/k$. The spring is then stretched by $\Delta = mg/k$. Now measure the position from this point of rest: $x = y - y_\text{eq}$, so $y = x - mg/k$ and $\ddot{y} = \ddot{x}$. Then
$$ m\ddot{x} = -k\left(x - \frac{mg}{k}\right) - mg = -kx . $$
This is @eq:oscillator again. Gravity moves the position of rest down by $\Delta$, but it does not change the equation of motion about that position.
:::

::: lean der:sho-hanging
Lean checks this derivation for any motion on a line that obeys the second law with the force $-ky - mg$, for $k \ne 0$ and any real $m$ and $g$. It shows that the force is zero at $y_\text{eq} = -mg/k$. It also shows that the motion with the position $x = y + mg/k$, and with the same velocity and acceleration, obeys the second law with the force $-kx$.
:::

The stretch at rest gives the period with no clock. From $\Delta = mg/k$ we get $k/m = g/\Delta$, so
$$ \omega_0 = \sqrt{\frac{g}{\Delta}} , \qquad T = 2\pi\sqrt{\frac{\Delta}{g}} . $$ {#eq:sho-sag}
A body that stretches its spring by \qty{25}{cm} bobs with the period \qty{1.0}{s}. A stiff spring that stretches by \qty{1}{mm} under the same body bobs 16 times faster.

::: example ex:sho-car (A car on its springs)
A car of mass \qty{1200}{kg} rests on four springs that together have the constant $k = \qty{80}{kN/m}$, as in @fig:sho-car. Find the period of its motion up and down, how far the springs compress when the car is put on them, and the period with a driver of \qty{80}{kg} in the car.

*Solution.* By @eq:sho, $\omega_0 = \sqrt{k/m} = \sqrt{(\qty{8.0e4}{N/m})/(\qty{1200}{kg})} = \qty{8.16}{rad/s}$, so $T = 2\pi/\omega_0 = \qty{0.770}{s}$ and $f = 1/T = \qty{1.30}{Hz}$. The springs compress by $\Delta = mg/k = (\qty{1200}{kg})(\const{g})/(\qty{8.0e4}{N/m}) = \qty{0.147}{m}$. With the driver, $T = 2\pi\sqrt{(\qty{1280}{kg})/(\qty{8.0e4}{N/m})} = \qty{0.795}{s}$.

*Check.* @eq:sho-sag gives $T = 2\pi\sqrt{(\qty{0.1472}{m})/\const{g}} = \qty{0.770}{s}$, the same. The driver adds 7 percent to the mass and about 3 percent to the period, because $T$ grows as $\sqrt{m}$. This model car bounces for ever after a bump. A real car has a [shock absorber]{.idx} at each wheel, which takes the energy away; Chapter 2 is about such losses.
:::

::: figure fig:sho-car {fig=m2-01-car width=0.9}
(a) A car on its springs. (b) The model of the example: one body on one spring with the stiffness of all four. The springs are shorter by $\Delta$ under the car than with no load.
:::

## Why the period does not depend on the amplitude

In question (a) of @fig:sho-predict, the two motions take the same time. This may surprise you, because the larger swing has twice as far to go. But at each stage of the larger swing the spring also pulls twice as hard. Two short arguments show that the period stays the same, and each one shows something different.

The first argument uses the form of @eq:sho. Suppose that $x(t)$ solves it. Multiply $x$ by a constant $\lambda$. Then $\ddot{x}$ is multiplied by $\lambda$ too, and $\lambda\ddot{x} = -\omega_0^2(\lambda x)$ holds. So $\lambda x(t)$ is also a solution. A pull that is twice as large gives the same curve, twice as tall, with its zeros at the same times (@fig:sho-scaling). The period is the same. The argument works because the equation is linear: each term contains $x$ or one of its derivatives once, to the first power.

::: figure fig:sho-scaling {fig=m2-01-scaling width=0.85}
Two motions of the same oscillator, let go from rest at $x = A$ and at $x = 2A$. The large curve is the small one stretched up and down; it crosses zero at the same times.
:::

The second argument uses [units]{.idx key="dimensional analysis"}. The period can depend only on $m$, $k$ and the amplitude $A$. The unit of $k$ is $\mathrm{N/m} = \mathrm{kg/s^2}$. The only product of powers of $m$ and $k$ with the unit of a time is $\sqrt{m/k}$. The amplitude is the only quantity with the unit metre, so no product of powers that contains it can be a time. So $T = C\sqrt{m/k}$, where $C$ is a pure number; the solution of M1 gives $C = 2\pi$.

Both arguments fail for a pendulum, and it helps to see where. The equation of a pendulum contains $\sin\theta$, which is not linear in $\theta$. The amplitude of a pendulum is an angle, a pure number, and a pure number can enter the period through any function. For a spring with the force $-k_3 x^3$ the units argument gives an answer too. The constant $k_3$ has the unit $\mathrm{kg/(m^2\,s^2)}$, and the only time that $m$, $k_3$ and $A$ make is $\sqrt{m/k_3}/A$. A larger swing on such a spring takes less time.

::: check chk:sho-restoring-force
1. A spring stretches by \qty{4.0}{cm} when a body hangs from it at rest. Find the period of the body on the spring.
2. Which of these forces give simple harmonic motion about some position: $F_x = -5x$, $F_x = -5x + 2$, $F_x = -5x^3$, $F_x = 5x$ (in newtons, with $x$ in metres)?
3. A spring is cut into two equal halves. What happens to the spring constant, and to the period of the same body on one half?
:::
