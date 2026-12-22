---
title: Linearity and its limits
---

Two people hold the ends of a long rope, and each sends a bump toward the other. The bumps meet in the middle, and a moment later each one runs on to the far end, unchanged. The reason is that the wave equation is linear: the unknown $y$ and its derivatives appear only to the first power. In this section we see what [linearity]{.idx} means for two waves on one string. Then we go back to the conditions of @sec:weq-string, and find where each one fails.

## Two pulses on one string

Let $y_1(x, t)$ and $y_2(x, t)$ both solve @eq:weq-wave. Their sum also solves it, because the second derivative of a sum is the sum of the second derivatives:
$$ \frac{\partial^2 (y_1 + y_2)}{\partial t^2} = v^2\,\frac{\partial^2 y_1}{\partial x^2} + v^2\,\frac{\partial^2 y_2}{\partial x^2} = v^2\,\frac{\partial^2 (y_1 + y_2)}{\partial x^2} . $$
The same holds for $c_1y_1 + c_2y_2$ with any constants $c_1$ and $c_2$. This is the [superposition principle]{.idx key="superposition, principle of"} of E1 Chapter 1, now for waves. We used it already: d'Alembert's solution is a sum of two waves, and a pulse is a sum of harmonic waves.

@fig:weq-pass-through shows two pulses that meet. While they overlap, the string has the shape of their sum, which looks like neither pulse. After they part, each has its own shape and speed again, as if the other had not been there. Two balls that meet bounce off each other; two waves on a string pass through each other. If an upward pulse meets an equal downward pulse, the string is straight for an instant. The pulses have not gone. The string is still moving there, and a moment later the two pulses come out again.

::: figure fig:weq-pass-through {fig=m2-06-pass-through width=1}
A tall narrow pulse moving to the right and a wide low pulse, upside down, moving to the left, on one string at four times. The dark curve is the string; the dashed curves are the two pulses. Look at the shapes after the meeting.
:::

## Where the conditions fail

@der:weq-string used two approximations: small slopes, and a tension that does not change. @fig:weq-large-pluck shows the size of each error.

::: figure fig:weq-large-pluck {fig=m2-06-large-pluck width=1}
(a) The error of the step $\sin\theta \approx \tan\theta$ against the slope $\tan\theta$ of the string. (b) The rise of the tension of the guitar string of @ex:weq-guitar when its middle is pulled aside by $h$. Compare the errors at the slope that the pull of (b) gives.
:::

The first step replaced $\sin\theta$ by the slope $\tan\theta$. Its relative error is $(\tan\theta - \sin\theta)/\tan\theta = 1 - \cos\theta$. For the slope 0.1 this is 0.5 percent, for 0.3 it is 4.2 percent, and for 0.5 it is 10.6 percent. A pulse with a slope of 0.1 obeys the wave equation well. A pulse with slopes near 0.5 does not.

The second condition is that the tension does not change. But a string pulled aside gets longer, and a longer string has more tension. Pull the middle of a string of length $L$ aside by $h$, into a triangle. Each half grows from $L/2$ to $\sqrt{(L/2)^2 + h^2} \approx L/2 + h^2/L$, so the string stretches by $2h^2/L$. [Hooke's law]{.idx} for a wire with Young's modulus $Y$ and cross-section $A_\mathrm{c}$ then gives the rise of the tension
$$ \Delta F_\mathrm{T} = YA_\mathrm{c}\,\frac{2h^2}{L^2} . $$ {#eq:weq-tension-rise}
For the guitar string of @ex:weq-guitar, $YA_\mathrm{c} = \qty{2.00e11}{Pa} \times \pi(\qty{0.30e-3}{m})^2/4 = \qty{1.414e4}{N}$. A pull of $h = \qty{3.0}{mm}$ gives $\Delta F_\mathrm{T} = \qty{1.414e4}{N} \times 2 \times (\qty{3.0e-3}{m})^2/(\qty{0.65}{m})^2 = \qty{0.60}{N}$, 0.86 percent of \qty{70}{N}. A pull of \qty{10}{mm} gives \qty{6.7}{N}, 9.6 percent.

The slope of the string at $h = \qty{3.0}{mm}$ is $2h/L = 0.0092$, and the error of the first step is only $4 \times 10^{-5}$ there. So for a steel string the tension fails first, long before the slopes are large. Then the speed depends on the amplitude, and the equation is no longer linear. A hard pluck raises the tension, so a guitar string sounds a little sharp at first and falls back to its pitch as the sound dies away.

The ideal string had two more conditions. A real wire resists bending; Chapter 10 adds the stiffness and finds that short waves then move faster. A real string also loses energy to the air and to its supports, as the oscillators of Chapter 2 do.

## The crack of a whip

A [whip]{.idx key="whip, crack of"} is a string whose mass per length falls from the handle to the tip, as in @fig:weq-whip. A flick of the handle sends a loop along it. As a rough model, take the tension about the same all along the whip. By @eq:weq-speed the loop then runs faster where $\mu$ is smaller. The loop also carries its energy along, and near the tip that energy is in less and less mass, so the pieces of the loop must move faster and faster. [Krehl]{.idx key="Krehl, Peter"}, [Engemann]{.idx key="Engemann, Stephan"} and [Schwenkel]{.idx key="Schwenkel, Detlef"} filmed the tip of a whip and recorded the sound at the same time [@krehl1998]. The crack comes when the loop near the tip passes the speed of sound: it is a small [sonic boom]{.idx}. They measured the tip at more than twice the speed of sound.

::: figure fig:weq-whip {fig=m2-06-whip width=1}
A whip drawn as a band whose thickness falls from the handle to the tip, as its mass per length does. One loop is shown at three times. The arrows show the speed of the loop. A sketch, not to scale. See how the loop changes its shape as it runs into the thin part.
:::

The wave equation of this chapter does not describe a whip. The loop has large slopes, the tension changes along the whip and in time, and the speeds are not small. [McMillen]{.idx key="McMillen, Thomas"} and [Goriely]{.idx key="Goriely, Alain"} treat the whip as a tapered elastic rod and find how the taper concentrates the energy in the tip [@mcmillen2003]. The linear equation still gives the reason: a wave runs into lighter and lighter string, and its motion grows.

::: check chk:weq-linearity
1. Two equal pulses, one up and one down, meet on a string and cancel for an instant. Where is the energy of the string at that instant?
2. The slope of a pulse is 0.2 at its steepest. Find the error of the step $\sin\theta \approx \tan\theta$ there.
3. By what percentage does the wave speed of the guitar string rise when the tension rises by 9.6 percent?
:::
