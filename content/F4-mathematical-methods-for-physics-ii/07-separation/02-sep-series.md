---
title: Fitting the start
---

A real rod never starts as a neat sum of three modes. It starts as whatever the last hour left in it: a peak where a flame touched it, or a jump where it met the ice. To use @eq:sep-general we need the weights $b_n$ of such a start. They come from one property of the sines, which lets each weight be read off by itself.

## The sine series

At $t = 0$ the general solution @eq:sep-general must equal the starting profile $f(x)$:
$$ f(x) = \sum_{n=1}^{\infty} b_n \sin\frac{n\pi x}{L} , \qquad 0 < x < L . $$ {#eq:sep-sine-series}
This is a Fourier series of the kind in F3, Chapter 14, with only sines. Every term has the period $2L$ and is odd about $x = 0$. So the series fits the profile on the rod and repeats it, turned upside down, on $-L < x < 0$. Fourier claimed in 1807 that any profile a rod can have is such a sum [@fourier1822]. For a profile that is smooth apart from a few jumps, the series converges to it at every point where it is continuous.

## Orthogonality

How can one weight be found while all the others are unknown? Multiply two modes and integrate over the rod. The product rule $2\sin a\sin b = \cos(a - b) - \cos(a + b)$ turns the product into two cosines. For $m \ne n$ each cosine runs over whole periods and has zero area. For $m = n$ the first cosine is $1$, and
$$ \int_0^L \sin\frac{m\pi x}{L}\,\sin\frac{n\pi x}{L}\,\mathrm{d}x = \frac{L}{2}\,\delta_{mn} , $$ {#eq:sep-orthogonality}
with $\delta_{mn} = 1$ for $m = n$ and $0$ otherwise. The modes are orthogonal on the rod, as perpendicular vectors are in space (@fig:sep-orthogonality).

::: figure fig:sep-orthogonality {fig=f4-07-orthogonality width=1}
Orthogonality as areas, on a rod of length $L$. (a) The product $\sin(\pi x/L)\sin(2\pi x/L)$ (accent) has equal areas above and below the axis, so its integral is zero. (b) The product $\sin(2\pi x/L)\sin(3\pi x/L)$ also has zero area. (c) The square $\sin^2(2\pi x/L)$ is never negative, and its area is $L/2$, half of the dashed box.
:::

Multiply @eq:sep-sine-series by $\sin(m\pi x/L)$ and integrate over the rod. By @eq:sep-orthogonality every term but the $m$th drops out, and that one gives $b_m L/2$. So
$$ b_n = \frac{2}{L}\int_0^L f(x)\,\sin\frac{n\pi x}{L}\,\mathrm{d}x . $$ {#eq:sep-coefficients}
Each weight is the overlap of the start with one mode. It does not change when more modes are added, so a sum can be cut after a few terms without refitting the rest.

## The rod hot in the middle

A soldering iron held at the middle of a rod, with both ends in ice water, leaves a steady profile. The rod gains heat only at the middle and loses it only at the ends. So each half carries a steady flux, and its profile is a straight line. The start is a tent, highest in the middle.

::: example ex:sep-tent (A rod hot in the middle)
The aluminium rod of @ex:sep-aluminium has both ends in ice water. A soldering iron has held its middle at \qty{60}{°C} until the profile became a tent. At $t = 0$ the iron is taken away. Find the weights of the modes, and the temperature of the middle one minute later.

*Estimate.* The tent is close to the first mode, which has the same peak and the same ends. The first mode falls by $e$ in $\tau_1 = \qty{93.1}{s}$, so after a minute the middle is near $\qty{60}{°C}\times e^{-60/93.1} \approx \qty{32}{°C}$.

*Solution.* The start is $f(x) = 2u_0 x/L$ for $x < L/2$ and $2u_0(L - x)/L$ beyond, with $u_0 = \qty{60}{K}$. The profile is symmetric about the middle, so the two halves give equal parts of @eq:sep-coefficients. One integration by parts gives
$$ b_n = \frac{8u_0}{n^2\pi^2}\,\sin\frac{n\pi}{2} . $$ {#eq:sep-tent}
The even modes are zero, since they are odd about the middle. The odd ones are $b_1 = \qty{48.634}{K}$, $b_3 = \qty{-5.4038}{K}$ and $b_5 = \qty{1.9454}{K}$. At the middle $\sin(n\pi x/L)$ is $1$, $-1$ and $1$ for $n = 1$, $3$ and $5$. With $\tau_n = \tau_1/n^2$ and $t = \qty{60}{s}$,
$$ T(L/2, t) = \qty{48.634}{K}\,e^{-t/\tau_1} + \qty{5.4038}{K}\,e^{-9t/\tau_1} + \dots = \qty{25.538}{K} + \qty{0.016}{K} = \qty{25.554}{K} . $$
The middle is at \qty{25.554}{°C}.

*Check.* At $t = 0$ the sum $(8u_0/\pi^2)(1 + 1/9 + 1/25 + \dots)$ must give $u_0$, and indeed the sum of $1/n^2$ over odd $n$ is $\pi^2/8$. The estimate was too high, because the tent holds less heat than a mode of the same peak, and $b_1$ is only $0.81$ of $u_0$.
:::

@fig:sep-tent-sum builds the tent from its modes. The first mode by itself gives \qty{48.6}{°C} at the middle, \qty{11.4}{K} too low. Three odd terms give \qty{56.0}{°C}, and even eleven, up to $n = 21$, leave the sharp corner \qty{1.1}{K} short. The weights fall as $1/n^2$, slowly, because a corner is hard to build from smooth sines.

::: figure fig:sep-tent-sum {fig=f4-07-tent-sum width=1}
The tent of @ex:sep-tent as a sum of modes. (a) The modes 1, 3 and 5 with their weights \qty{48.6}{K}, \qty{-5.40}{K} and \qty{1.95}{K}. (b) The tent (dashed) and the sums of the first one, two and three odd modes (the last in accent). The sums meet the tent near the ends and fall short at the corner.
:::

## How many terms

A series that is poor at the start becomes good within seconds. Each weight is multiplied by $e^{-n^2 t/\tau_1}$, so the high modes are cut first, and a corner is a sum of high modes. @fig:sep-tent follows the tent. After \qty{10}{s} the first mode by itself gives \qty{43.68}{°C} at the middle against the full \qty{45.88}{°C}, and three odd terms are within \qty{0.01}{K}. After a minute the first mode is within \qty{0.02}{K}. By then the corner has rounded off, and the profile is a sine arch that sinks.

::: figure fig:sep-tent {fig=f4-07-tent width=1}
The aluminium rod hot in the middle, after the iron is taken away. (a) The profile at $t = 0$ (dashed), \qty{10}{s}, \qty{30}{s} (accent) and \qty{120}{s}, from fifty terms of the series. (b) The middle against the time, from the full series (accent) and from the first mode (dashed). They differ by \qty{11.4}{K} at the start and by less than \qty{0.02}{K} after a minute.
:::

A start with a jump is worse. A rod at \qty{20}{°C} whose ends are dipped into ice water has $b_n = 4\times\qty{20}{K}/(n\pi)$ for odd $n$. These weights fall only as $1/n$, and the sum overshoots near each end, as in F3, Chapter 14. Yet the factor $e^{-n^2 t/\tau_1}$ beats any such fall. To keep the rest of the series below \qty{0.1}{K}, you need the modes up to $n = 17$ after \qty{1}{s}. After \qty{10}{s} the modes up to $n = 5$ do, and after \qty{30}{s} those up to $n = 3$. The series needs many terms only at the start.

::: check chk:sep-series
1. Use @eq:sep-orthogonality to find $\int_0^L \sin^2(3\pi x/L)\,\mathrm{d}x$ and $\int_0^L \sin(\pi x/L)\sin(3\pi x/L)\,\mathrm{d}x$.
2. A rod starts as $f(x) = \qty{10}{K}\,\sin(\pi x/L) + \qty{2}{K}\,\sin(4\pi x/L)$. Without integrating, give all its weights $b_n$.
3. Why are the even weights of the tent zero? Which weights vanish for a start that is symmetric about the middle?
:::
