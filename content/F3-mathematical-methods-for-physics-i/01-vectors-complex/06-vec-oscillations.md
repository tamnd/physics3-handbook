---
title: Oscillations as turning arrows
---

Hang a mass on a spring, pull it down a little and let go. Its position changes with time as a cosine. So do the angle of a pendulum with a small swing, the voltage of the mains and the pressure in a pure tone:
$$ x(t) = A\cos(\omega t - \varphi) . $$ {#eq:vec-oscillation}
The amplitude $A$ is the largest value, and the angular frequency $\omega$ is $2\pi$ times the number of cycles per second. The phase constant $\varphi$ says when the crest comes: at $t = \varphi/\omega$. An oscillation of this kind is simple harmonic. M2, Chapter 1 finds where it comes from; this section needs only the cosine.

## The shadow of a turning arrow

Draw an arrow of length $A$ from the origin of the complex plane, and let it turn counterclockwise at the constant rate $\omega$. At $t = 0$ it is at the angle $-\varphi$. At the time $t$ it is the complex number
$$ z(t) = Ae^{i(\omega t - \varphi)} = \tilde{x}\,e^{i\omega t} , \qquad \tilde{x} = Ae^{-i\varphi} . $$ {#eq:vec-turning-arrow}
Its real part is $A\cos(\omega t - \varphi)$, which is @eq:vec-oscillation. The oscillation is the shadow of the turning arrow on the real axis (@fig:vec-turning-arrow). This is the **complex representation** of an oscillation: write the oscillating quantity as the real part of a complex number that turns,
$$ x(t) = \operatorname{Re}\bigl(\tilde{x}\,e^{i\omega t}\bigr) , $$ {#eq:vec-complex-representation}
and do the work with the complex number. The complex amplitude $\tilde{x}$ holds two facts in one number: its modulus is the amplitude $A$, and its argument is $-\varphi$, which gives the timing.

::: figure fig:vec-turning-arrow {fig=f3-01-turning-arrow width=1 interactive=turning-arrow}
(a) An arrow of length $A$ turns counterclockwise at the rate $\omega$ in the complex plane. Its shadow on the real axis is $A\cos(\omega t - \varphi)$. (b) The shadow against time: a cosine with its first crest at $t = \varphi/\omega$. The dots mark the arrow and its shadow at one time.
:::

The gain is that two operations become easy. The first is the time derivative. The derivative of $e^{i\omega t}$ is $i\omega e^{i\omega t}$, so to take it you multiply the complex amplitude by $i\omega$. The velocity has the amplitude $\omega A$ and is a quarter turn ahead of the position. The second is the sum: two oscillations of one frequency add as two arrows, as the next part shows. These two rules turn the differential equations of oscillators and circuits into algebra, in Chapter 13 of this book and in E1, Chapter 11.

## Adding two oscillations of one frequency

Two oscillations with the same $\omega$ have arrows that turn together, at a fixed angle to each other. Their sum turns with them, so it is one oscillation of the same frequency. Its complex amplitude is the sum of the two complex amplitudes:
$$ \operatorname{Re}\bigl(\tilde{x}_1 e^{i\omega t}\bigr) + \operatorname{Re}\bigl(\tilde{x}_2 e^{i\omega t}\bigr) = \operatorname{Re}\bigl((\tilde{x}_1 + \tilde{x}_2)\,e^{i\omega t}\bigr) . $$ {#eq:vec-add-oscillations}
Add the arrows head to tail, as in @sec:vec-adding, and read off the amplitude and the phase of the sum.

::: example ex:vec-one-cosine (One cosine from a cosine and a sine)
Write $x(t) = 3\cos\omega t + 4\sin\omega t$, in centimetres, as one cosine $A\cos(\omega t - \varphi)$.

*Estimate.* The amplitude is more than 4 and at most 7. The sine is larger, so the crest comes nearer to the crest of the sine, a quarter period after $t = 0$, than to the crest of the cosine.

*Complex amplitudes.* The cosine has $\tilde{x}_1 = 3$. The sine is a cosine a quarter period late, $\sin\omega t = \cos(\omega t - \pi/2)$, so it has $\tilde{x}_2 = 4e^{-i\pi/2} = -4i$. The sum is
$$ \tilde{x} = 3 - 4i = 5e^{-i\,0.927} , $$
because $\sqrt{3^2 + 4^2} = 5$ and $\arctan(4/3) = \qty{0.927}{rad} = 53.1^\circ$.

*Result.* $x(t) = 5\cos(\omega t - 0.927)$, in centimetres: $A = \qty{5}{cm}$ and $\varphi = \qty{0.927}{rad}$.

*Check.* At $t = 0$ the formula gives $5\cos(-0.927) = 3$, the same as $3 + 0$. At $\omega t = \pi/2$ it gives $5\cos(0.644) = 4$, the same as $0 + 4$. The phase, $53.1^\circ$, is nearer to $90^\circ$ than to $0^\circ$, as the estimate said. @fig:vec-two-oscillations shows the arrows and the curves.
:::

::: figure fig:vec-two-oscillations {fig=f3-01-two-oscillations width=1}
(a) The complex amplitudes of @ex:vec-one-cosine: $\tilde{x}_1 = 3$ and $\tilde{x}_2 = -4i$ head to tail, and their sum $\tilde{x} = 3 - 4i$, of modulus 5 at the angle $-0.927$. (b) $3\cos\omega t$, $4\sin\omega t$ and their sum $5\cos(\omega t - 0.927)$ against $\omega t$.
:::

The same rule gives the general result. For $C\cos\omega t + S\sin\omega t$, the complex amplitude is $C - iS$, so
$$ C\cos\omega t + S\sin\omega t = \sqrt{C^2 + S^2}\,\cos(\omega t - \varphi) , \qquad \cos\varphi = \frac{C}{\sqrt{C^2 + S^2}} , \quad \sin\varphi = \frac{S}{\sqrt{C^2 + S^2}} . $$ {#eq:vec-cos-sin-sum}
Use the signs of $C$ and $S$ to place $\varphi$ in the right quarter, as for the angle of a vector in @sec:vec-adding.

Let two loudspeakers play one note, and stand at a point where each wave by itself gives a pressure amplitude $p_0$. The second wave arrives later by the phase $\delta$. The two arrows then have the same length, with the angle $\delta$ between them, and their sum has the length $2p_0\cos(\delta/2)$. For $\delta = 0$ the waves add to twice the amplitude. For $\delta = \pi$ they cancel, and the point is quiet. @exr:vec-speakers asks for the numbers.

## Take the real part at the end

The complex representation works because the operations of this section are linear: sums, multiplication by real numbers and time derivatives. For these, the real part of the result is the result for the real parts, so you may take the real part at the end. A product of two oscillating quantities is not linear in them, and there the real part must come first. The power in a circuit is the product of a current and a voltage: $\operatorname{Re}(\tilde{I}e^{i\omega t}) \cdot \operatorname{Re}(\tilde{V}e^{i\omega t})$ is not $\operatorname{Re}(\tilde{I}\tilde{V}e^{2i\omega t})$. @sec:vec-misconceptions comes back to this. E1, Chapter 11 and the waves of M2 use the complex representation with this one care.

::: check chk:vec-oscillations
1. Write the complex amplitudes of $2\cos\omega t$, of $-3\sin\omega t$ and of $\cos(\omega t + \pi/4)$.
2. Write $\cos\omega t - \sin\omega t$ as one cosine.
3. A position is $x = \operatorname{Re}(\tilde{x}e^{i\omega t})$ with $\tilde{x} = \qty{2.0}{cm}$ and $\omega = \qty{10}{rad/s}$. Find the complex amplitude of the velocity, and the largest speed.
:::
