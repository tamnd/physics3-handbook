---
title: The overshoot at a jump
---

Look again at the partial sums of the square wave in @fig:fsr-opening a. Near each jump the sum rises above the wave and then ripples. You might expect the overshoot to get smaller as you add harmonics. It does not, and this matters whenever a circuit cuts off the high harmonics of a signal. We measure the overshoot, see why it stays, and make it smaller with a filter.

## An overshoot that does not shrink

@fig:fsr-gibbs shows the partial sums $S_9$, $S_{49}$ and $S_{199}$ of the square wave near the jump at $t = 0$. With more harmonics the ripples get narrower and move closer to the jump. But the first peak stays at the same height, about $1.18\,A$. For the square wave with the harmonics up to $N$, the first peak is at
$$ t = \frac{T}{2(N + 1)} , $$
so it moves towards the jump as $N$ increases. Its height tends to a limit. As a fraction of the jump $2A$, the overshoot is 0.137 for $N = 1$, 0.100 for $N = 3$, 0.0899 for $N = 19$ and 0.0895 for $N = 199$. The limit is
$$ \frac{\text{overshoot}}{\text{jump}} \to \frac{1}{\pi}\int_0^\pi \frac{\sin x}{x}\,\mathrm{d}x - \frac{1}{2} = 0.0895 . $$ {#eq:fsr-gibbs}
This is the **Gibbs overshoot**: near a jump, a partial sum of a Fourier series overshoots by about 9 percent of the jump, and more harmonics do not make the overshoot smaller. They make it narrower. Its limit is the same fraction for every jump of every signal, because close to a jump any signal looks like a step. The sawtooth of @fig:fsr-three-waves c has it too, but it needs more harmonics to come near the limit. Its overshoot is 0.039 of the jump at $N = 9$ and 0.087 at $N = 199$. Henry Wilbraham found the overshoot in 1848 [@wilbraham1848], and J. Willard Gibbs described it again in 1899 [@gibbs1899]. M2, Chapter 8 calls it the Gibbs phenomenon, and math3:N8 derives the limit @eq:fsr-gibbs.

::: figure fig:fsr-gibbs {fig=f3-14-gibbs width=1 interactive=stw-fourier-partial}
The square wave of amplitude $A$ (grey) near its jump at $t = 0$, with the partial sums $S_9$, $S_{49}$ and $S_{199}$. The dashed line is at $1.179\,A$, the limit of the first peak. With more harmonics the peak moves towards the jump and gets narrower, but it does not get lower. The moving figure lets you change the number of harmonics up to 40.
:::

Does the series converge, then? Take any fixed point away from the jump. As $N$ increases, the peak moves past the point, and the ripples there get smaller. So the sum converges at each point, but not uniformly. There is always a point near the jump where the error is 9 percent of the jump. The area of the overshoot goes to zero, so the rms error goes to zero too, as @fig:fsr-decay b shows.

::: example ex:fsr-step-ringing (The overshoot of a square-wave generator)
A generator gives a square wave from 0 to \qty{1}{V} at \qty{1}{kHz} into an amplifier. The amplifier passes the harmonics up to \qty{20}{kHz} and stops all higher harmonics. What is the highest voltage after each rising jump, and when does it occur?

*Model.* The wave is \qty{0.5}{V} plus a square wave of amplitude $A = \qty{0.5}{V}$. Its harmonics are odd, so the amplifier passes $n = 1, 3, \dots, 19$, and the output is the partial sum $S_{19}$.

*Overshoot.* For $N = 19$ the overshoot is 0.0899 of the jump of \qty{1}{V}, which is \qty{0.090}{V}. The highest voltage is \qty{1.090}{V}.

*Time.* The period is $T = \qty{1}{ms}$, so the peak is at $T/(2 \times 20) = \qty{25}{\micro s}$ after the jump.

*Check.* An amplifier with a bandwidth of \qty{200}{kHz} gives the same \qty{1.09}{V}, but at \qty{2.5}{\micro s}. A wider bandwidth gives a faster rise, but not less overshoot.
:::

## Smoothing the sum

The sum overshoots because it ends sharply: all the harmonics up to $N$ are in, and all above $N$ are out. If you multiply the high harmonics by factors that go smoothly to zero, the overshoot gets much smaller. @fig:fsr-filter uses the factors
$$ \sigma_n = \frac{\sin\left(\pi n/(N+1)\right)}{\pi n/(N+1)} , $$
which fall from almost 1 at $n = 1$ to 0.05 at $n = 19$. With $N = 19$, the overshoot falls from 0.090 to 0.012 of the jump. The cost is a slower rise: from 10 to 90 percent of the jump takes $0.041\,T$ in place of $0.022\,T$. Whoever designs a filter for an oscilloscope or an amplifier has to choose in the same way, between a sharp edge and a clean one.

::: figure fig:fsr-filter {fig=f3-14-filter width=1}
A smooth filter removes most of the overshoot. (a) The square wave near its jump, with the harmonics up to 19. The plain sum $S_{19}$ (dashed) overshoots by 0.090 of the jump, and the filtered sum (accent) by 0.012, but it rises more slowly. (b) The factor of each odd harmonic: 1 for the plain sum, and $\sigma_n$ for the filtered sum.
:::

::: check chk:fsr-gibbs
1. A square wave goes from $-\qty{2}{V}$ to $+\qty{2}{V}$. About how high is the first peak of a partial sum with many harmonics?
2. For $S_{99}$ of a square wave of period \qty{10}{ms}, how far after the jump is the first peak?
3. Does the triangle wave have a Gibbs overshoot? Why?
:::
