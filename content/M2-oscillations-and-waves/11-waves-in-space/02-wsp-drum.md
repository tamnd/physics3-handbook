---
title: The drum
---

Tap a drum at its centre, and then tap it near the rim. The two taps sound different, though the drum is the same: each place wakes its own mixture of modes. Most drums are round. A circular membrane has the same wave equation as a rectangle, @eq:wsp-membrane. But the edge that holds it is a circle, and that changes the modes. Their nodal lines become circles and diameters, and their frequencies come from the zeros of new functions, the [Bessel functions]{.idx key="Bessel function"}. This section finds them and explains why they do not form a harmonic series. It also shows how the makers of the [tabla]{.idx} and the [timpani]{.idx} move them toward one.

## The circular membrane {#sec:wsp-circle}

Stretch a membrane over a round frame of radius $R$ and fix it at the rim. Describe a point of the membrane by its distance $r$ from the centre and its angle $\theta$ from a fixed diameter. The rim is the circle $r = R$, and there $z = 0$. In these coordinates the Laplacian of @eq:wsp-membrane becomes
$$ \nabla^2 z = \frac{\partial^2 z}{\partial r^2} + \frac{1}{r}\frac{\partial z}{\partial r} + \frac{1}{r^2}\frac{\partial^2 z}{\partial \theta^2}. $$ {#eq:wsp-polar-laplacian}
The chain rule turns the derivatives in $x$ and $y$ into derivatives in $r$ and $\theta$ (math3:N2), in the same way as Section 11.3 does in three dimensions for a spherical wave. The middle term is new. It appears because a circle of radius $r$ gets longer as $r$ grows.

Separate the variables again, now as $z = F(r)\cos(m\theta)\cos\omega t$. A turn by $2\pi$ brings a point back to itself, so $\cos m\theta$ must repeat after $2\pi$, and $m$ must be a whole number: $m = 0, 1, 2, \dots$. Put this $z$ into @eq:wsp-membrane with @eq:wsp-polar-laplacian. The angle part gives $-m^2/r^2$, and the time part gives $-\omega^2/v^2$. With $k = \omega/v$, the radial part must obey
$$ F'' + \frac{1}{r}F' + \left(k^2 - \frac{m^2}{r^2}\right)F = 0. $$ {#eq:wsp-bessel}
This is Bessel's equation. For each $m$ it has one solution that stays finite at the centre, the Bessel function $J_m(kr)$. The other solution grows without limit at $r = 0$, where the membrane is whole, so we drop it. You do not need a formula for $J_m$. Treat it as you treat the sine: a function that a table or a calculator gives. @fig:wsp-bessel shows the first three. They look like cosines whose height slowly falls as $1/\sqrt{x}$, and each crosses zero again and again.

::: figure fig:wsp-bessel {fig=m2-11-bessel width=0.9}
The Bessel functions $J_0$, $J_1$ and $J_2$, with their zeros marked: $j_{mn}$ is the $n$th zero of $J_m$, not counting $x = 0$. Look at the gaps between the zeros of one function. They are not equal at first, and they approach $\pi$ only for large $x$.
:::

The rim is fixed, so $J_m(kR) = 0$. Call $j_{mn}$ the $n$th positive zero of $J_m$. Then $kR = j_{mn}$, and since $\omega = vk$,
$$ \omega_{mn} = \frac{j_{mn}\,v}{R}, \qquad f_{mn} = \frac{j_{mn}\,v}{2\pi R}, \qquad v = \sqrt{\frac{S}{\sigma}}. $$ {#eq:wsp-drum-frequencies}
The modes of the circular membrane are $z_{mn} = A\,J_m(j_{mn}r/R)\cos(m\theta)\cos\omega_{mn}t$. Here is the table of the zeros that this chapter uses. The values come from the Bessel functions of @fig:wsp-bessel, and a table of mathematical functions gives them to many more digits [@olver2026]. [Lord Rayleigh]{.idx key="Rayleigh, Lord"} worked out these modes of the drum, and of the rectangle of Section 11.1, in his book on sound of 1877 [@rayleigh1877, Chapter IX].

| Mode $(m, n)$ | (0, 1) | (1, 1) | (2, 1) | (0, 2) | (3, 1) | (1, 2) |
| --- | --- | --- | --- | --- | --- | --- |
| $j_{mn}$ | 2.405 | 3.832 | 5.136 | 5.520 | 6.380 | 7.016 |
| $f_{mn}/f_{01}$ | 1.000 | 1.593 | 2.136 | 2.295 | 2.653 | 2.917 |

## Nodal circles and nodal diameters {#sec:wsp-nodal-circles}

The nodal lines of a circular mode are of two kinds. The factor $\cos m\theta$ is zero on $m$ diameters, the nodal diameters, which are spaced evenly round the circle. The factor $J_m(j_{mn}r/R)$ is zero where $j_{mn}r/R$ is one of the zeros $j_{m1}, j_{m2}, \dots, j_{mn}$. These are $n$ circles, the nodal circles, and the last of them is the rim itself. In this chapter the mode $(m, n)$ has $m$ nodal diameters and $n$ nodal circles, the rim counted. So the lowest mode (0, 1) has no nodal line inside the rim, and the whole head moves up and down together. Some books do not count the rim. Then they call the same mode (0, 0), so check the rule before you compare tables.

@fig:wsp-drum-modes shows the six lowest modes. The inner nodal circle of the mode (0, 2) has the radius $(j_{01}/j_{02})R = 0.436R$. Inside it the head moves one way, and in the ring outside it the head moves the other way.

::: figure fig:wsp-drum-modes {fig=m2-11-drum-modes width=1}
The six lowest modes of a circular membrane with a fixed rim, seen from above, in order of frequency. The mode $(m, n)$ has $m$ nodal diameters and $n$ nodal circles, the rim counted; the dashed lines are the nodal lines inside the rim. Red parts move up while grey parts move down. Above each disc is its frequency as a multiple of the lowest one.
:::

Each mode with $m \ge 1$ is degenerate, as the modes (2, 1) and (1, 2) of the square were. The shape with $\sin m\theta$ in place of $\cos m\theta$ has the same frequency. It is the same pattern, turned by half the angle between neighbouring diameters. Any mixture of the two is the same pattern turned by some angle. So a perfect drum head has no preferred direction for its nodal diameters: the place where the stick strikes decides where they lie.

::: example ex:wsp-drum-lowest (The lowest mode of a drum)
A drum head of diameter $\qty{0.30}{m}$ is pulled to $S = \qty{2000}{N/m}$. Find the frequency of its lowest mode.

*Data.* We assume a head of Mylar plastic $\qty{0.25}{mm}$ thick, with the density $\qty{1390}{kg/m^3}$. Its mass per area is the density times the thickness, $\qty{0.35}{kg/m^2}$ to two digits. So we use $\sigma = \qty{0.35}{kg/m^2}$ and $R = \qty{0.15}{m}$. The air near the head is left out.

*Solution.* The wave speed is
$$ v = \sqrt{S/\sigma} = \qty{75.6}{m/s}. $$
The lowest mode is (0, 1), with $j_{01} = 2.405$. By @eq:wsp-drum-frequencies,
$$ f_{01} = \frac{j_{01}\,v}{2\pi R} = \qty{193}{Hz}. $$

*Check.* The wave must fit in the head: a quarter of a wavelength is about the radius, so $\lambda \approx 4R = \qty{0.6}{m}$ and $f \approx v/(4R) = \qty{126}{Hz}$. The exact result is larger by $j_{01}\cdot 4/(2\pi) = 1.53$, because the head is held all round its rim, while a string of length $2R$ is held only at its two ends. The result is near the note G3 at $\qty{196}{Hz}$. A real drum sounds lower, because the air that moves with the head adds to its mass (see the timpani below).
:::

## Why a drum has no harmonics {#sec:wsp-no-harmonics}

Strike the drum of @ex:wsp-drum-lowest. It does not sound only its lowest mode. The blow excites many modes at once, and the ear hears the sum.

::: example ex:wsp-drum-ratio (The first overtone of a drum)
Find the ratio of the frequency of the second mode of a drum head to that of the first, and compare it with a string.

*Solution.* The two lowest modes are (0, 1) and (1, 1). By @eq:wsp-drum-frequencies their ratio is the ratio of the zeros, $j_{01} = 2.405$ and $j_{11} = 3.832$:
$$ \frac{f_{11}}{f_{01}} = \frac{j_{11}}{j_{01}} = 1.593. $$
For a string the ratio is exactly 2. For the drum of @ex:wsp-drum-lowest the second mode is at $1.593 \times \qty{193}{Hz} = \qty{307}{Hz}$, not at $\qty{386}{Hz}$.

*Check.* The answer does not depend on $S$, $\sigma$ or $R$: every drum head with a fixed rim and an even tension has the same ratio. In music 1.593 lies close to the interval of a minor sixth, $2^{8/12} = 1.587$, not to the octave.
:::

So the drum of @fig:wsp-predict-overtones has its next mode at $\qty{159}{Hz}$, below $\qty{200}{Hz}$. @fig:wsp-drum-vs-string compares the drum with a string. A string fixed at both ends has $\sin kx = 0$ at its ends, and the zeros of the sine are evenly spaced: $k L = \pi, 2\pi, 3\pi, \dots$. So its frequencies are whole multiples of the lowest one. The drum differs in two ways. First, the zeros of one Bessel function are not evenly spaced at the start: $j_{02}/j_{01} = 2.295$, not 2. Second, and more important, the modes with different $m$ come from different functions, and their zeros fall in between one another. Above about three times the lowest frequency the modes crowd together, and no common fundamental fits them.

::: figure fig:wsp-drum-vs-string {fig=m2-11-drum-vs-string width=1}
The frequencies of the modes as multiples of the lowest one, for a string (top) and for an ideal round drum head (bottom). The numbers over the drum lines are $m$ and $n$. Look at the dotted lines of the whole numbers: the string lines sit on them, and after the first one the drum lines do not.
:::

A sound whose frequencies are whole multiples of one frequency has a clear pitch, and the ear hears that frequency even when it is weak. The modes of a drum head do not have this pattern, so a plain drum gives a sound with no clear pitch. The sound also dies fast. A drum head is light and wide, so it pushes on much air, gives its energy to the sound quickly, and stops after a fraction of a second.

## The tabla and the timpani {#sec:wsp-tabla-timpani}

Musicians in India found a way round this long ago. The right-hand drum of the tabla and the mridanga carries a round black patch at the centre of its head. The patch is a paste of fine iron oxide with charcoal, starch and gum, put on in many thin layers, thickest at the centre. In 1934 [C. V. Raman]{.idx key="Raman, C. V."} measured the modes of such heads [@raman1934]. The patch adds mass near the centre, and so it lowers most the modes that move the centre much. In a well made head the nine lowest modes join into five tones at 1, 2, 3, 4 and 5 times the lowest one. The mode (1, 1) moves to twice the lowest, and (2, 1) and (0, 2) move together to three times. The modes (3, 1) and (1, 2) move to four times, and (4, 1), (2, 2) and (0, 3) to five times. @fig:wsp-tabla-timpani (a) shows the moves. These are harmonics, and the tabla has a clear, singing pitch.

::: figure fig:wsp-tabla-timpani {fig=m2-11-tabla-timpani width=1}
Two ways to give a drum a pitch. (a) The nine lowest modes of a uniform head (top) and of the loaded head of a tabla, as Raman measured it (bottom). The lines join each mode to its place in the loaded head. (b) The modes $(m, 1)$ of an ideal membrane (top) and the measured modes of a kettledrum (bottom), as multiples of the mode (1, 1). Look at the dotted lines: the loaded head and the kettledrum put their modes close to them.
:::

The timpani of an orchestra use another route. The head is stretched over a large kettle of copper or fibreglass, and the player tunes $S$ with a pedal. Here it is the air that moves the modes. The air outside moves with the head and adds the most mass to the low modes, so it lowers them the most. The air in the kettle pushes back mainly on the modes that change its volume, the symmetric modes $(0, n)$. The measured modes (1, 1), (2, 1), (3, 1) and (4, 1) of a kettledrum have the ratios 1, 1.50, 1.98 and 2.44 [@fletcher1998]. For an ideal membrane they would be 1, 1.340, 1.665 and 1.980. The measured ratios are close to $2 : 3 : 4 : 5$, which are harmonics of a frequency at half that of the mode (1, 1). The ear hears a clear note, near the frequency of the mode (1, 1). The symmetric modes $(0, n)$ would spoil it. The player strikes the head about a quarter of the way from the rim to the centre. There the symmetric modes move less than the modes $(m, 1)$, so the blow excites them less. They also give their energy to the air fast and die away first.

::: check chk:wsp-drum
1. How many nodal diameters and how many nodal circles inside the rim does the mode (2, 3) have?
2. The lowest mode of a drum is at $\qty{120}{Hz}$. At what frequency is its mode (2, 1)?
3. A drum maker doubles the radius of a head and keeps $S$ and $\sigma$. What happens to every frequency?
4. A drummer strikes a head exactly at its centre. Which modes does the blow not excite at all, and why?
:::
