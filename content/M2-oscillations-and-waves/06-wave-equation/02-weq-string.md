---
title: The wave equation of a string
---

Tap a clothesline near one post, and a bump runs along it. Pull the line tighter, and the bump runs faster. Put a heavy rope in its place, with the same pull, and the bump is slower. In this section we find out why. @sec:weq-continuum got the wave equation as the limit of a chain. Here we derive it again, straight from Newton's second law for a small piece of a string. The derivation shows which conditions the equation needs. It also gives the wave speed in terms of two numbers that we can measure: the tension and the mass per length. At the end we treat waves in which the medium moves along the direction of the wave.

## A small piece of string

We take an [ideal string]{.idx key="string!ideal"}, under five conditions. It bends freely, with no stiffness of its own. Its mass per length $\mu$ is the same everywhere. Its tension $F_\mathrm{T}$ is the same at each point and does not change as the string moves. Its slopes stay small. And we leave out gravity and the air. The ideal rope of M1 Chapter 4 (@mod:ideal-rope) has no mass. Here the mass is the point: it is what makes the string take time to move.

::: derivation der:weq-string (The wave equation of a string)
Cut out the piece from $x$ to $x + \mathrm{d}x$ (@fig:weq-string-piece). Its mass is $\mu\,\mathrm{d}x$. The string on the right pulls on its right end with the force $F_\mathrm{T}$ at the angle $\theta_2$ above the horizontal. The string on the left pulls on its left end with $F_\mathrm{T}$, to the left, at the angle $\theta_1$ below the horizontal.

Along $x$ the net force is $F_\mathrm{T}\cos\theta_2 - F_\mathrm{T}\cos\theta_1$. For a small angle $\cos\theta \approx 1 - \theta^2/2$, so this force is of the second order in the slopes, and we drop it. The piece moves only sideways.

Along $y$ the net force is $F_\mathrm{T}\sin\theta_2 - F_\mathrm{T}\sin\theta_1$. For a small angle $\sin\theta \approx \tan\theta$, and $\tan\theta$ is the slope $\partial y/\partial x$ at that end. So the net force is
$$ F_\mathrm{T}\left(\frac{\partial y}{\partial x}\bigg|_{x + \mathrm{d}x} - \frac{\partial y}{\partial x}\bigg|_{x}\right) = F_\mathrm{T}\,\frac{\partial^2 y}{\partial x^2}\,\mathrm{d}x . $$
The acceleration of the piece is $\partial^2 y/\partial t^2$. Newton's second law, mass times acceleration equal to the net force, gives $\mu\,\mathrm{d}x\;\partial^2 y/\partial t^2 = F_\mathrm{T}\,\partial^2 y/\partial x^2\,\mathrm{d}x$. Divide by $\mathrm{d}x$.
:::

::: figure fig:weq-string-piece {fig=m2-06-string-piece width=0.45}
The forces on a short piece of a string, from $x$ to $x + \mathrm{d}x$. The rest of the string pulls on each end with the tension $F_\mathrm{T}$ along the string. The slopes are drawn larger than the text allows, so that the angles can be seen. Compare the vertical parts of the two pulls.
:::

The result is the wave equation of a string,
$$ \mu\,\frac{\partial^2 y}{\partial t^2} = F_\mathrm{T}\,\frac{\partial^2 y}{\partial x^2} . $$ {#eq:weq-string}
It is @eq:weq-wave with
$$ v = \sqrt{\frac{F_\mathrm{T}}{\mu}} . $$ {#eq:weq-speed}
This is the **wave speed** of the string. It agrees with @sec:weq-continuum, where the beaded cord had $\kappa a = F_\mathrm{T}$ and $m/a = \mu$. The units agree too: $\mathrm{N}/(\mathrm{kg/m}) = (\mathrm{kg\,m/s^2})(\mathrm{m/kg}) = \mathrm{m^2/s^2}$. A tighter string carries waves faster, and a heavier string carries them more slowly. The pieces of the string move at right angles to the string, while the shape moves along it. A wave of this kind is a **transverse wave**.

Now go back to the first question of @fig:weq-predict. The speed contains only $F_\mathrm{T}$ and $\mu$. It does not contain the height of the pulse. There is a second way to see this. If $y(x, t)$ solves @eq:weq-string, so does $2y(x, t)$, because both sides double. So a pulse twice as tall moves in the same way, at the same speed. The tall pulse and the low pulse reach the wall together, as long as their slopes stay small.

::: example ex:weq-guitar (The speed on a guitar string)
A plain steel [string of a guitar]{.idx key="guitar!string"} has the diameter $d = \qty{0.30}{mm}$ and the tension $F_\mathrm{T} = \qty{70}{N}$. The density of steel is $\rho = \qty{7.85e3}{kg/m^3}$. Find the speed of waves on the string, and the time that a pulse takes along the vibrating length of \qty{0.65}{m}.

*Solution.* The mass per length is the density times the area of the cross-section:
$$ \mu = \rho\,\frac{\pi d^2}{4} = \qty{7.85e3}{kg/m^3} \times \frac{\pi\,(\qty{0.30e-3}{m})^2}{4} = \qty{5.55e-4}{kg/m} . $$
Then
$$ v = \sqrt{\frac{F_\mathrm{T}}{\mu}} = \sqrt{\frac{\qty{70}{N}}{\qty{5.55e-4}{kg/m}}} = \qty{355}{m/s} . $$
A pulse crosses the vibrating length in $(\qty{0.65}{m})/(\qty{355}{m/s}) = \qty{1.83e-3}{s}$.

*Check.* The speed is about that of sound in air, so a pulse on the string is fast but not beyond our experience. Chapter 8 shows that the string sounds at $v/(2L)$, here $(\qty{355}{m/s})/(\qty{1.30}{m}) = \qty{273}{Hz}$, a note in the middle of the range of a guitar.
:::

@fig:weq-speed-tension shows @eq:weq-speed for three strings. On [logarithmic scales]{.idx key="logarithmic scale"} each one is a straight line with the slope $1/2$, because $v$ is proportional to $F_\mathrm{T}^{1/2}$. The lines are parallel, and their heights differ by the factor $1/\sqrt{\mu}$. To double the speed of a string, you need four times the tension.

::: figure fig:weq-speed-tension {fig=m2-06-speed-tension width=0.75}
The wave speed against the tension for three strings, on logarithmic scales: the steel guitar string of @ex:weq-guitar, the rope of the lab and a heavy rope. The dots mark the two worked examples. See that the three lines are parallel.
:::

::: example ex:weq-rope-tension (How tight for a slow wave?)
A heavy rope has $\mu = \qty{0.20}{kg/m}$. You want pulses on it to move at \qty{10}{m/s}, so that you can follow them by eye. What tension do you need?

*Solution.* Square @eq:weq-speed and solve for the tension: $F_\mathrm{T} = \mu v^2 = \qty{0.20}{kg/m} \times (\qty{10}{m/s})^2 = \qty{20}{N}$.

*Check.* The weight of a bag of \qty{2.0}{kg} is \qty{19.6}{N}, so a bag of water hung on the end of the rope over a smooth rail gives about this tension. The lab of this chapter uses this method.
:::

The derivation left out gravity. A string that hangs between two fixed points sags, and its middle drops by $\mu g L^2/(8F_\mathrm{T})$ for a small [sag]{.idx key="sag of a cord"}. For the guitar string of @ex:weq-guitar this is $\qty{5.55e-4}{kg/m} \times \const{g} \times (\qty{0.65}{m})^2/(8 \times \qty{70}{N}) = \qty{4.1e-6}{m}$. Gravity does not matter there. A rope of \qty{5}{m} and \qty{1.0}{kg} at \qty{80}{N} sags by \qty{7.7}{cm}, which we see. A wave on it still obeys @eq:weq-string as long as the sag is small compared with the length, but a slack rope does not.

## Longitudinal waves

A [long spring]{.idx key="spring!longitudinal waves on"} carries a second kind of wave. Push one end along the spring and let it go back. A region where the coils crowd together runs along the spring, as in @fig:weq-two-kinds (b). Each coil moves along the spring, a little forward and back again. A wave in which the medium moves along the direction of the wave is a **longitudinal wave**. Let $s(x, t)$ be the displacement along the spring of the coil whose place at rest is $x$.

::: figure fig:weq-two-kinds {fig=m2-06-two-kinds width=1}
Two kinds of pulse on a long spring, with one mark for each coil. (a) The coils move at right angles to the spring. (b) The coils move along the spring. Follow the marked coil in each picture, and find where the coils crowd together in (b).
:::

The chain gives its equation at once. Let the spring have the mass $M$, the length $L$, and the spring constant $k_\mathrm{s}$ as a whole. Cut it into $N$ short pieces of length $a = L/N$. Each piece is a bead of mass $m = M/N$ and a link. A piece $N$ times shorter stretches $N$ times less for the same force, so its spring constant is $\kappa = Nk_\mathrm{s}$. The force of a link is $\kappa$ times its change of length, $\kappa(s_{j+1} - s_j)$, so each bead obeys @eq:weq-chain with $s$ in the place of $y$. In the continuum limit $\kappa a = k_\mathrm{s}L$ and $\mu = M/L$, and $s(x, t)$ obeys the wave equation with
$$ v = \sqrt{\frac{\kappa a}{\mu}} = L\sqrt{\frac{k_\mathrm{s}}{M}} . $$ {#eq:weq-spring-speed}

A rod is a spring as well. A piece of a rod of length $a$, with [Young's modulus]{.idx} $Y$ and the area $A_\mathrm{c}$ of its cross-section, has the spring constant $\kappa = YA_\mathrm{c}/a$ and the mass $m = \rho A_\mathrm{c} a$. Then $\kappa a = YA_\mathrm{c}$ and $\mu = \rho A_\mathrm{c}$, and the area drops out:
$$ v = \sqrt{\frac{Y}{\rho}} . $$ {#eq:weq-rod-speed}
For steel, $Y = \qty{200}{GPa}$ and $\rho = \qty{7.85e3}{kg/m^3}$, so $v = \sqrt{(\qty{2.00e11}{Pa})/(\qty{7.85e3}{kg/m^3})} = \qty{5050}{m/s}$, about 15 times the [speed of sound in air]{.idx key="speed of sound!in air"}. Sound in air is a longitudinal wave as well. Chapter 8 measures its speed in a tube, and M6 derives it.

::: example ex:weq-slinky-wave (The two speeds of a long soft spring)
A long soft spring has the mass $M = \qty{0.20}{kg}$ and the spring constant $k_\mathrm{s} = \qty{1.0}{N/m}$. It lies on a smooth floor, stretched to $L = \qty{4.0}{m}$. Its length without a load is small compared with \qty{4.0}{m}. Find the speed of a longitudinal pulse and of a transverse pulse on it.

*Solution.* For the longitudinal pulse, @eq:weq-spring-speed gives
$$ v = L\sqrt{\frac{k_\mathrm{s}}{M}} = \qty{4.0}{m} \times \sqrt{\frac{\qty{1.0}{N/m}}{\qty{0.20}{kg}}} = \qty{8.94}{m/s} . $$
For the transverse pulse we need the tension and $\mu$. The stretch is about $L$, so $F_\mathrm{T} = k_\mathrm{s}L = \qty{4.0}{N}$, and $\mu = M/L = \qty{0.050}{kg/m}$. Then @eq:weq-speed gives $v = \sqrt{(\qty{4.0}{N})/(\qty{0.050}{kg/m})} = \qty{8.94}{m/s}$, the same speed.

*Check.* With $F_\mathrm{T} = k_\mathrm{s}L$ and $\mu = M/L$, the transverse speed $\sqrt{F_\mathrm{T}/\mu}$ is $L\sqrt{k_\mathrm{s}/M}$ in symbols too. So the two speeds agree for every soft spring stretched far beyond its relaxed length. A spring with a relaxed length of \qty{0.10}{m} has $F_\mathrm{T} = k_\mathrm{s}(L - \qty{0.10}{m}) = \qty{3.9}{N}$, and its transverse pulses are 1.3 percent slower. The pulse of @fig:weq-opening moves at this speed, \qty{0.447}{m} in each step of \qty{0.05}{s}.
:::

::: check chk:weq-string
1. You double the tension of a string. By what factor does the wave speed change? By what factor must you change $\mu$ to get the old speed back?
2. A rope of length \qty{5.0}{m} and mass \qty{1.0}{kg} is held at the tension \qty{80}{N}. How long does a pulse take from one end to the other?
3. In @der:weq-string the piece moves only sideways. Which condition of the ideal string makes the horizontal forces cancel?
4. Aluminium has $Y = \qty{70}{GPa}$ and $\rho = \qty{2.70e3}{kg/m^3}$. Is sound in an aluminium rod faster or slower than in steel?
:::
