---
title: "Lab: light in moving water"
---

Light moves through still water at $c/n$, where $n = 1.333$ is the refractive index of water. What if the water flows? The Galilean rule adds the speed of the water in full. In 1818 Augustin Fresnel proposed that a moving body carries light only in part. In 1851 Hippolyte Fizeau put the question to a test with water in tubes [@fizeau1851]. Relativity explains his numbers half a century later, from @eq:lrt-add. This lab reads his numbers.

## The drag from the addition of velocities

Let water flow along the $x$ axis of the laboratory at the speed $w$, and let light travel through it along the flow. In the frame of the water, the water is at rest, and light moves at $c/n$. The laboratory sees that frame move at $w$.

::: derivation der:lrt-drag (The speed of light in moving water)
Put $u' = c/n$ and $v = w$ into @eq:lrt-add:

$$
u = \frac{c/n + w}{1 + w/(nc)} .
$$

The speed $w$ is tiny next to $c$, so $1/(1 + w/(nc))$ is $1 - w/(nc)$ to first order in $w/c$. Multiply out and keep the terms of the first order:

$$
u = \left(\frac{c}{n} + w\right)\left(1 - \frac{w}{nc}\right) = \frac{c}{n} + w - \frac{w}{n^2} - \frac{w^2}{nc} .
$$

The last term is of the second order, and we drop it. What remains is

$$
u = \frac{c}{n} + \left(1 - \frac{1}{n^2}\right) w .
$$ {#eq:lrt-drag}
:::

The light gains only the fraction $f = 1 - 1/n^2$ of the speed of the water. This partial gain is called **Fresnel drag**, and $f$ is the drag coefficient of Fresnel. For water $f = 1 - 1/1.333^2 = 0.437$. In a vacuum $n = 1$ and $f = 0$, and light keeps the speed $c$, as it must. In a medium with a large $n$ the light would crawl, and $f$ would near 1, the full Galilean drag.

Fresnel found the same factor in 1818 from a picture of an ether that the moving body carries in part. Relativity needs no ether. The factor comes from the rule for adding velocities, which knows nothing of water.

::: example ex:lrt-drag-water (Light in water at \qty{7}{m/s})
*Problem.* Water flows at \qty{7.059}{m/s}, the fastest speed in Fizeau's test. How much faster does light move along the flow than in still water?

*Solution.* In still water light moves at $c/n = 2.998 \times 10^8/1.333 = \qty{2.249e8}{m/s}$. By @eq:lrt-drag the flow adds $f w = 0.437 \times 7.059 = \qty{3.09}{m/s}$.

*Check.* The gain is about 1 part in $10^8$ of the speed of light in water. The term of the second order, $f w^2/(nc)$, is about \qty{5e-8}{m/s}, far too small to matter.
:::

## Fizeau's apparatus

A gain of \qty{3}{m/s} in \qty{2.25e8}{m/s} cannot be timed with a clock. Fizeau compared two beams of light with interference, as Michelson and Morley did later with the ether wind (@sec:gal-michelson-morley). @fig:lrt-fizeau-setup shows the plan.

A lens made sunlight into a parallel beam, and two slits cut two beams from it. Each beam ran along one of two glass tubes, \qty{1.487}{m} long and \qty{5.3}{mm} wide inside. Water flowed through the two tubes in opposite directions. At the far end a lens brought both beams to a mirror at its focus. The mirror sent each beam back through the other tube. So one beam travelled with the flow in both tubes, and the other travelled against the flow in both. The beams met again at the start and made a pattern of fringes, which Fizeau watched through an eyepiece with a scale.

Compressed air pushed the water from glass tanks, at a pressure of up to two atmospheres. Fizeau found its speed from the volume that flowed in one second, divided by the cross section of a tube. He saw the fringes move at \qty{2}{m/s} and measured the shift well at 4 to \qty{7}{m/s} [@fizeau1851].

::: figure fig:lrt-fizeau-setup {fig=r1-04-fizeau-setup width=1}
The plan of Fizeau's apparatus of 1851. Light from a slit splits into two beams that run along two tubes of water, \qty{1.487}{m} long. A lens and a mirror send each beam back through the other tube. The beam drawn solid moves with the flow in both tubes, and the beam drawn dashed moves against it. The two beams meet in the eyepiece.
:::

::: derivation der:lrt-fizeau-shift (The shift of the fringes)
Let each tube have the length $L$. The beam with the flow covers $2L$ in water at the speed $c/n + fw$, and the beam against the flow covers $2L$ at $c/n - fw$. The difference of their times is

$$
\Delta t = \frac{2L}{c/n - fw} - \frac{2L}{c/n + fw} = \frac{4Lfw}{c^2/n^2 - f^2w^2} .
$$

The term $f^2w^2$ is smaller than $c^2/n^2$ by a factor of about $10^{-16}$, so $\Delta t = 4Ln^2fw/c^2$. Light of the wavelength $\lambda$ in air makes $c/\lambda$ waves each second. A delay $\Delta t$ moves the fringes by $c\,\Delta t/\lambda$ fringes from where they sit when the water is still. Fizeau reversed the flow, which swaps the roles of the beams and moves the fringes the other way. The shift between the two directions of the flow is twice as large:

$$
\Delta N = \frac{8Ln^2fw}{\lambda c} .
$$ {#eq:lrt-fizeau-shift}
:::

Fizeau called the shift from still water the simple shift, and the shift between the two directions the double shift.

## The prediction

The value of $f$ decides the double shift. Fizeau worked out three cases for his tubes and his fastest flow [@fizeau1851]. If the ether stands still and water does not carry light at all, then $f = 0$ and the fringes do not move. If the water carries light in full, then $f = 1$ and the double shift is 0.92 fringe. With Fresnel's factor it is 0.40 fringe. Relativity gives the factor of Fresnel, by @eq:lrt-drag.

The paper gives no wavelength. With $\lambda = \qty{530}{nm}$, a green in the middle of sunlight and our own choice, @eq:lrt-fizeau-shift gives

$$
\Delta N = \frac{8 \times 1.487 \times 1.7769 \times 0.4372 \times 7.059}{530 \times 10^{-9} \times 2.998 \times 10^8} = 0.4106
$$

for the factor of Fresnel, and $0.4106/0.4372 = 0.939$ for the full drag. These are near Fizeau's 0.40 and 0.92. The ratio of the two does not depend on $\lambda$: it is $f$ itself, 0.437 by our numbers and $0.40/0.92 = 0.435$ by his.

::: lab lab:lrt-fizeau (Fizeau's numbers) {kind=data data=fizeau-1851}
*Data.* The data set `fizeau-1851` holds the numbers of Fizeau's paper in the Comptes rendus of 1851 [@fizeau1851]. The tubes were \qty{1.487}{m} long and \qty{5.3}{mm} wide inside, and the water flowed at \qty{7.059}{m/s}. The mean of nineteen observations gave a simple shift of 0.23 fringe, so a double shift of 0.46 fringe. The paper also gives the three predictions of the last part, and the result of a test with air at \qty{25}{m/s}. The data set also holds the repetition of Michelson and Morley of 1886 [@michelson1886].

*Steps.*

1. Write down the observed double shift, $2 \times 0.23 = 0.46$ fringe.
2. Take Fizeau's double shift for the full drag, 0.92 fringe. It holds the length, the speed, the index and the wavelength of his test, so no other number is needed.
3. By @eq:lrt-fizeau-shift the shift is proportional to $f$. So the ratio $0.46/0.92$ is the value of $f$ that the test gives.
4. Find $1 - 1/n^2$ for $n = 1.333$, and compare it with that value.
5. Find the error of that value that comes from the last printed digit of 0.23.
6. Find the Reynolds number $wd/\nu$ of the flow, with $d = \qty{5.3}{mm}$ and $\nu = \qty{1.0e-6}{m^2/s}$ for water, to see whether the flow was smooth or turbulent.
:::

## The analysis

The steps give a first value of $f$. Two questions then remain: how sure it is, and whether the water moved at the measured speed where the light went.

::: example ex:lrt-fizeau-lab (The drag coefficient from Fizeau's shift)
*Problem.* Find $f$ from Fizeau's numbers, with its error from the printing, and compare it with $1 - 1/n^2$.

*Solution.* The ratio is $f = 0.46/0.92 = 0.50$. Fizeau printed 0.23 with two digits, so the simple shift lies between 0.225 and 0.235. The double shift then lies between 0.45 and 0.47, and $f$ between 0.49 and 0.51. The factor of Fresnel and of relativity is $1 - 1/1.333^2 = 0.437$. The free ether, $f = 0$, and the full drag, $f = 1$, both lie far outside (@fig:lrt-fizeau-shift).

*Check.* The paper does not print the nineteen readings, so their spread is unknown. Fizeau calls them fairly concordant. The true error may be larger than the printing suggests, and the analysis below looks for a cause that the printing cannot show.
:::

The value 0.50 lies above 0.437 by more than the printed digits allow. A result far from the accepted value is not a failed lab; it points to a cause. Fizeau named one himself. The water does not move at one speed across a tube. It moves fastest at the centre and is at rest at the wall, and the light may favour the middle of the tube.

Step 6 shows how the speed varies. With $w = \qty{7.059}{m/s}$ and $d = \qty{5.3}{mm}$, the Reynolds number is $7.059 \times 0.0053/10^{-6} = 3.7 \times 10^4$. A flow in a pipe above a few thousand is turbulent. The eddies mix the water across the pipe, so the speed is nearly even, apart from a thin layer at the wall. A smooth flow would have twice the mean speed on the axis, but a turbulent one has only about a fifth more. Michelson and Morley measured the profile in their tubes in 1886 and found the speed on the axis 1.165 times the mean [@michelson1886]. If the light in Fizeau's tubes met the speed on the axis with that factor, then $f = 0.50/1.165 = 0.43$. The truth lies between 0.43 and 0.50, and the factor 0.437 lies near the lower end.

Fizeau ended his paper in favour of Fresnel's law. Michelson and Morley repeated the test with tubes \qty{28}{mm} wide and up to \qty{6}{m} long. With the speed on the axis they found $f = 0.434$, with a possible error of 0.02, against $1 - 1/n^2 = 0.437$ [@michelson1886]. The ether behind Fresnel's picture did not survive, but the law did, as a case of the addition of velocities.

::: figure fig:lrt-fizeau-shift {fig=r1-04-fizeau-shift width=1 interactive=lrt-fizeau}
The double shift of the fringes against the speed of the water. Each prediction grows in proportion to the speed, and its line runs on to \qty{8}{m/s}. At \qty{7.059}{m/s} it has the value of Fizeau's paper: zero for an ether at rest, 0.40 for the drag of Fresnel and of relativity, and 0.92 for the full drag. The observation, 0.46, is the mean of nineteen readings. It is drawn as a small open dot between two wide caps, at 0.45 and 0.47, the range from the last printed digit.
:::

::: check chk:lrt-fizeau
1. Find the drag coefficient $f$ for glass with $n = 1.50$.
2. Why does the double shift not depend on the wavelength once it is divided by the shift for the full drag?
3. By @eq:lrt-fizeau-shift, what double shift would Fizeau's tubes give at \qty{4}{m/s} with the factor of Fresnel? Use his 0.40 fringe at \qty{7.059}{m/s}.
4. Fizeau's air moved at \qty{25}{m/s}, and $n = 1.0003$ for air. Find $f$, and explain why he saw no shift.
:::
