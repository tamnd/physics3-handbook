---
title: The Dirac delta
---

Tap a wine glass with the point of a pencil. The pencil touches the glass for about a tenth of a millisecond, and the glass rings for a second (@fig:dlt-opening). How can a push that lasts almost no time give the glass a finite kick? The kick depends on the area under the force, the impulse, and hardly on how long the force acts. A push that has an impulse but no length is the Dirac delta, the tool of this chapter.

::: figure fig:dlt-opening {fig=f4-04-opening width=1}
(a) A pencil taps the rim of a wine glass, and a phone a short way off records the sound. (b) A model of the force of the tap: half a sine that lasts \qty{0.10}{ms}, with the peak \qty{157}{N} and the impulse \qty{0.010}{N s}. (c) A model of the ring that follows, a tone of \qty{880}{Hz} whose amplitude falls by $e$ in \qty{0.40}{s}, drawn over one second as its envelope. (d) The first \qty{5}{ms} of the same ring, with its cycles.
:::

The ring tells more than the kick. A glass, a string or a circuit that answers in proportion to the push adds its answers. Any force is then a row of short kicks, one at each instant, and the answer to the force is the sum of the rings that the kicks start. So the ring after one tap tells how the glass answers every other push.

The delta turns up wherever physics treats a thing as a point. A point charge is a charge spread over a ball too small to matter, and a click is a pulse too short to matter. A spectral line that is too narrow to resolve is a third. Each time the details of the shape drop out, and only the area stays. The delta is the rule that keeps the area and forgets the shape.

The chapter first builds the delta as the limit of narrow pulses of fixed area, and gives its units and its sifting rule (@sec:dlt-impulse). It then works out what a stretch and a change of variable do to a delta, and how the step jumps (@sec:dlt-rules). Deltas in space give the density of a point charge, a line and a sheet, and the Laplacian of $1/r$ (@sec:dlt-point-sources). The transform of a delta is flat, and a row of deltas has a row of deltas as its transform (@sec:dlt-fourier). The second half of the chapter finds the ring of an oscillator after a kick and the answer to any push as a convolution. It says what the delta is, and measures the ring of a real glass.

Math 3.0 gives the proofs. Distributions and the delta are in math3:N7 and math3:N8, and the divergence theorem in math3:N2. Here each rule comes with a picture of narrow pulses that obey it, and each method ends with a number that you can check.

## Goals

After this chapter you can:

- describe a short push by its impulse, and the delta as the limit of narrow pulses of fixed area, with its units;
- use the sifting rule, $\delta(ax)$, $\delta(g(x))$ and the step $\Theta$ with $\Theta' = \delta$;
- write the density of a point charge, a line charge and a surface charge with deltas, and show that $\nabla^2(1/r) = -4\pi\,\delta^3(\mathbf{r})$;
- use the transform of the delta and of the comb;
- find the impulse response of an oscillator, and the response to any force as a convolution;
- say why the delta is not a function, and what it means as a distribution.

## Are you ready?

This chapter uses the impulse of M1, Chapter 5, the divergence theorem of F3, Chapter 8, the damped oscillator of M2, Chapter 2, and the transform of Chapter 3. Try the questions. If an answer is wrong, read the part that the question names.

::: check chk:dlt-ready
1. A ball of \qty{0.057}{kg} arrives at \qty{20}{m/s} and leaves at \qty{20}{m/s} the other way. What impulse did the racket give it? (M1, Chapter 5, Impulse and momentum)
2. The field $\mathbf{E} = q\,\hat{\mathbf{r}}/(4\pi\varepsilon_0 r^2)$ crosses a sphere of radius $R$ round the charge. What is its flux, and does it depend on $R$? (F3, Chapter 8, Gauss's law in two forms)
3. Compute $\int_{-\infty}^{\infty}e^{-x^2/2\sigma^2}\,\mathrm{d}x$, and the height that a Gaussian of this shape needs to have the area $1$. (Chapter 3, Pulses and lines)
4. A damped oscillator obeys $\ddot{x} + (\omega_0/Q)\dot{x} + \omega_0^2 x = 0$. In what time does the amplitude fall by $e$ when $Q = 50$ and $\omega_0/2\pi = \qty{880}{Hz}$? (M2, Chapter 2, The damped oscillator)
5. What is the transform of a rectangle of height $1/\tau$ and length $\tau$, and what does it become as $\tau$ shrinks? (Chapter 3, Pulses and lines)
:::

## Predict

::: figure fig:dlt-predict {fig=f4-04-predict width=0.8}
Two pushes on the same swing at rest, drawn as force against time: (a) a rectangle of \qty{40}{N} for \qty{0.05}{s}; (b) a triangle that lasts \qty{0.20}{s} with the peak \qty{20}{N}. The swing has the period \qty{3.0}{s}.
:::

Before you read on, write down your answer to this question about @fig:dlt-predict. Both pushes are short next to the period of the swing. Which one sets the swing going with the larger amplitude, or do the two give the same? What single number of each push decides it? @exr:dlt-predict-check answers both questions.
