---
title: Hot ends and insulated ends
---

The rod of the opening has neither end in ice water. Its lower end sits in water at \qty{70}{°C}, and its upper end is wrapped in foam. A sum of sines is zero at both ends, so it cannot meet either condition as it stands. Two changes fix this. A steady part takes care of ends at other temperatures, and other modes take care of ends that let no heat through.

## Ends at two temperatures

Put the left end of the aluminium rod of @ex:sep-aluminium in ice water and the right end in boiling water. The rod starts at the room temperature of \qty{20}{°C}. After a long time it reaches a steady state, in which $\partial T/\partial t = 0$. The heat equation then says $T'' = 0$, so the steady profile is the straight line of Chapter 6:
$$ T_\mathrm{s}(x) = T_0 + (T_L - T_0)\,\frac{x}{L} , $$
here $T_\mathrm{s} = \qty{100}{°C}\times x/L$. Now write the temperature as this line plus a rest, $T = T_\mathrm{s} + w$. The line solves the heat equation and meets both end values. So the rest $w$ solves the heat equation with $w = 0$ at both ends, and it is a sum of the sine modes of @sec:sep-modes:
$$ T(x, t) = T_\mathrm{s}(x) + \sum_{n=1}^{\infty} b_n \sin\frac{n\pi x}{L}\;e^{-\lambda_n t} . $$ {#eq:sep-steady-transient}
This split into a **steady state plus transient** works whenever the ends are held at fixed values. The weights come from the start of the rest, $w(x, 0) = T(x, 0) - T_\mathrm{s}(x)$, with @eq:sep-coefficients.

For our rod the rest starts as $\qty{20}{°C} - \qty{100}{°C}\times x/L$. Its weights are
$$ b_n = \frac{\qty{40}{K}}{n\pi}\bigl(1 - (-1)^n\bigr) + \frac{\qty{200}{K}}{n\pi}\,(-1)^n , $$
so $b_1 = \qty{-38.197}{K}$, $b_2 = \qty{31.831}{K}$ and $b_3 = \qty{-12.732}{K}$. The middle reads \qty{20.0}{°C} after \qty{10}{s}, \qty{30.0}{°C} after a minute and \qty{48.5}{°C} after five minutes (@fig:sep-steady). Only the first mode is left at the end, so the middle comes within \qty{1}{K} of \qty{50}{°C} when $\qty{38.197}{K}\times e^{-t/\tau_1} = \qty{1}{K}$, at $t = \tau_1 \ln 38.197 = \qty{339}{s}$.

::: figure fig:sep-steady {fig=f4-07-steady width=1}
The aluminium rod with one end at \qty{0}{°C} and the other at \qty{100}{°C}, starting at \qty{20}{°C}. (a) The temperature at $t = 0$ (dotted), \qty{10}{s}, \qty{60}{s} (accent) and \qty{300}{s}, which approaches the steady line (dashed). (b) The transient $w = T - T_\mathrm{s}$ at the same times. It is zero at both ends, and it sinks into its first mode.
:::

## Insulated ends

What changes when an end is wrapped in foam? Foam lets no heat through, and by Fourier's law no flux means no slope, so $\partial T/\partial x = 0$ there, as in @sec:pde-conditions. With both ends insulated, the shape of a mode needs $X'(0) = X'(L) = 0$. The sine fails the first condition, but the cosine meets both:
$$ X_n(x) = \cos\frac{n\pi x}{L} , \qquad \lambda_n = D\left(\frac{n\pi}{L}\right)^2 , \qquad n = 0, 1, 2, \dots $$ {#eq:sep-cosine}
The rates are those of the sine modes, but now $n = 0$ is allowed, and that mode is a constant with the rate zero (@fig:sep-cosine). It never decays, because no heat leaves the rod: the mean temperature stays. The solution is
$$ T(x, t) = a_0 + \sum_{n=1}^{\infty} a_n \cos\frac{n\pi x}{L}\;e^{-\lambda_n t} , $$
with $a_0$ the mean of the start and $a_n = (2/L)\int_0^L f(x)\cos(n\pi x/L)\,\mathrm{d}x$, found by the orthogonality of the cosines.

::: figure fig:sep-cosine {fig=f4-07-cosine width=1}
The modes of a rod with both ends insulated. (a) The shapes $\cos(n\pi x/L)$ for $n = 0$, $1$ (accent), $2$ and $3$, each flat at both ends, where no heat crosses. (b) A start with the left half at \qty{60}{°C} and the right half at \qty{20}{°C} (dashed), and the profile after \qty{5}{s}, \qty{30}{s} (accent) and \qty{120}{s}. It evens out to the mean, \qty{40}{°C}.
:::

::: example ex:sep-even (An insulated rod evens out)
The aluminium rod of @ex:sep-aluminium has its left half at \qty{60}{°C} and its right half at \qty{20}{°C}. It is then wrapped in foam, ends included. How long does it take until both ends are within \qty{1}{K} of the final temperature?

*Estimate.* The ends start \qty{20}{K} from the mean and must come within \qty{1}{K}. That is a factor of $20$, or three falls by $e$, of a mode that falls by $e$ in about \qty{90}{s}. So it takes about four or five minutes.

*Solution.* The final temperature is the mean, $a_0 = \qty{40}{°C}$. The start is $a_0 + \qty{20}{K}$ on the left half and $a_0 - \qty{20}{K}$ on the right one, so
$$ a_n = \frac{2}{L}\left(\int_0^{L/2} - \int_{L/2}^{L}\right) \qty{20}{K}\,\cos\frac{n\pi x}{L}\,\mathrm{d}x = \frac{\qty{80}{K}}{n\pi}\,\sin\frac{n\pi}{2} . $$
So $a_1 = \qty{25.465}{K}$, $a_2 = 0$ and $a_3 = \qty{-8.4883}{K}$. The third mode falls nine times as fast as the first, so near the end only the first is left. At $x = 0$ the cosine is $1$, and the condition $\qty{25.465}{K}\times e^{-t/\tau_1} = \qty{1}{K}$ gives
$$ t = \tau_1 \ln 25.465 = \qty{93.145}{s}\times 3.2372 = \qty{301.5}{s} , $$
about five minutes. The right end comes up to $\qty{39}{°C}$ at the same time.

*Check.* At \qty{301.5}{s} the third mode has the factor $e^{-9 \times 3.2372} = 2\times10^{-13}$, so dropping it was safe. The first cosine dies at the rate of the first sine. So an insulated rod evens out as fast as a rod in ice water cools.
:::

## The slowest mode

Now the rod of the opening. Its lower end, at $x = 0$, is held at \qty{70}{°C}, and its upper end, at $x = L$, is insulated. The steady state is the whole rod at \qty{70}{°C}, a line with no slope that meets both conditions. The rest $w = T - \qty{70}{°C}$ starts at \qty{-50}{K} everywhere, and it needs modes with $X(0) = 0$ and $X'(L) = 0$. The sine $\sin\kappa x$ meets the first, and the second asks for $\cos\kappa L = 0$, so
$$ \kappa_n = \frac{(2n - 1)\pi}{2L} , \qquad b_n = -\frac{4 \times \qty{50}{K}}{(2n - 1)\pi} , \qquad \tau_n = \frac{1}{D\kappa_n^2} . $$ {#eq:sep-quarter}
The first mode is a quarter of a wave over the rod, so it is the longest of all the modes so far. Its time is
$$ \tau_1 = \frac{4L^2}{\pi^2 D} = \qty{372.58}{s} , $$
four times that of a rod with both ends in ice water. The insulated top acts as a mirror, so the rod behaves like half of a rod twice as long with both ends at \qty{70}{°C}.

The second mode is nine times faster, with \qty{41.4}{s}, and after three minutes it keeps \qty{1.3}{\%} of its weight. From then on the gaps $\qty{70}{°C} - T$ at the four sensors keep the ratios of the first mode, $\sin(\kappa_1 x) = 0.383$, $0.707$, $0.924$ and $1$. Each gap falls by $e$ in each \qty{6.2}{min}, the pattern of the opening. On a log scale the four gaps become parallel lines (@fig:sep-quarter). Their slope gives $1/\tau_1$, and so the diffusivity of the metal. The lab of this chapter measures it in this way.

The top comes within \qty{1}{K} of the water when $(\qty{200}{K}/\pi)\,e^{-t/\tau_1} = \qty{1}{K}$, which gives
$$ t = \tau_1 \ln 63.662 = \qty{1547.5}{s} = \qty{25.8}{min} . $$
That answers the question of the opening. The rod forgets its start because every mode but the first is gone within minutes, and the first one sets the time. A real rod also loses heat through the foam, so its top settles below \qty{70}{°C}, about \qty{15}{K} below in the lab of @sec:sep-rod-lab. The lab fits this loss too.

::: figure fig:sep-quarter {fig=f4-07-quarter width=1}
The rod of @fig:sep-opening, with the lower end at \qty{70}{°C} and the top insulated. (a) The temperature along the rod at $t = 0$ (dashed), \qty{1}{min}, \qty{3}{min}, \qty{6}{min} (accent), \qty{12}{min} and \qty{24}{min}. Each profile is flat at the top. (b) The gap $\qty{70}{°C} - T$ at the four sensors on a log scale. After a few minutes the four lines are parallel, with the slope $-1/\tau_1$ and $\tau_1 = \qty{372.58}{s}$.
:::

::: check chk:sep-ends
1. A rod has one end at \qty{10}{°C} and the other at \qty{30}{°C}. What is its steady profile, and which condition does the transient meet at the ends?
2. A rod with both ends insulated starts at \qty{30}{°C} on its first quarter and \qty{10}{°C} elsewhere. What temperature does it reach?
3. Which rod settles faster: a rod with both ends held at fixed values, or the same rod with one end insulated? By what factor?
:::
