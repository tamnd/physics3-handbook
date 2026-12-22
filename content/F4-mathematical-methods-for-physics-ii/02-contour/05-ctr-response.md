---
title: Response and causality
---

A body on a spring answers a force with a motion, a medium answers the field of a light wave with a polarization, and a circuit answers a voltage with a current. When the answer is linear and the system does not change with time, one function of the frequency describes the answer to every steady drive, and one function of the time describes the answer to a short kick. This section ties the two together, finds where causality puts the poles of the first, and computes the second from those poles with the residue theorem.

## The response function

Take the oscillator of F3, Chapter 13, a body of mass $m$ with the natural angular frequency $\omega_0$ and the damping rate $\gamma$, driven by a force $F(t)$:
$$ \ddot x + 2\gamma\,\dot x + \omega_0^2\,x = \frac{F(t)}{m} . $$ {#eq:ctr-oscillator}
A force $\tilde F e^{i\omega t}$ gives the steady answer $x = \chi(\omega)\tilde F e^{i\omega t}$, where $\chi$ is the complex amplitude of F3, Chapter 13, divided by the force:
$$ \chi(\omega) = \frac{1}{m(\omega_0^2 - \omega^2 + 2i\gamma\omega)} . $$ {#eq:ctr-oscillator-response}
This is the response function of the oscillator. It has the form of @eq:ctr-opening-response, with $1/m$ in place of $\omega_\mathrm{p}^2$. Write it as $\chi = \chi' - i\chi''$, with the real functions
$$ \chi' = \frac{\omega_0^2 - \omega^2}{mD} , \qquad \chi'' = \frac{2\gamma\omega}{mD} , \qquad D = (\omega_0^2 - \omega^2)^2 + 4\gamma^2\omega^2 . $$ {#eq:ctr-oscillator-parts}
The minus sign makes $\chi''$ positive for $\omega > 0$; @sec:ctr-kramers-kronig shows that $\chi''$ measures the power that the oscillator absorbs.

A kick, a force that acts for a time much shorter than $1/\omega_0$ and $1/\gamma$ and gives the impulse $J$, leaves the body at its place with the velocity $J/m$. Its later motion is $x(t) = J\,G(t)$, where $G(t)$ is the answer to a kick of unit impulse at $t = 0$. Any force is a train of kicks $F(t')\,\mathrm{d}t'$, and since @eq:ctr-oscillator is linear their answers add:
$$ x(t) = \int_{-\infty}^{\infty} G(t - t')\,F(t')\,\mathrm{d}t' . $$ {#eq:ctr-superposition}
For $F = \tilde F e^{i\omega t}$, put $\tau = t - t'$; then $x(t) = \tilde F e^{i\omega t}\int G(\tau)\,e^{-i\omega\tau}\,\mathrm{d}\tau$, so
$$ \chi(\omega) = \int_{-\infty}^{\infty} G(\tau)\,e^{-i\omega\tau}\,\mathrm{d}\tau . $$ {#eq:ctr-chi-from-g}
The response function is the Fourier transform of the answer to a kick. Chapter 3 shows that the transform can be undone,
$$ G(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty}\chi(\omega)\,e^{i\omega t}\,\mathrm{d}\omega , $$ {#eq:ctr-g-from-chi}
so the two functions carry the same information. This section uses @eq:ctr-g-from-chi and checks it on the oscillator.

## Causality as analyticity

The body cannot move before it is kicked, so $G(\tau) = 0$ for $\tau < 0$, and the integral @eq:ctr-chi-from-g runs from $0$ only. Now let $\omega = u - iv$ be complex. Then
$$ e^{-i\omega\tau} = e^{-iu\tau}\,e^{-v\tau} , $$
and for $v > 0$ and $\tau > 0$ the factor $e^{-v\tau}$ makes the integral converge faster than on the real axis. The integral can then be differentiated with respect to $\omega$ under the integral sign, so $\chi$ is analytic in the whole lower half plane, $\operatorname{Im}\omega < 0$. It also goes to zero there as $|\omega|$ grows: a body cannot follow a push that changes much faster than it can move. A causal response has no pole in the lower half plane.

The poles of @eq:ctr-oscillator-response are the zeros of $\omega_0^2 - \omega^2 + 2i\gamma\omega$,
$$ \omega_\pm = \pm\omega_\mathrm{d} + i\gamma , \qquad \omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2} , $$ {#eq:ctr-oscillator-poles}
for $\gamma < \omega_0$, and $\omega = i\bigl(\gamma \pm \sqrt{\gamma^2 - \omega_0^2}\bigr)$ for $\gamma > \omega_0$. For every positive damping both lie in the upper half plane (@fig:ctr-response). As $\gamma$ grows from $0$, the two poles leave the real axis at $\pm\omega_0$ and climb the circle $|\omega| = \omega_0$, since $\omega_\mathrm{d}^2 + \gamma^2 = \omega_0^2$. They meet at $i\omega_0$ at critical damping and then part along the imaginary axis, one upward and one down toward $0$, which it never reaches. The oscillator is causal for every damping, as it must be.

Books that write a wave as $e^{-i\omega t}$ have the complex conjugate of this $\chi$. There a causal response is analytic in the upper half plane and its poles lie below the axis. The physics is the same; only the side changes.

::: figure fig:ctr-response {fig=f4-02-response width=1 interactive=response}
(a) The poles of @eq:ctr-oscillator-response in the plane of a complex $\omega$ for $\gamma = 0.2\,\omega_0$ (dots), and the paths that they follow as $\gamma$ grows from $0$ to $2\omega_0$ (ink). The lower half plane, where $\chi$ is analytic, is shaded. (b) The two parts $m\omega_0^2\chi'$ (ink) and $m\omega_0^2\chi''$ (accent) of @eq:ctr-oscillator-parts against $\omega/\omega_0$, for the same damping. In the moving figure, sliders set $\omega_0$ and $\gamma$; the poles move, and $\chi'$, $\chi''$ and the answer to a kick follow.
:::

## The answer to a kick by residues

For $t < 0$ the factor $e^{i\omega t}$ of @eq:ctr-g-from-chi is small in the lower half plane: at $\omega = u - iv$ its size is $e^{vt}$. Close the real axis there with a half circle, run clockwise (@fig:ctr-impulse). Since $\chi$ falls as $1/|\omega|^2$, the half circle adds nothing as its radius grows, by the bound of @sec:ctr-residues. The path encloses no pole, so $G(t) = 0$ for $t < 0$: the residue theorem gives back causality from the place of the poles.

For $t > 0$ close the path in the upper half plane, counterclockwise, round both poles. With $\omega_0^2 - \omega^2 + 2i\gamma\omega = -(\omega - \omega_+)(\omega - \omega_-)$ and $\omega_+ - \omega_- = 2\omega_\mathrm{d}$, the residues of $\chi e^{i\omega t}$ are $-e^{i\omega_+ t}/(2m\omega_\mathrm{d})$ at $\omega_+$ and $e^{i\omega_- t}/(2m\omega_\mathrm{d})$ at $\omega_-$. So
$$ G(t) = \frac{2\pi i}{2\pi}\,\frac{e^{i\omega_- t} - e^{i\omega_+ t}}{2m\omega_\mathrm{d}} = \frac{i\,e^{-\gamma t}\bigl(e^{-i\omega_\mathrm{d}t} - e^{i\omega_\mathrm{d}t}\bigr)}{2m\omega_\mathrm{d}} = \frac{e^{-\gamma t}\sin\omega_\mathrm{d}t}{m\omega_\mathrm{d}} . $$ {#eq:ctr-kick-response}
The imaginary part $\gamma$ of the poles is the rate at which the swing dies, and their real part $\pm\omega_\mathrm{d}$ is its angular frequency. A pole closer to the real axis rings longer. In F3, Chapter 13, the same motion is the free solution that starts at $x = 0$ with the velocity $J/m$.

::: figure fig:ctr-impulse {fig=f4-02-impulse width=1}
(a) For $t < 0$ the path closes in the lower half plane, where $e^{i\omega t}$ is small, and encloses no pole. (b) For $t > 0$ it closes in the upper half plane, round both poles $\pm\omega_\mathrm{d} + i\gamma$ (dots). (c) The body of @ex:ctr-kick: its position $x$ (accent) against the time, between the envelopes $\pm(J/m\omega_\mathrm{d})\,e^{-\gamma t}$ (dashed); it is zero before the kick at $t = 0$, and the dot marks its first maximum.
:::

::: example ex:ctr-kick (A kicked body)
A body of \qty{0.50}{kg} on a spring of \qty{12.5}{N/m}, with the damping rate $\gamma = \qty{0.40}{s^{-1}}$, rests at $x = 0$. At $t = 0$ a hammer gives it the impulse $J = \qty{0.10}{N s}$. Find the poles of its response, its motion and its first maximum.

*Estimate.* Without damping the body would leave at \qty{0.20}{m/s} and swing with $\omega_0 = \qty{5}{s^{-1}}$, so with the amplitude \qty{0.04}{m}, reached after a quarter period, about \qty{0.31}{s}. In that time the damping takes away about an eighth. Expect about \qty{3.5}{cm}.

*Solution.* Here $\omega_0 = \sqrt{12.5/0.50}\,\unit{s^{-1}} = \qty{5}{s^{-1}}$ and $\omega_\mathrm{d} = \sqrt{25 - 0.16}\,\unit{s^{-1}} = \qty{4.983974}{s^{-1}}$, so the poles are at $\omega = \pm 4.983974 + 0.40\,i$ in $\unit{s^{-1}}$, in the upper half plane. By @eq:ctr-kick-response, for $t > 0$,
$$ x(t) = \frac{J}{m\omega_\mathrm{d}}\,e^{-\gamma t}\sin\omega_\mathrm{d}t , \qquad \frac{J}{m\omega_\mathrm{d}} = \frac{0.10}{0.50 \times 4.983974}\ \mathrm{m} = \qty{0.0401286}{m} , $$
and $x = 0$ for $t < 0$. The first maximum is where $\dot x = 0$, so $\tan\omega_\mathrm{d}t_1 = \omega_\mathrm{d}/\gamma = 12.459935$. This gives $\omega_\mathrm{d}t_1 = 1.490711$ and $t_1 = \qty{0.299101}{s}$. There $\sin\omega_\mathrm{d}t_1 = \omega_\mathrm{d}/\omega_0 = 0.996795$ and $e^{-\gamma t_1} = e^{-0.119640} = 0.887239$, so
$$ x(t_1) = 0.0401286 \times 0.887239 \times 0.996795\ \mathrm{m} = \qty{0.0354896}{m} = \qty{3.549}{cm} . $$

*Check.* The velocity right after the kick is $\dot x(0) = 0.0401286 \times 4.983974\ \unit{m/s} = \qty{0.200000}{m/s} = J/m$, as the kick demands. The swing dies to half in $\ln 2/\gamma = \qty{1.73}{s}$, about 1.4 periods of \qty{1.26}{s} (@fig:ctr-impulse).
:::

::: check chk:ctr-response
1. Where are the poles of $\chi$ for $\omega_0 = \qty{5}{s^{-1}}$ and $\gamma = \qty{3}{s^{-1}}$? And for $\gamma = \qty{13}{s^{-1}}$?
2. A response function has a pole at $\omega = 2 - 0.1i$. Can it be the response of a causal system, in the convention $e^{i\omega t}$ of this book?
3. Why does the half circle in the lower half plane add nothing to @eq:ctr-g-from-chi for $t < 0$, and why can it not be used for $t > 0$?
4. Two oscillators have the same $\omega_0$; the poles of one are twice as far from the real axis as those of the other. How do their answers to a kick differ?
:::
