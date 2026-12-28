---
title: Width in space and width in wave number
---

The Gaussian packet of Section 1 is narrow in $x$ when it is wide in $k$. This section makes "narrow" and "wide" exact, with standard deviations. It then shows that no packet of any shape can be narrow in both.

## Widths as standard deviations

Let $\psi$ be normalized. Then $|\psi(x)|^2$ is a probability density in $x$, and by @eq:wpk-parseval $|\phi(k)|^2$ is a probability density in $k$. Each has a mean and a standard deviation (math3:P1, Chapter 6):
$$
\langle x\rangle = \int x\,|\psi|^2\,\mathrm{d}x, \qquad (\Delta x)^2 = \int\bigl(x - \langle x\rangle\bigr)^2|\psi|^2\,\mathrm{d}x,
$$ {#eq:wpk-width-x}
$$
\langle k\rangle = \int k\,|\phi|^2\,\mathrm{d}k, \qquad (\Delta k)^2 = \int\bigl(k - \langle k\rangle\bigr)^2|\phi|^2\,\mathrm{d}k.
$$ {#eq:wpk-width-k}
The integrals run over the whole line. These are the rms widths of F4, for a wave in space (@eq:ftr-rms-widths). Their meaning comes from Born's rule. Prepare many particles in the same state $\psi$ and find the position of each. The results scatter about the mean $\langle x\rangle$ with the standard deviation $\Delta x$. Measure the wave number on another set of particles in the same state. Those results scatter about $\langle k\rangle$ with the standard deviation $\Delta k$.

For the Gaussian packet the two densities are the normal distributions of @thm:wpk-gaussian, so
$$
\Delta x = \sigma, \qquad \Delta k = \frac{1}{2\sigma}, \qquad \Delta x\,\Delta k = \frac{1}{2}.
$$ {#eq:wpk-gauss-widths}
The product does not depend on $\sigma$. Make the packet three times narrower, and its band of wave numbers grows three times wider, @fig:wpk-gauss-widths.

::: figure fig:wpk-gauss-widths {fig=q1-12-gauss-widths width=1 alt="Two graphs side by side. Graph a: three bell-shaped curves of the probability density against the position in nanometres, from minus 6 to 6, a tall narrow one, a middle one and a low wide one. Graph b: three bell-shaped curves of the probability density against the wave number minus k0 in inverse nanometres, from minus 1.5 to 1.5, in the opposite order: the low wide curve of graph b belongs to the tall narrow curve of graph a. Each curve carries its width, 0.5, 1 and 2 nm in graph a and 1, 0.5 and 0.25 per nm in graph b."}
Gaussian packets of three widths. (a) The density $|\psi|^2$ for $\Delta x = 0.5$, 1 and $\qty{2}{nm}$. (b) The density $|\phi|^2$ of the same packets, with $\Delta k = 1$, 0.5 and $\qty{0.25}{nm^{-1}}$. The same line style marks one packet in both graphs. The narrowest packet in space is the widest in wave number, and $\Delta x\,\Delta k = 1/2$ for each.
:::

::: example ex:wpk-dk-1nm (A packet 1 nm wide)
An electron of $\qty{100}{eV}$ is in a Gaussian packet with $\Delta x = \qty{1.0}{nm}$. Find $\Delta k$, and compare it with the mean wave number of @ex:wpk-electron-100.

By @eq:wpk-gauss-widths,
$$
\Delta k = \frac{1}{2\Delta x} = \frac{1}{2 \times \qty{1.0e-9}{m}} = \qty{5.0e8}{m^{-1}}.
$$
The mean wave number is $k_0 = \qty{5.12e10}{m^{-1}}$, so $\Delta k/k_0 = 0.0098$. The wave numbers in the packet spread by about 1 percent of their mean, and so do the wavelengths. The packet holds about $4\Delta x/\lambda = 33$ crests between $-2\Delta x$ and $2\Delta x$.
:::

## No packet beats the Gaussian

Can a packet of some other shape have a smaller product than $1/2$? The answer is no.

::: theorem thm:wpk-width-bound (The width relation) {lean="none: the inequality from the Cauchy-Schwarz inequality and integration by parts is a target of the Lean list of Q1 that is not written yet"}
Let $\psi$ be normalized, let $x\psi$ and the derivative $\psi'$ be square integrable, and let $x|\psi|^2 \to 0$ as $|x| \to \infty$. Then $\Delta x$ and $\Delta k$ are finite and
$$
\Delta x\,\Delta k \geq \frac{1}{2},
$$ {#eq:wpk-width-bound}
with equality only for a Gaussian packet, @eq:wpk-gauss-x, shifted to any centre in $x$ and in $k$.
:::

Here is the proof. First move the packet so that $\langle x\rangle = 0$, and multiply it by $e^{-i\langle k\rangle x}$ so that $\langle k\rangle = 0$. Neither step changes $\Delta x$ or $\Delta k$. The transform of $\psi'$ is $ik\phi$ (@eq:ftr-derivative), so by @eq:wpk-parseval
$$
(\Delta k)^2 = \int k^2|\phi|^2\,\mathrm{d}k = \int|\psi'|^2\,\mathrm{d}x,
$$ {#eq:wpk-dk-derivative}
the same rule as @eq:ftr-width-from-derivative. A packet that changes fast in $x$ has a wide band of $k$. Now take any real number $\beta$ and look at the integral
$$
0 \leq \int\bigl|x\psi + \beta\psi'\bigr|^2\,\mathrm{d}x = (\Delta x)^2 - \beta + \beta^2(\Delta k)^2.
$$
The middle term comes from $\int x\,(\psi^*\psi' + \psi\psi'^*)\,\mathrm{d}x = \int x\,\frac{\mathrm{d}|\psi|^2}{\mathrm{d}x}\,\mathrm{d}x = -1$, by parts. A quadratic in $\beta$ that is never negative has no two real roots, so its discriminant is not positive: $1 - 4(\Delta x)^2(\Delta k)^2 \leq 0$. That is @eq:wpk-width-bound. Equality needs $x\psi + \beta\psi' = 0$ for one $\beta$, whose solution is $\psi \propto e^{-x^2/(2\beta)}$, the Gaussian with $\beta = 2\sigma^2$.

The relation is a fact about a function and its transform. It holds for sound, for pulses of light and for waves on water, with $t$ and $\omega$ or $x$ and $k$. No physics beyond the Fourier integral has entered yet.

## Other shapes

Other shapes give larger products, and @fig:wpk-shapes compares three with the same $\Delta x$. A triangle $\psi \propto 1 - |x|/b$ on $|x| < b$ has $(\Delta x)^2 = b^2/10$. Its derivative is $\mp 1/b$, so @eq:wpk-dk-derivative gives $(\Delta k)^2 = 3/b^2$, and $\Delta x\,\Delta k = \sqrt{3/10} = 0.548$ (@exr:wpk-triangle). A square packet, $\psi$ constant on $|x| < b$ and zero outside, has $\Delta x = b/\sqrt{3}$ but no finite $\Delta k$. Its transform is $\phi \propto \sin(kb)/k$, so $k^2|\phi|^2$ does not fall off at large $k$, and the integral for $(\Delta k)^2$ grows without bound. The sharp edges need waves of every wave number.

::: figure fig:wpk-shapes {fig=q1-12-shapes width=1 alt="Two graphs side by side. Graph a: three packets against the position, all with the same width: a bell-shaped Gaussian, a triangle and a flat-topped square with sharp edges. Graph b: their probability densities against the wave number on one axis: the Gaussian falls smoothly to zero, the triangle has a central peak that falls almost to zero, and the square has a central peak with side lobes that fall off slowly. A key gives the products 0.500, 0.548 and infinity for the three shapes."}
Three packets with the same width $\Delta x = 1$, in some unit of length. (a) A Gaussian (ink), a triangle (accent) and a square (dashed). (b) Their densities $|\phi|^2$ against $k$ in the inverse unit. The Gaussian has the product $\Delta x\,\Delta k = 0.500$ and the triangle 0.548. The side lobes of the square fall off only as $1/k^2$, so its $\Delta k$ is infinite.
:::

For a shape like the square, a standard deviation is a poor measure of the width. The distance to the first zero of $\phi$ is a better one. For the square it is $\pi/b$, and the full width of the packet is $2b$, so their product is $2\pi$. Each measure of width has its own constant, such as $1/2$ for standard deviations and $2\pi$ here. The rule that a narrow packet has a wide band holds for all of them. The bound $\Delta x\,\Delta k \geq 1/2$ with its exact constant needs the standard deviations.

## Time and frequency

The same theorem holds in time. A signal of duration $\Delta t$ has a band of angular frequencies $\Delta\omega$ with $\Delta t\,\Delta\omega \geq 1/2$. In the frequency $f = \omega/2\pi$ this is $\sigma_t\sigma_f \geq 1/(4\pi)$, the relation of M2 (@eq:fou-uncertainty). Dennis Gabor stated it for signals in 1946, in his theory of communication [@gabor1946]. The beep of @fig:wpk-opening has a Gaussian envelope with $\sigma_t = \qty{2}{ms}$. Its spectrum has the least possible width, $\sigma_f = 1/(4\pi \times \qty{2}{ms}) = \qty{39.8}{Hz}$. The spectra of two such beeps, one at $\qty{1000}{Hz}$ and one at $\qty{1010}{Hz}$, lie almost on top of each other. Section 7 measures this with a phone.

::: check chk:wpk-widths
1. A Gaussian packet has $\Delta x = \qty{2}{nm}$. What is $\Delta k$?
2. A packet is made half as wide, with the same shape. What happens to $\Delta k$ and to the product $\Delta x\,\Delta k$?
3. Can a packet have $\Delta x = \qty{1.0}{nm}$ and $\Delta k = \qty{0.40}{nm^{-1}}$?
:::
