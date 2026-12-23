---
title: The energy of a wave
---

Flick one end of a long rope on the floor, and a cork that touches the far end jumps. Your hand is metres away, and no piece of the rope has come to the cork from you. Each piece only moved aside and back. Sound does the same when it moves the drum of your ear. So a wave can do work far from its source: it [carries energy]{.idx key="wave!energy carried by"}. In this section we find how much energy a wave has on each metre of string.

## Kinetic and potential energy

We use the [ideal string]{.idx key="string!ideal"} of @sec:weq-string, with the mass per length $\mu$, the tension $F_\mathrm{T}$ and small slopes. Take the piece from $x$ to $x + \mathrm{d}x$. Its mass is $\mu\,\mathrm{d}x$ and its velocity is $\partial y/\partial t$, so its [kinetic energy]{.idx key="string!kinetic energy of"} is $\tfrac12\mu\,\mathrm{d}x\,(\partial y/\partial t)^2$. The kinetic energy per length is
$$ u_K = \frac12\,\mu\,\left(\frac{\partial y}{\partial t}\right)^2 . $$ {#eq:trw-uk}

The [potential energy]{.idx key="string!potential energy of"} is less clear. A string at rest is straight. A wave tilts each piece, and a tilted piece is longer than the length $\mathrm{d}x$ that it covers. The tension does work when it stretches the piece, and this work is stored, as in a stretched spring.

::: derivation der:trw-energy (The potential energy of a tilted piece)
At rest the piece covers the length $\mathrm{d}x$. In the wave its ends differ in height by $\mathrm{d}y = (\partial y/\partial x)\,\mathrm{d}x$, so its length is (@fig:trw-stretch-piece)
$$ \mathrm{d}s = \sqrt{\mathrm{d}x^2 + \mathrm{d}y^2} = \mathrm{d}x\,\sqrt{1 + \left(\frac{\partial y}{\partial x}\right)^2} \approx \mathrm{d}x\left(1 + \frac12\left(\frac{\partial y}{\partial x}\right)^2\right) . $$
The last step uses $\sqrt{1 + \varepsilon} \approx 1 + \varepsilon/2$ for a small $\varepsilon$. So the piece is longer by $\mathrm{d}s - \mathrm{d}x = \tfrac12(\partial y/\partial x)^2\,\mathrm{d}x$. The ideal string keeps the same tension $F_\mathrm{T}$ as it stretches, so the work needed to stretch the piece is $F_\mathrm{T}$ times this extra length. This work is the potential energy of the piece.
:::

::: lean der:trw-energy
Lean checks this derivation for $\varepsilon \ge 0$. It shows that $\sqrt{1 + \varepsilon} \le 1 + \varepsilon/2$, and that the error $1 + \varepsilon/2 - \sqrt{1 + \varepsilon}$ is at most $\varepsilon^2/8$. For any $F_\mathrm{T}$, $\partial y/\partial x$ and $\mathrm{d}x$, it shows that $F_\mathrm{T}$ times the extra length is $\tfrac12 F_\mathrm{T}(\partial y/\partial x)^2\,\mathrm{d}x$. For a wave $y = f(x - vt)$ with a differentiable $f$, it also shows that $\tfrac12\mu(\partial y/\partial t)^2 = \tfrac12\mu v^2(\partial y/\partial x)^2$, so @eq:trw-uk and @eq:trw-uu are equal when $F_\mathrm{T} = \mu v^2$.
:::

::: figure fig:trw-stretch-piece {fig=m2-07-stretch-piece width=0.45}
A piece of string tilted by a wave, and the same piece at rest. The tension pulls on each end along the string. The tilted piece is the hypotenuse of a right triangle, so it is longer than the piece at rest.
:::

The potential energy per length is
$$ u_U = \frac12\,F_\mathrm{T}\,\left(\frac{\partial y}{\partial x}\right)^2 . $$ {#eq:trw-uu}
It depends on the slope, not on the height. A string that is raised but stays straight has no extra potential energy in this model, because gravity is left out. The energy is where the string is tilted.

## The two parts are equal

Now take a wave that moves to the right, $y = f(x - vt)$. Then $\partial y/\partial x = f'$ and $\partial y/\partial t = -v f'$, where $f'$ is the derivative of $f$ at $x - vt$. Put them in @eq:trw-uk and @eq:trw-uu:
$$ u_K = \frac12\,\mu v^2 f'^2 , \qquad u_U = \frac12\,F_\mathrm{T} f'^2 . $$
With $v^2 = F_\mathrm{T}/\mu$ (@eq:weq-speed), $\mu v^2 = F_\mathrm{T}$, so the two are equal at each point and at each time. The **energy per length of a wave** $u$ is the sum $u_K + u_U$. For a wave that moves in one direction it is
$$ u = u_K + u_U = \mu\,\left(\frac{\partial y}{\partial t}\right)^2 = F_\mathrm{T}\,\left(\frac{\partial y}{\partial x}\right)^2 . $$ {#eq:trw-energy-equal}
For a wave that moves to the left, $y = g(x + vt)$, the same steps give the same result. For the sum of two waves that move in opposite directions the two parts are not equal. Chapter 8 shows that in a standing wave they take turns.

@fig:trw-energy-pulse shows the [energy of a pulse]{.idx key="pulse!energy of"}. The energy sits on the two sides of the bump, where the string is steep. At the top of the bump the slope is zero, so the piece there has no potential energy. It also stops for an instant as it turns from up to down, so it has no kinetic energy. The energy moves with the pulse and keeps its shape, because $u$ is a function of $x - vt$ too.

::: figure fig:trw-energy-pulse {fig=m2-07-energy-pulse width=1}
A pulse on a string at four times, and under each the energy per length $u$ on its own base line. The dotted lines mark the top of the pulse. Where is the energy at the top of the pulse, and where is the most energy?
:::

## A harmonic wave

For the harmonic wave $y = A\cos(\omega t - kx)$ of @eq:weq-harmonic, $\partial y/\partial t = -\omega A\sin(\omega t - kx)$, and @eq:trw-energy-equal gives
$$ u = \mu\omega^2 A^2 \sin^2(\omega t - kx) . $$
The mean of $\sin^2$ over a period is $\tfrac12$, so the mean energy per length is
$$ \langle u \rangle = \frac12\,\mu\omega^2 A^2 . $$ {#eq:trw-energy-harmonic}

This mean has a simple meaning. Each piece of the string moves in simple harmonic motion with the amplitude $A$ and the angular frequency $\omega$. An oscillator of mass $\mu\,\mathrm{d}x$ has the energy $\tfrac12(\mu\,\mathrm{d}x)\omega^2A^2$ (@eq:sho-energy with $k = m\omega^2$), so the mean energy per length is the energy of the pieces as oscillators.

But the way the energy changes is not that of an oscillator. In an oscillator the kinetic and the potential energy take turns, and the total stays constant (@eq:sho-mean-energy). In a [travelling wave]{.idx key="travelling wave!energy of"} they rise and fall together (@fig:trw-energy-harmonic). A piece at a crest has no energy at all, and a piece that crosses the line of rest has $\mu\omega^2A^2$ per length, twice the mean. So the energy of a piece is not constant. A quarter of a period later the crest has moved on and the same piece has the most energy. The energy has flowed into it from the string on its left. The next section finds the rate of this flow.

::: figure fig:trw-energy-harmonic {fig=m2-07-energy-harmonic width=1 interactive=trw-energy-flow}
A harmonic wave at one time (top), and its energy per length (bottom), which is the sum of two equal parts. The energy is largest where the string crosses its line of rest, and zero at the crests and the troughs. The dashed line is the mean.
:::

::: check chk:trw-energy
1. A rope of \qty{0.10}{kg/m} carries a harmonic wave with the amplitude \qty{2.0}{cm} at \qty{3.0}{Hz}. Find the mean energy per metre of rope.
2. The amplitude of a wave doubles. By what factor does the mean energy per length change? And if the frequency doubles instead?
3. In @fig:trw-energy-pulse, which two pieces of the string have the most energy, and why is it zero at the top?
4. A pulse moves to the right and an equal pulse upside down moves to the left. At the instant when they overlap, the string is straight. Where is the energy at that instant?
:::
