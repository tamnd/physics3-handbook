---
title: Amplitude, frequency and phase
---

To describe how a phone bobs on its spring, you have to say three things. How far does it move, how fast does it repeat, and where was it when you started the clock? The cosine that solves @eq:sho has three numbers in it, one for each. This section names them, finds them from the start of the motion, and shows that there is no other solution. Then it draws the solution in two pictures that the rest of the volume uses: the circle of reference and the [phase plane]{.idx}.

## Three numbers

Write the solution of M1 with the natural angular frequency:
$$ x(t) = A\cos(\omega_0 t - \varphi) . $$ {#eq:sho-solution}
The **amplitude** $A$ is the largest displacement. We always take $A \ge 0$, so the body moves between $x = -A$ and $x = +A$. The argument $\omega_0 t - \varphi$ of the cosine is the [phase]{.idx} of the motion. It grows by $2\pi$ in each period, so the motion repeats after $T = 2\pi/\omega_0$. The rate $\omega_0$ at which the phase grows is the **angular frequency**, in radians per second. It is $2\pi$ times the frequency $f = 1/T$:
$$ \omega_0 = 2\pi f = \frac{2\pi}{T} . $$
The **phase constant** $\varphi$ fixes where in its cycle the motion is at $t = 0$. The cosine has its largest value when its argument is zero, so the body reaches $x = +A$ at $t = \varphi/\omega_0$, and again one period later. @fig:sho-reading-a-curve shows how to read the three numbers from a graph.

::: figure fig:sho-reading-a-curve {fig=m2-01-reading-a-curve width=0.9}
How to read the three numbers from a graph of $x(t)$. The amplitude is the height of a crest above the middle line. The period is the time from one crest to the next. The phase constant is $\omega_0$ times the time from $t = 0$ to the first crest.
:::

The phase constant is not an angle in space. A body on a spring moves on a straight line, and nothing in it turns. The phase constant is a time, measured in a unit of one period divided by $2\pi$. @fig:sho-phase-family shows four motions with the same $A$ and $\omega_0$ and four values of $\varphi$. Each curve is the first one moved to the right by $\varphi/\omega_0$. Since $\varphi$ and $\varphi + 2\pi$ give the same motion, we may take $\varphi$ between $0$ and $2\pi$, or between $-\pi$ and $\pi$.

::: figure fig:sho-phase-family {fig=m2-01-phase-family width=0.9}
Four motions with the same amplitude and period and the phase constants $0$, $\pi/2$, $\pi$ and $3\pi/2$. Each curve is the first curve moved to the right by a quarter period more than the one before.
:::

## The second form and the start of the motion

The rule $\cos(a - b) = \cos a\cos b + \sin a\sin b$ turns @eq:sho-solution into a sum:
$$ x(t) = C\cos\omega_0 t + S\sin\omega_0 t , \qquad C = A\cos\varphi , \quad S = A\sin\varphi . $$ {#eq:sho-cs}
The two forms describe the same motions. To go back from $C$ and $S$ to $A$ and $\varphi$, use $A = \sqrt{C^2 + S^2}$, and take for $\varphi$ the angle with $\cos\varphi = C/A$ and $\sin\varphi = S/A$. The rule $\tan\varphi = S/C$ is not enough: it gives the same value for $\varphi$ and for $\varphi + \pi$. Look at the signs of $C$ and $S$ to choose the right one.

The second form is easier to use when you know how a motion starts. Let the body be at $x_0$ with the velocity $v_0$ at $t = 0$. At $t = 0$, @eq:sho-cs gives $x(0) = C$, and its derivative $\dot{x} = -\omega_0 C\sin\omega_0 t + \omega_0 S\cos\omega_0 t$ gives $\dot{x}(0) = \omega_0 S$. So $C = x_0$ and $S = v_0/\omega_0$, and
$$ A = \sqrt{x_0^2 + \left(\frac{v_0}{\omega_0}\right)^2} , \qquad \cos\varphi = \frac{x_0}{A} , \quad \sin\varphi = \frac{v_0}{\omega_0 A} . $$ {#eq:sho-initial}

::: example ex:sho-pull-push (A pull and a push)
The block of @fig:mass-on-spring, with $m = \qty{0.50}{kg}$ and $k = \qty{20}{N/m}$, is pulled to $x_0 = \qty{3.0}{cm}$. At $t = 0$ it gets a push away from the wall, so that $v_0 = \qty{0.20}{m/s}$. Find the amplitude, the phase constant, and the time at which the block first reaches its largest displacement.

*Solution.* The natural angular frequency is $\omega_0 = \sqrt{(\qty{20}{N/m})/(\qty{0.50}{kg})} = \qty{6.32}{rad/s}$. Then $S = v_0/\omega_0 = \qty{3.16}{cm}$, and by @eq:sho-initial
$$ A = \sqrt{(\qty{3.0}{cm})^2 + (\qty{3.16}{cm})^2} = \qty{4.36}{cm} . $$
Both $C$ and $S$ are positive, so $\varphi$ is between $0$ and $\pi/2$: $\cos\varphi = 3.0/4.36$ gives $\varphi = \qty{0.812}{rad}$, or $46.5^\circ$. The block reaches $x = A$ at $t = \varphi/\omega_0 = \qty{0.128}{s}$. @fig:sho-start-data shows the motion.

*Check.* The energy at the start is $\tfrac12 kx_0^2 + \tfrac12 mv_0^2 = \qty{0.0090}{J} + \qty{0.0100}{J} = \qty{0.0190}{J}$. At the turning point all of it is in the spring: $\tfrac12 kA^2 = \tfrac12(\qty{20}{N/m})(\qty{0.0436}{m})^2 = \qty{0.0190}{J}$. The push outward carries the block past its starting point, so $A > x_0$, as it must be.
:::

::: figure fig:sho-start-data {fig=m2-01-start-data width=0.9}
The motion of the example. The dot is the start, and the short line through it has the slope $v_0$. The dashed curve is the motion with the same start and no push, which has $A = x_0$.
:::

## One start, one motion

M1 showed that @eq:sho-solution is a solution. It did not show that every solution has this form; the Lean box of @der:oscillator-solution left that step to this volume. What is missing is a proof that the start fixes the motion.

::: derivation der:sho-uniqueness (One start gives one motion)
Let $x_1(t)$ and $x_2(t)$ both solve $m\ddot{x} = -kx$, with $x_1(0) = x_2(0)$ and $\dot{x}_1(0) = \dot{x}_2(0)$. Their difference $d = x_1 - x_2$ solves the same equation, because the equation is linear: $m\ddot{d} = m\ddot{x}_1 - m\ddot{x}_2 = -kx_1 + kx_2 = -kd$. At $t = 0$, $d = 0$ and $\dot{d} = 0$. Now form the energy of the difference,
$$ E_d(t) = \tfrac12 m\dot{d}^2 + \tfrac12 k d^2 . $$
Its derivative is $\dot{E}_d = m\dot{d}\ddot{d} + kd\dot{d} = \dot{d}\,(m\ddot{d} + kd) = 0$ at each time. A function with the derivative zero at each time is constant, by the [mean value theorem]{.idx}. So $E_d(t) = E_d(0) = 0$ for all $t$. But $E_d$ is a sum of two terms that are never negative, and the sum is zero only when both are zero. So $d(t) = 0$ for all $t$, and $x_1 = x_2$.
:::

::: lean der:sho-uniqueness
Lean checks this derivation for two motions on a line, with the mass $m > 0$ and the spring constant $k > 0$. Each motion has a position, a velocity and an acceleration, each the derivative of the one before, and each obeys the second law with the force $-kx$. If the two motions have the same position and the same velocity at $t = 0$, then Lean shows $x_1(t) = x_2(t)$ at each time. For the step from the derivative zero to a constant function, Lean uses a theorem of Mathlib that comes from the mean value theorem.
:::

It follows that every solution of @eq:sho has the form @eq:sho-solution. Take any solution, and read its $x_0$ and $v_0$ at $t = 0$. @eq:sho-initial gives an $A$ and a $\varphi$, and the cosine with these numbers has the same start. By @der:sho-uniqueness the two are the same motion. The same idea is the [uniqueness theorem]{.idx} for linear differential equations of Math 3.0 (math3:N4). It is also the reason why mechanics can predict at all: the position and the velocity now fix the whole future of the oscillator.

The phase plane shows this as a picture. Plot the state of the oscillator, the pair $(x, \dot{x})$, as a point, as in @fig:sho-phase-plane. As time goes on, the point moves. By @eq:sho-solution, $x = A\cos(\omega_0 t - \varphi)$ and $\dot{x}/\omega_0 = -A\sin(\omega_0 t - \varphi)$, so the point moves on the ellipse $x^2/A^2 + \dot{x}^2/(\omega_0 A)^2 = 1$, clockwise, once in each period. Each state lies on one ellipse, so the paths of two different motions never cross. The ellipses are the curves of constant energy, as @sec:sho-energy shows.

::: figure fig:sho-phase-plane {fig=m2-01-phase-plane width=0.75}
The phase plane of the block of the example: the velocity against the position. Each ellipse is one motion, and the state moves on it clockwise. The dot is the start of the example, and the thick ellipse is its motion.
:::

## The circle of reference

Stick a small ball on the rim of a turntable, and look at it from the side, level with the table. The ball goes round, but you see it move back and forth along a line. To describe what you see, let a point $P$ move counterclockwise on a circle of radius $A$ with the constant angular velocity $\omega_0$. Let its angle from the $x$ axis be $\omega_0 t - \varphi$. The shadow of $P$ on the $x$ axis is at $x = A\cos(\omega_0 t - \varphi)$, which is @eq:sho-solution. This circle is the **circle of reference** of the motion (@fig:sho-circle). The oscillator moves as the shadow of a point on a circle.

::: figure fig:sho-circle {fig=m2-01-circle width=1 interactive=sho-circle}
(a) The point $P$ turns on the circle of reference at the angular velocity $\omega_0$, and its shadow $Q$ moves on the $x$ axis. The arrows at $P$ are its velocity and its acceleration; the arrows at $Q$ are their parts along $x$. (b) The position of the shadow against time. On the site, the reader sets $A$, $\omega_0$ and $\varphi$ with sliders, and moves the time with a fourth slider to watch the shadow draw the curve.
:::

The circle gives the velocity and the acceleration with no calculus. The point $P$ has the speed $A\omega_0$, along the tangent of the circle. Its acceleration is the [centripetal acceleration]{.idx} of M1 Chapter 2, $A\omega_0^2$, toward the centre (@eq:centripetal-acceleration). The shadow has the $x$ parts of both:
$$ \dot{x} = -A\omega_0\sin(\omega_0 t - \varphi) , \qquad \ddot{x} = -A\omega_0^2\cos(\omega_0 t - \varphi) = -\omega_0^2 x . $$ {#eq:sho-velocity}
These are the derivatives of @eq:sho-solution, as they must be.

## Velocity and acceleration

Write the velocity as a cosine: $-\sin u = \cos(u + \pi/2)$, so $\dot{x} = A\omega_0\cos(\omega_0 t - \varphi + \pi/2)$. The velocity is an oscillation with the same angular frequency, the amplitude $A\omega_0$, and a phase that is ahead of the phase of $x$ by $\pi/2$. It reaches its crest a quarter period before $x$ does. Two oscillations a quarter period apart are in [phase quadrature]{.idx}. The acceleration is $-\omega_0^2 x$: it is ahead of $x$ by $\pi$, half a period, so it is always opposite to the displacement. @fig:sho-xva shows the three curves.

::: figure fig:sho-xva {fig=m2-01-xva width=0.9}
The position, the velocity and the acceleration of one oscillator against time, on one time axis. The dashed lines mark a turning point and a pass through the middle. At a turning point the speed is zero and the acceleration is largest; in the middle the speed is largest and the acceleration is zero.
:::

The largest speed is $A\omega_0$, at the middle of the swing, and the largest acceleration is $A\omega_0^2$, at the turning points. At a turning point the speed is zero, but the acceleration is not: the spring pulls hardest there.

::: example ex:sho-phone-max (The phone at its fastest)
In the lab of this chapter, the phone bobs with the period $T = \qty{0.60}{s}$ and the amplitude $A = \qty{3.0}{cm}$. Find its largest speed and its largest acceleration. How far does the spring stretch at rest?

*Solution.* $\omega_0 = 2\pi/T = \qty{10.5}{rad/s}$. The largest speed is $A\omega_0 = (\qty{0.030}{m})(\qty{10.47}{rad/s}) = \qty{0.31}{m/s}$, and the largest acceleration is $A\omega_0^2 = \qty{3.3}{m/s^2}$, a third of $g$. By @eq:sho-sag the stretch at rest is $\Delta = \const{g}/\omega_0^2 = \qty{8.9}{cm}$.

*Check.* At the top of the swing the spring is stretched by $\Delta - A = \qty{5.9}{cm}$, so it still pulls. If $A$ were larger than $\Delta$, the spring would go slack at the top and the motion would stop being simple harmonic. The condition $A < \Delta$ is the same as $A\omega_0^2 < g$. A rubber band, which cannot push, must keep it.
:::

::: check chk:sho-solution
1. A body moves as $x = (\qty{5.0}{cm})\cos(4.0t - \pi/3)$, with $t$ in seconds. Find $A$, $\omega_0$, $T$, $\varphi$, $x(0)$, and the first time after $t = 0$ at which $x = A$.
2. A body passes $x = 0$ at $t = 0$ and moves toward $-x$. What is its phase constant?
3. At which points of the swing is the speed largest? Where is the acceleration zero?
:::
