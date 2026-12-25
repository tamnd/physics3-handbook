---
title: The particle is somewhere
---

The arrows of @sec:wfn-two-slits had no fixed length: we took the count at the centre as the unit, and only ratios mattered. A probability needs more. If you look everywhere, you find the particle, so the probabilities of all places add up to 1. This demand fixes the size of the wave function, and it rules out some waves altogether.

## One condition

Let the interval of @eq:wfn-interval grow until it is the whole line. The probability to find the particle somewhere on the line is 1:
$$ \int_{-\infty}^{\infty} |\Psi(x,t)|^2\,\mathrm{d}x = 1 . $$ {#eq:wfn-norm}
A wave function that obeys this condition is normalized. Q1 used the condition for the box in Chapter 13. Here you learn to impose it on any wave.

Suppose that you know the shape of a wave but not its size, for example "a bell, so wide". Call the shape $f(x)$, and write $\Psi = Nf$ with a number $N$. The Schrödinger equation does not care about $N$: if $f$ solves it, then $Nf$ solves it too. The condition then says $|N|^2\int |f|^2\,\mathrm{d}x = 1$. So there are three steps.

1. Square the absolute value of the shape.
2. Integrate over all places where it is not zero.
3. Divide 1 by the result, and take the root.

In one line,
$$ N = \left(\int_{-\infty}^{\infty} |f(x)|^2\,\mathrm{d}x\right)^{-1/2} . $$ {#eq:wfn-constant}
The condition fixes only $|N|$. You could multiply $N$ by $e^{i\beta}$, and the integral would stay 1. By @sec:wfn-two-slits a phase common to the whole wave has no effect, so we choose $N$ real and positive.

## Three shapes

@fig:wfn-states shows three shapes that return often in this volume. In each picture the area under $|\Psi|^2$ is 1.

::: figure fig:wfn-states {fig=q2-01-states width=1}
Three normalized states: (a) even over a box of width $a$, (b) falling on both sides as $e^{-|x|/b}$, (c) a Gaussian of width $s$. The curves are the densities $|\Psi|^2$. Each has the area 1. The shaded part holds the probability that is written in it.
:::

*The even box.* Directly behind a slit of width $a = \qty{62}{nm}$ the wave is about the same over the whole opening and zero beside it. The shape is $f = 1$ over a length $a$. The integral of $|f|^2$ is $a$, so $N = 1/\sqrt{a}$. In numbers, $N = \qty{0.127}{nm^{-1/2}}$. The density is $1/a = \qty{0.0161}{nm^-1}$: a chance of 1.6 percent for each nanometre.

*The two-sided exponential.* Let $f = e^{-|x|/b}$, with a length $b$. This is the shape for a particle that a narrow and deep well holds, as you will see in the next chapter. The square is $e^{-2|x|/b}$. The two sides are equal, so
$$ \int_{-\infty}^{\infty} e^{-2|x|/b}\,\mathrm{d}x = 2\int_0^{\infty} e^{-2x/b}\,\mathrm{d}x = 2 \times \frac{b}{2} = b . $$
So $N = 1/\sqrt{b}$. The tails never end, but they hold little. The probability to be farther than $b$ from the centre is $e^{-2} = 0.135$.

*The Gaussian.* Let $f = e^{-x^2/(4s^2)}$. The 4 is there so that the density is $e^{-x^2/(2s^2)}$, the bell curve with the standard deviation $s$. Its integral needs a trick, because no simple formula has this function as its derivative.

::: derivation der:wfn-gaussian (The area under a bell)
Call the area $G = \int_{-\infty}^{\infty} e^{-x^2/(2s^2)}\,\mathrm{d}x$. The trick is to compute $G^2$. Write the second factor with the letter $y$, since the name of the variable under an integral is free:
$$ G^2 = \int_{-\infty}^{\infty}\int_{-\infty}^{\infty} e^{-(x^2 + y^2)/(2s^2)}\,\mathrm{d}x\,\mathrm{d}y . $$
This is an integral over a plane, and the function depends only on the distance $r$ from the origin, $r^2 = x^2 + y^2$. So cut the plane into rings instead of squares. A ring of radius $r$ and width $\mathrm{d}r$ has the area $2\pi r\,\mathrm{d}r$. Then
$$ G^2 = \int_0^{\infty} e^{-r^2/(2s^2)}\,2\pi r\,\mathrm{d}r = 2\pi\left[-s^2 e^{-r^2/(2s^2)}\right]_0^{\infty} = 2\pi s^2 . $$
The factor $r$ from the ring made the integral easy. To check it, differentiate $-s^2e^{-r^2/(2s^2)}$: the result is $r\,e^{-r^2/(2s^2)}$. So $G = \sqrt{2\pi}\,s$, and with $N = G^{-1/2}$ the normalized wave is
$$ \Psi(x) = \frac{1}{(2\pi s^2)^{1/4}}\,e^{-x^2/(4s^2)} . $$ {#eq:wfn-gaussian}
:::

For $s = \qty{0.1}{nm}$, the size of an atom, this gives $N = \qty{2.00}{nm^{-1/2}}$ and the density $\qty{3.99}{nm^-1}$ at the centre. Between $-s$ and $s$ lies the probability 0.683, the number you know from the scatter of measurements (math3:P1).

You normalize once. If @eq:wfn-norm holds at one time, it holds at every later time, although the wave moves and spreads. The Schrödinger equation takes care of that. You will see why in the second half of this chapter, when we follow the flow of probability.

## A wave without ends

In the example of @sec:wfn-two-slits each electron had the momentum $p$. Q1 gave the wave of a particle with an exact momentum in Chapter 13:
$$ \Psi(x,t) = A\,e^{i(kx - \omega t)} , \qquad p = \hbar k . $$ {#eq:wfn-plane}
Try to normalize it. The absolute value of $e^{i(kx - \omega t)}$ is 1, so $|\Psi|^2 = |A|^2$ everywhere, from one end of the world to the other. The integral over the whole line is infinite, and no $N$ mends this.

So no particle can be in this state. That is no loss: a wave with one exact wavelength would have to be infinitely long, and nothing in a laboratory is. A real electron is in a wave train that begins and ends. Then why do we use @eq:wfn-plane at all? Because it is a good description of the middle of a long train, @fig:wfn-plane-wave. There are three honest ways to use it.

::: figure fig:wfn-plane-wave {fig=q2-01-plane-wave width=0.8}
(a) The real part of a wave train that begins and ends, with its envelope $|\Psi|$ (dashed). It can be normalized. (b) The plane wave that agrees with the middle of the train. Its absolute value is the same everywhere, and the area under its square is infinite.
:::

First, as a train of finite length. If the train has the length $L$ and is even inside, then $|A|^2 = 1/L$, as for the box. The results that matter must not depend on $L$, and you check this at the end.

Second, as a beam. A beam holds many particles, one after the other. Then let $|A|^2$ be the number of particles for each metre of the beam. It need not be 1 over the whole line. In a time $\Delta t$ all particles within the length $v\,\Delta t$ in front of a detector reach it. So the number that arrives in each second is
$$ R = |A|^2\,v . $$ {#eq:wfn-beam}

Third, for ratios. The two slits compared $P_{12}$ with $P_1$. The common factor $|A|^2$ dropped out, so its value did not matter.

::: example ex:wfn-beam (A nearly empty apparatus)
In the experiment with single electrons the speed was $v = \qty{1.453e7}{m/s}$, and one electron a second reached the detector. How many electrons are there for each metre of the beam?

From @eq:wfn-beam, $|A|^2 = R/v$. With $R = \qty{1.0}{s^-1}$ this is
$$ |A|^2 = \frac{R}{v} = \qty{6.88e-8}{m^-1} . $$
The mean distance between two electrons is $v/R$, which is 14500 kilometres. That is more than the diameter of the Earth, in an apparatus $\qty{1}{m}$ long. Each electron made its way through the slits with no other one near it.
:::

::: check chk:wfn-normalization
1. The density of a state is even from $x = 0$ to $x = \qty{4}{nm}$ and zero elsewhere. Find $N$ with its unit.
2. Two students normalize the same shape. One writes $N = \qty{2}{nm^{-1/2}}$, the other $N = \qty{-2}{nm^{-1/2}}$. Who is right?
3. Can the shape $f = 1$ for all $x$ be normalized? Can $f = e^{x/b}$, which grows without end to the right?
:::
