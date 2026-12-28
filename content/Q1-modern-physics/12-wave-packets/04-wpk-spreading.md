---
title: The spreading of a free packet
---

Section 1 moved a packet at the group velocity and dropped one term of the Taylor series. That term makes a packet of matter waves wider as it moves, even in empty space with no force on it. This section finds how fast, and why an electron spreads in a fraction of a femtosecond while a grain of dust takes a year.

## Each wave number has its own speed

In a free packet the wave with the wave number $k$ belongs to a particle with the speed $\hbar k/m$. The parts of the packet with larger $k$ run ahead, and those with smaller $k$ fall behind. Nothing changes the amplitudes $\phi(k)$, because a free particle keeps its momentum, so $\Delta p_x$ stays the same. The spread of positions grows. This growth is the **spreading of a wave packet**.

For the Gaussian packet the integral @eq:wpk-packet-t can be done exactly, because $\omega(k) = \hbar k^2/2m$ has no terms beyond $k^2$. The result is the theorem below.

::: theorem thm:wpk-spreading (The width of a free Gaussian packet) {lean="none: a target for the free particle of Physlib when it exists; the algebra matches eq:dsp-packet-width of M2"}
A free particle of mass $m$, slow compared with light, starts at $t = 0$ in the Gaussian packet @eq:wpk-gauss-x. Its starting width is $\sigma_0$ and its mean wave number is $k_0$. At the time $t$ its density $|\psi|^2$ is a Gaussian centred on $x = \hbar k_0t/m$ with the standard deviation
$$
\sigma(t) = \sigma_0\sqrt{1 + \left(\frac{t}{\tau}\right)^2}, \qquad \tau = \frac{2m\sigma_0^2}{\hbar}.
$$ {#eq:wpk-spreading}
The density $|\phi|^2$ does not change, and $\Delta k = 1/(2\sigma_0)$ at all times.
:::

M2 found the same law for any packet whose $\omega(k)$ bends (@eq:dsp-packet-width). Its width $w$ is the half width of the envelope at $1/e$ of its height. In the language of this chapter that is $2\sigma$. With $w_0 = 2\sigma_0$ and $\omega'' = \hbar/m$, its time $t_\mathrm{s} = w_0^2/(2\omega'')$ is the $\tau$ of @eq:wpk-spreading. For a matter wave the result is exact, not only a first correction.

The packet in @fig:wpk-spreading starts at rest, with $k_0 = 0$. It stays centred and widens. By $t = 3\tau$ it is $\sqrt{10} = 3.16$ times wider and lower by the same factor, since its area stays 1.

::: figure fig:wpk-spreading {fig=q1-12-spreading width=1 interactive=wpk-spread alt="A graph of the probability density against the position in units of the starting width, from minus 10 to 10. Five bell-shaped curves are centred at 0: a tall narrow one labelled 0, then lower and wider ones labelled tau, 2 tau, 3 tau and 4 tau. The last is low and wide, reaching past 8 on each side."}
A free Gaussian packet that starts at rest with the width $\sigma_0$, drawn at the times 0, $\tau$, $2\tau$, $3\tau$ and $4\tau$, with $\tau = 2m\sigma_0^2/\hbar$. The width grows as $\sigma_0\sqrt{1 + (t/\tau)^2}$, and the height falls in the same ratio, so the area under each curve is 1.
:::

At late times, $t \gg \tau$, @eq:wpk-spreading becomes
$$
\sigma(t) \approx \frac{\hbar t}{2m\sigma_0} = \frac{\Delta p_x}{m}\,t.
$$ {#eq:wpk-late}
This is the spread of speeds times the time, like a crowd of runners who start together at slightly different speeds. A narrow start means a wide spread of speeds, so a narrower packet spreads faster. Squeeze $\sigma_0$ ten times, and the late width grows ten times faster.

At $t = 0$ the Gaussian has the least product, $\Delta x\,\Delta p_x = \hbar/2$. Later the product is $(\hbar/2)\sqrt{1 + (t/\tau)^2}$, larger than the bound. The spread of momenta is the same. But the packet now has its fast parts in front and its slow parts behind, so the position and the momentum are linked. Reverse such a packet in time and it narrows, down to its least width, and then spreads again.

## The time to double

The packet is twice as wide as at the start when $1 + (t/\tau)^2 = 4$, so the time to double is
$$
t_2 = \sqrt{3}\,\tau = \frac{2\sqrt{3}\,m\sigma_0^2}{\hbar}.
$$ {#eq:wpk-doubling}
It grows as the mass and as the square of the starting width. An object that is a thousand times heavier, in a packet a thousand times wider, takes $10^9$ times longer to double.

::: example ex:wpk-doubling (An electron and a grain of dust)
Find the time to double for two packets. (a) An electron starts with $\sigma_0 = \qty{0.10}{nm}$. (b) A grain of dust of mass $\qty{1.0e-15}{kg}$ starts with $\sigma_0 = \qty{1.0}{\micro m}$. A grain $\qty{1}{\micro m}$ across, with the density $\qty{2000}{kg/m^3}$ of rock, has about this mass.

(a) For the electron,
$$
\tau = \frac{2 \times \qty{9.109e-31}{kg} \times (\qty{1.0e-10}{m})^2}{\qty{1.0546e-34}{J.s}} = \qty{1.73e-16}{s},
$$
so $t_2 = \sqrt{3}\,\tau = \qty{3.0e-16}{s}$, a third of a femtosecond. An electron set free in a region the size of an atom spreads over twice that size while light travels $\qty{90}{nm}$.

(b) For the grain, $\tau = 2 \times \qty{1.0e-15}{kg} \times (\qty{1.0e-6}{m})^2/\hbar = \qty{1.90e7}{s}$, and $t_2 = \qty{3.28e7}{s}$, about one year. The mass is $1.1 \times 10^{15}$ times larger and $\sigma_0^2$ is $10^8$ times larger, so the time is longer by about $10^{23}$.
:::

A year is short enough to ask why nobody sees grains of dust smear out. A grain in air is hit by about $10^{16}$ molecules of air each second. Each hit tells the surroundings where the grain is, and the packet never has time to spread. In a perfect vacuum the grain would still carry heat. At room temperature its speed along one axis spreads by $\sqrt{k_\mathrm{B}T/m} = \qty{2.0}{mm/s}$ from the motion of heat. That is about $4 \times 10^{10}$ times the quantum spread $\hbar/(2m\sigma_0) = \qty{5.3e-14}{m/s}$. @fig:wpk-sigma-time puts the electron and the grain on one pair of logarithmic axes.

::: figure fig:wpk-sigma-time {fig=q1-12-sigma-time width=1 alt="A graph on logarithmic axes of the width of a packet in metres, from 10 to the minus 12 to 10 to the minus 2, against the time in seconds, from 10 to the minus 18 to 10 to the 10. Two curves. The electron curve is flat at 10 to the minus 10 until about 10 to the minus 16 seconds and then rises as a straight line of slope 1, leaving the top of the graph near 10 to the minus 8 seconds. The dust curve is flat at 10 to the minus 6 until about 10 to the 7 seconds and then rises in the same way. A dot on each curve marks the time to double."}
The width $\sigma(t)$ of @eq:wpk-spreading for an electron with $\sigma_0 = \qty{0.1}{nm}$ and for a grain of $\qty{1e-15}{kg}$ with $\sigma_0 = \qty{1}{\micro m}$, on logarithmic axes. Each curve is flat until about its time $\tau$ and then grows in proportion to $t$, @eq:wpk-late. The dots mark the times to double, $\qty{3.0e-16}{s}$ and $\qty{3.3e7}{s}$.
:::

## Packets that keep their shape

Light in empty space has $\omega = ck$ and $\omega'' = 0$. All its plane waves move at $c$, and a pulse of light keeps its shape for ever (@sec:dsp-no-spreading). A short pulse of light in glass does spread, because in glass $\omega(k)$ bends. Pulses in optical fibres spread for this reason, and engineers undo it with a length of fibre that bends $\omega(k)$ the other way. The spreading of an electron packet has the same cause, the curve $\omega = \hbar k^2/2m$. For a free particle with mass it cannot be switched off.

Sideways, the spreading of a packet is the diffraction of Chapter 11. A packet that leaves a narrow slit spreads across the screen, as @sec:wpk-heisenberg found. Along the path, the spreading only makes the time of arrival less sure. Each packet still holds one electron, which is found at one place.

::: check chk:wpk-spreading
1. Find $\tau$ for an electron packet with $\sigma_0 = \qty{1.0}{nm}$.
2. The starting width of a packet is doubled. By what factor does its time to double change?
3. A free packet spreads in $x$. Why does its spread of momentum stay the same?
:::
