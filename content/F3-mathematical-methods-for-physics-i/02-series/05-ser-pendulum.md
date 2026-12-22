---
title: The period of a pendulum
---

Now the tools of the chapter come together on one problem: the period of a pendulum at any amplitude. School physics gives $T_0 = 2\pi\sqrt{L/g}$, and M2, Chapter 1 adds the first correction $\theta_0^2/16$. This section derives the exact period as an integral, expands it in a series, and finds out how large an amplitude is small.

## The period as an integral

A small mass $m$ hangs on a light string of length $L$. Its angle from the vertical is $\theta$, and it is released from rest at the amplitude $\theta_0$ (@fig:ser-pendulum-geometry). The speed of the mass is $L\dot\theta$, and its height above the lowest point is $L(1 - \cos\theta)$. Energy is conserved, so the energy at the angle $\theta$ equals the energy at the release:
$$ \frac12 m L^2 \dot\theta^2 - m g L\cos\theta = -m g L\cos\theta_0 . $$ {#eq:ser-pendulum-energy}
Solve for the angular speed:
$$ \dot\theta = \sqrt{\frac{2g}{L}}\,\sqrt{\cos\theta - \cos\theta_0} . $$
The mass moves from $\theta = 0$ to $\theta_0$ in a quarter of a period. In the time $\mathrm{d}t$ the angle changes by $\mathrm{d}\theta = \dot\theta\,\mathrm{d}t$, so $\mathrm{d}t = \mathrm{d}\theta/\dot\theta$, and the quarter period is the sum of these times:
$$ T = 4\sqrt{\frac{L}{2g}} \int_0^{\theta_0} \frac{\mathrm{d}\theta}{\sqrt{\cos\theta - \cos\theta_0}} . $$ {#eq:ser-period-angle}
This is exact for any amplitude below $180^\circ$. No small-angle rule has been used.

::: figure fig:ser-pendulum-geometry {fig=f3-02-pendulum-geometry width=0.85}
A pendulum of length $L$ with a mass $m$, released from rest at the amplitude $\theta_0$. At the angle $\theta$ the mass is at the height $L(\cos\theta - \cos\theta_0)$ below the release point (accent), and its speed is $L\dot\theta$.
:::

The integral of @eq:ser-period-angle is hard to compute as it stands. At the end, $\theta = \theta_0$, the root in the denominator is zero and the integrand is infinite: the mass stops there, and it spends a long time near the turning point. The integral is finite, but a computer and a series both have trouble with an infinite integrand.

## A better variable

Two identities of trigonometry remove the problem. Write $\cos\theta = 1 - 2\sin^2(\theta/2)$, and put
$$ \kappa = \sin\frac{\theta_0}{2} . $$ {#eq:ser-kappa}
Then $\cos\theta - \cos\theta_0 = 2\left(\kappa^2 - \sin^2(\theta/2)\right)$. Now change the variable from $\theta$ to a new angle $\varphi$ with $\sin(\theta/2) = \kappa\sin\varphi$. As $\theta$ goes from 0 to $\theta_0$, $\varphi$ goes from 0 to $\pi/2$. The two factors of the root become $\kappa^2 - \kappa^2\sin^2\varphi = \kappa^2\cos^2\varphi$, and the differential of the substitution gives $\tfrac12\cos(\theta/2)\,\mathrm{d}\theta = \kappa\cos\varphi\,\mathrm{d}\varphi$. Put these in, and the factors $\kappa\cos\varphi$ cancel:
$$ T = \frac{2T_0}{\pi} \int_0^{\pi/2} \frac{\mathrm{d}\varphi}{\sqrt{1 - \kappa^2 \sin^2\varphi}} . $$ {#eq:ser-period-integral}
@exr:ser-large-amplitude asks you to do the steps. The integrand is now finite everywhere, between 1 at $\varphi = 0$ and $1/\cos(\theta_0/2)$ at $\varphi = \pi/2$. The factor $2/\pi$ makes the integral an average: $T/T_0$ is the mean of the integrand over the interval from 0 to $\pi/2$ (@fig:ser-integrand). For a small amplitude, $\kappa$ is small, the integrand is close to 1 everywhere, and $T = T_0$. The integral is the complete elliptic integral of the first kind; this book does not need its name.

::: figure fig:ser-integrand {fig=f3-02-integrand width=0.85}
The integrand $1/\sqrt{1 - \kappa^2\sin^2\varphi}$ of @eq:ser-period-integral against $\varphi$ from 0 to $\pi/2$, for the amplitudes $30^\circ$, $90^\circ$ and $150^\circ$. Each horizontal line (accent) is the mean of its curve, which is the ratio $T/T_0$: 1.017, 1.180 and 1.762.
:::

## The series

Now expand. The integrand is $(1 - u)^{-1/2}$ with $u = \kappa^2\sin^2\varphi$, and the binomial series @eq:ser-binomial with $n = -\tfrac12$ gives
$$ \frac{1}{\sqrt{1 - u}} = 1 + \frac12 u + \frac38 u^2 + \frac{5}{16} u^3 + \dots $$
Average each term over $\varphi$. The means of $\sin^2\varphi$, $\sin^4\varphi$ and $\sin^6\varphi$ over the interval from 0 to $\pi/2$ are $\tfrac12$, $\tfrac38$ and $\tfrac{5}{16}$, so
$$ \frac{T}{T_0} = 1 + \frac14\kappa^2 + \frac{9}{64}\kappa^4 + \frac{25}{256}\kappa^6 + \dots $$ {#eq:ser-period-kappa}
This is already a usable series in the small parameter $\kappa = \sin(\theta_0/2)$. At $30^\circ$, $\kappa = 0.2588$, and the three terms give $1.017378$; the exact value is $1.017409$.

The series in the amplitude itself is more useful in practice. Expand $\kappa^2 = \sin^2(\theta_0/2)$ with @eq:ser-sin: $\kappa^2 = \theta_0^2/4 - \theta_0^4/48 + \dots$, and $\kappa^4 = \theta_0^4/16 + \dots$ Collect the powers of $\theta_0$. The term in $\theta_0^4$ has the coefficient $-\tfrac{1}{192} + \tfrac{9}{1024} = \tfrac{11}{3072}$, and
$$ T = T_0\left(1 + \frac{\theta_0^2}{16} + \frac{11\,\theta_0^4}{3072} + \frac{173\,\theta_0^6}{737280} + \dots\right) , $$ {#eq:ser-period-series}
with $\theta_0$ in radians. The small parameter is $\theta_0$, the leading order is $T_0$, and the first correction is $\theta_0^2/16$, the term of M2, Chapter 1. The correction has no term in $\theta_0$: a swing to the left and a swing to the right of the same size have the same period, so only even powers can appear.

::: example ex:ser-pendulum-thirty (A pendulum at thirty degrees)
A pendulum of length $L = \qty{1.00}{m}$ is released at $\theta_0 = 30^\circ$. Find its period, and how much longer it is than the small-swing period.

*Estimate.* The correction is $\theta_0^2/16$ with $\theta_0 \approx 0.5$ rad: about $0.25/16$, near 1.6 percent.

*Leading order.* $T_0 = 2\pi\sqrt{L/\const{g}} = \qty{2.006}{s}$.

*Series.* In radians $\theta_0 = 0.5236$, so $\theta_0^2/16 = 0.017135$ and $11\theta_0^4/3072 = 0.000269$. The series gives $T/T_0 = 1.017404$, and $T = (\qty{2.006}{s})(1.017404) = \qty{2.041}{s}$.

*Check.* The exact value from @eq:ser-period-integral is $T/T_0 = 1.017409$, and the series to the second correction is right to 5 parts in a million. The period is 1.7 percent longer than $T_0$, or \qty{0.035}{s} in each swing. A stopwatch in the hand, good to about \qty{0.1}{s}, cannot see this in one period, but a slow-motion video of a few periods can (@sec:ser-pendulum-lab).
:::

## How good is each order?

@fig:ser-period-series compares the series with the exact period, and the table gives numbers. The exact values come from the integral, computed with a few points of the midpoint rule, or from the method of the next part.

| $\theta_0$ | exact $T/T_0$ | $1 + \theta_0^2/16$ | with $11\theta_0^4/3072$ |
| --- | --- | --- | --- |
| $10^\circ$ | 1.001907 | 1.001904 | 1.001907 |
| $30^\circ$ | 1.017409 | 1.017135 | 1.017404 |
| $60^\circ$ | 1.073182 | 1.068539 | 1.072845 |
| $90^\circ$ | 1.180341 | 1.154213 | 1.176012 |

So the rule $T = T_0$ is good to 0.1 percent up to $7.2^\circ$, and to 1 percent up to $22.8^\circ$. With the first correction, the period is good to 0.1 percent up to $42^\circ$ and to 1 percent up to $74^\circ$. With the second correction, these limits move to $73^\circ$ and $106^\circ$. Each term adds a range of amplitudes, but less at each step.

::: figure fig:ser-period-series {fig=f3-02-period-series width=1}
(a) The ratio $T/T_0$ against the amplitude from $0^\circ$ to $180^\circ$: the exact period (solid), the series to $\theta_0^2$ and to $\theta_0^4$ (dashed, two dash patterns), and $T = T_0$ (dotted). The exact curve goes to infinity at $180^\circ$; the series stay finite. (b) The relative error of the two series in percent, on a log scale, with the 1 percent line (accent), which they cross at $74^\circ$ and $106^\circ$.
:::

Near $180^\circ$ the series fails. A pendulum released upside down, on a rigid rod, balances there for ever, so its period is infinite, and no polynomial in $\theta_0$ is infinite at a finite angle. In the language of @sec:ser-taylor, the series of $T/T_0$ in $\theta_0$ has the radius of convergence $\pi$. Near that end a different approximation works, and @exr:ser-large-amplitude derives it.

## The exact period by the AGM

There is a fast method to compute @eq:ser-period-integral to full precision, found by Gauss. Start with $a_0 = 1$ and $b_0 = \cos(\theta_0/2)$. Replace the two numbers by their arithmetic mean and their geometric mean:
$$ a_{n+1} = \frac{a_n + b_n}{2} , \qquad b_{n+1} = \sqrt{a_n b_n} . $$ {#eq:ser-agm}
The two sequences meet at a common limit, the arithmetic-geometric mean $\mathrm{AGM}(1, \cos(\theta_0/2))$, and
<!-- phb:allow U002 AGM is the arithmetic-geometric mean, a function, not a quantity -->
$$ \frac{T}{T_0} = \frac{1}{\mathrm{AGM}(1, \cos(\theta_0/2))} . $$ {#eq:ser-period-agm}
At $90^\circ$, $b_0 = 0.707107$. The first step gives $0.853553$ and $0.840896$, the second $0.847225$ and $0.847201$, and the third gives $0.8472131$ for both, to ten digits. So $T/T_0 = 1/0.8472131 = 1.180341$. The number of correct digits doubles at each step. Three steps give ten digits at $90^\circ$, and five steps are enough at $170^\circ$. @exr:ser-go-period programs the method and tests it against the series.

::: simulation sim:ser-taylor (The series and the period by a program) {sim=taylor}
The program sums the series of $\sin x$, $\cos x$, $e^x$, $(1 + x)^n$ and $\ln(1 + x)$ term by term, and checks that each error is below the bound of @eq:ser-remainder-bound. The partial sums of @sec:ser-taylor and @sec:ser-error come from it. For the pendulum it finds $T/T_0$ in four ways: by the AGM, by the midpoint rule with 8 points on @eq:ser-period-integral, by a step-by-step solution of the equation of motion with 1000 steps in each period $T_0$, and by the series. The first three agree to 10 digits at each amplitude from $5^\circ$ to $90^\circ$; at $90^\circ$ they give $1.180341$. The program also finds the limits of the table: $7.2^\circ$ and $22.8^\circ$ for $T = T_0$, $42^\circ$ and $74^\circ$ with the first correction, and $73^\circ$ and $106^\circ$ with the second. On the site, @fig:ser-swing-apart runs the same program.
:::

## The answers to the prediction

Now go back to @fig:ser-predict. The four pendulums do not stay in step. Their periods are longer than $T_0$ by 0.19 percent at $10^\circ$, 1.7 percent at $30^\circ$, 7.3 percent at $60^\circ$ and 18 percent at $90^\circ$. The pendulum released at $90^\circ$ falls behind by 18 percent of a period in each swing, so after less than three swings it moves in the opposite direction to the pendulum at $10^\circ$ (@fig:ser-swing-apart). Of the four amplitudes, only $10^\circ$ is below the 1 percent limit of $22.8^\circ$. If you guessed that $30^\circ$ is still a small angle, you were close: the error there is 1.7 percent.

::: figure fig:ser-swing-apart {fig=f3-02-swing-apart width=1 interactive=small-angle}
The angle $\theta$ against the time from 0 to $5T_0$ for pendulums released at $10^\circ$ and $90^\circ$, divided by their amplitudes so that both start at 1. The exact motion (solid) and the small-angle motion $\cos(2\pi t/T_0)$ (dashed). At $t = 3.3\,T_0$, after 2.8 of its own periods, the pendulum at $90^\circ$ is half a period behind the one at $10^\circ$ (accent mark). On the site a slider sets the amplitude, and the two pendulums swing side by side.
:::

The same numbers tell a clockmaker what to do. A clock with a pendulum that swings $3^\circ$ on one day and $4^\circ$ the next changes its period by $(\theta_4^2 - \theta_3^2)/16$, with the angles in radians, and loses \qty{11.5}{s} a day. Huygens saw this problem in 1673 and made the bob move on a cycloid instead of a circle, a curve on which the period does not depend on the amplitude [@huygens1986]. Later clockmakers kept the circle and kept the amplitude small and steady.

::: check chk:ser-pendulum
1. A playground swing is a pendulum with $L = \qty{2.5}{m}$. Find $T_0$, and the period at $45^\circ$ with the series @eq:ser-period-series to the second correction.
2. Up to which amplitude is the period within 0.5 percent of $T_0$? Use the first correction.
3. Compute one step of @eq:ser-agm at $60^\circ$ by hand. How close is $1/a_1$ to the exact ratio $1.073182$?
:::
