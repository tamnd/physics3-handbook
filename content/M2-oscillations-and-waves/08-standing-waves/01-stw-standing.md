---
title: Standing waves
---

Tie one end of a long rope to a door handle and shake the other end up and down at a steady rate. The waves run to the door, reflect, and come back. Soon the rope no longer shows waves that move. It swings in loops that stay in place. Some points of the rope hardly move at all, and the points half way between them swing up and down as far as the rope allows. It is natural to think that the waves have stopped. They have not: two waves still run along the rope, in opposite directions, and the pattern that you see is their sum.

## Two waves in opposite directions {#sec:stw-two-waves}

Take a string with the wave speed $v$, as in Chapter 6, and send two harmonic waves along it with the same amplitude $A$, the same angular frequency $\omega$ and the same wave number $k = \omega/v$. One moves toward $+x$ and the other toward $-x$:
$$ y_1 = A\cos(\omega t - kx), \qquad y_2 = A\cos(\omega t + kx). $$
The wave equation is linear, so the sum of two solutions is a solution. The formula $\cos a + \cos b = 2\cos\tfrac{a + b}{2}\cos\tfrac{a - b}{2}$, with $a = \omega t - kx$ and $b = \omega t + kx$, gives
$$ y = y_1 + y_2 = 2A\cos(kx)\cos(\omega t) . $$ {#eq:stw-standing}
The sum is a product of a function of $x$ only and a function of $t$ only. Each point of the string moves as a simple harmonic oscillator with the angular frequency $\omega$, as in Chapter 1, and its amplitude $2A\lvert\cos kx\rvert$ depends on where the point is. All points between two zeros of $\cos kx$ move in step: they reach their highest points at the same time. Points in the next loop move in step with each other and opposite to the first loop. Nothing moves along the string. A wave of this kind is a **standing wave**. @fig:stw-two-waves shows how it grows out of the two travelling waves.

::: figure fig:stw-two-waves {fig=m2-08-two-waves width=1 interactive=stw-two-waves}
Two harmonic waves of the same amplitude and frequency, one moving to the right (accent) and one moving to the left (grey dashed), and their sum (ink). The five rows are an eighth of a period apart. Follow one crest of each wave from row to row, then look at the points where the sum stays at zero.
:::

The points where $\cos kx = 0$ never move. They are the **nodes** of the standing wave, at
$$ x = \frac{\lambda}{4}, \ \frac{3\lambda}{4}, \ \frac{5\lambda}{4}, \ \dots $$
where $\lambda = 2\pi/k$ is the wavelength. The points where $\lvert\cos kx\rvert = 1$ swing with the largest amplitude, $2A$. They are the **antinodes**, at $x = 0, \lambda/2, \lambda, \dots$. @fig:stw-nodes marks both. Two neighbouring nodes are half a wavelength apart, and each antinode lies half way between two nodes, a quarter wavelength from each. This is the fact that the labs use: measure the distance between two nodes, and you have half the wavelength of the travelling waves that make the pattern.

::: figure fig:stw-nodes {fig=m2-08-nodes width=1}
A standing wave $y = 2A\cos(kx)\cos(\omega t)$ at nine times in one half period, with its nodes (open circles) and antinodes (filled circles). The dashed curves are the envelope $\pm 2A\cos kx$. Compare the distance from a node to the next node with the distance from a node to the next antinode.
:::

Compare this with one travelling wave. In $y_1$ every point of the string swings with the same amplitude $A$, and the crests move. Each point reaches its highest position a little later than the point before it, because the phase $\omega t - kx$ depends on $x$. In a standing wave the phase is $\omega t$ for every point in a loop, and only the amplitude depends on $x$. Two snapshots of a travelling wave differ by a shift. Two snapshots of a standing wave differ by a factor.

::: example ex:stw-node-spacing (The loops on a rope)
A rope carries waves at $v = \qty{24}{m/s}$. A standing wave on it has nodes \qty{30}{cm} apart. Estimate first: the wavelength is twice the distance between nodes, about \qty{0.6}{m}, and a wave of speed about \qty{25}{m/s} repeats about 40 times per second. In detail,
$$ \lambda = 2(\qty{0.30}{m}) = \qty{0.60}{m}, \qquad f = \frac{v}{\lambda} = \qty{40}{Hz} . $$
The units check: $(\mathrm{m/s})/\mathrm{m} = \mathrm{1/s}$. Each antinode swings up and down 40 times per second, and two neighbouring loops are always on opposite sides of the line of rest.
:::

## A fixed end {#sec:stw-fixed-end}

The rope on the door handle makes its standing wave by itself, with one source. Chapter 7 found that a wave on a string reflects at a fixed end, upside down and with the same amplitude. So the incident wave and the reflected wave are two waves of the same amplitude that move in opposite directions, which is the situation of @eq:stw-standing. Put the fixed end at $x = 0$, and let the incident wave $A\cos(\omega t + kx)$ come in from the right. The end does not move, so the reflected wave must cancel the incident wave at $x = 0$ at every time. It is $-A\cos(\omega t - kx)$, and the sum is
$$ y = A\cos(\omega t + kx) - A\cos(\omega t - kx) = -2A\sin(kx)\sin(\omega t) . $$ {#eq:stw-standing-fixed}
This is again a standing wave, now with a node at the [fixed end]{.idx key="string!fixed end"}, at $x = 0$, and further nodes at $x = \lambda/2, \lambda, \dots$. @fig:stw-fixed-end shows the two waves and their sum. A [free end]{.idx key="string!free end"}, such as a light ring that slides on a smooth pole, reflects a wave the right way up, and then @eq:stw-standing applies with an antinode at the end.

::: figure fig:stw-fixed-end {fig=m2-08-fixed-end width=0.9}
A wave (accent) comes in from the right toward a string tied to a wall at $x = 0$, and its reflection (grey dashed) moves away from the wall, upside down. Their sum (ink) is zero at the wall at every time. Look at where the other zeros of the sum are.
:::

The end does not have to reflect all of the wave. When it takes up part of the energy, the [reflected wave]{.idx key="wave!reflected"} is smaller than the incident wave. Then the sum is a standing wave plus a small travelling wave, and the points of smallest motion still move a little. The [ratio of the largest to the smallest amplitude]{.idx key="standing wave ratio"} along the string measures how much of the wave the end reflects. Engineers use this ratio to test a cable or a horn.

## The energy of a standing wave {#sec:stw-energy}

A travelling wave carries energy along the string. A standing wave is the sum of two travelling waves that carry the same power in opposite directions, so we expect no net flow of energy. The energy is still there, and it moves to and fro inside each loop. To see how, use the energies per length of Chapter 7: the kinetic energy per length $u_K = \tfrac12\mu(\partial y/\partial t)^2$ and the potential energy per length $u_U = \tfrac12 F_\mathrm{T}(\partial y/\partial x)^2$. The second is the work done to stretch the string as it tilts.

::: derivation der:stw-energy-loop (The energy stays in each quarter wavelength)
Take the standing wave $y = 2A\sin(kx)\sin(\omega t)$ of @eq:stw-standing-fixed without its sign. Its derivatives are
$$ \frac{\partial y}{\partial t} = 2A\omega\sin(kx)\cos(\omega t), \qquad \frac{\partial y}{\partial x} = 2Ak\cos(kx)\sin(\omega t) . $$
With $F_\mathrm{T}k^2 = \mu v^2 k^2 = \mu\omega^2$, the two energies per length are
$$ u_K = 2\mu\omega^2A^2\sin^2(kx)\cos^2(\omega t), \qquad u_U = 2\mu\omega^2A^2\cos^2(kx)\sin^2(\omega t) . $$ {#eq:stw-energy-density}
Add them over a quarter wavelength, from the node at $x = 0$ to the antinode at $x = \lambda/4$. Over this interval the mean of $\sin^2 kx$ and the mean of $\cos^2 kx$ are both $\tfrac12$, so each integral of a square is $\lambda/8$:
$$ \int_0^{\lambda/4} (u_K + u_U)\,\mathrm{d}x = 2\mu\omega^2A^2\left(\frac{\lambda}{8}\cos^2\omega t + \frac{\lambda}{8}\sin^2\omega t\right) = \frac{\mu\omega^2A^2\lambda}{4} . $$
The time has dropped out. The energy between a node and the next antinode is constant, so no energy crosses a node or an antinode.
:::

@fig:stw-standing-energy shows what happens inside the quarter wavelength. When the string passes through its line of rest, $\sin\omega t = 0$ and all the energy is kinetic. It sits at the antinodes, where the string moves fastest. A quarter period later the string is at rest in its most bent shape, and all the energy is potential. It sits near the nodes, where the string is most tilted. Twice in each period the energy flows from the antinodes to the nodes and back, a quarter wavelength each way. The power that crosses a point, $-F_\mathrm{T}\,(\partial y/\partial x)(\partial y/\partial t)$ by Chapter 7, is zero at a node, because the string does not move there, and zero at an antinode, because the string is flat there. The result of @der:stw-energy-loop also fits the two travelling waves: each carries $\tfrac12\mu\omega^2A^2$ per length, and two of them carry $\mu\omega^2A^2$ per length, or $\mu\omega^2A^2\lambda/4$ per quarter wavelength.

::: figure fig:stw-standing-energy {fig=m2-08-standing-energy width=1}
The kinetic energy per length (accent) and the potential energy per length (grey) along one wavelength of a standing wave. In (a) the string passes through its line of rest, in (b) it is an eighth of a period later, and in (c) it is a quarter of a period later, at rest. The curve of the string is drawn above each plot. Watch the energy move from the antinodes (filled circles) to the nodes (open circles).
:::

::: check chk:stw-standing
1. Two waves with the amplitude \qty{0.50}{cm} and the wavelength \qty{40}{cm} move in opposite directions on a string. How far apart are the nodes, and how large is the amplitude at an antinode?
2. At which times in a period is the string of @eq:stw-standing straight? Where is its energy then?
3. Find the amplitude of the point that lies an eighth of a wavelength from a node, as a fraction of the amplitude at an antinode.
:::
