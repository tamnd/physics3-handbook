---
title: Misconceptions
---

A string is the first vibrating thing that most people study, and a sine is the first wave. Many habits about drums, balls and lenses come from carrying those two pictures over. Six common ones are below. Each comes with the section or the lab that answers it.

::: misconception mis:bsl-drum-harmonics (A drum has overtones at 2, 3 and 4 times its lowest note)
That is true of a string, whose modes fit whole half waves between its ends. The modes of a round head fit the zeros of $J_n$, which are not evenly spaced. The first overtones of an ideal head stand at $1.593$, $2.136$ and $2.295$ times the lowest (@sec:bsl-drum). A kettle drum comes close to a harmonic series only because the air moves its modes, and its pitch comes from $(1, 1)$, not from $(0, 1)$ (@sec:bsl-drum-lab).
:::

::: misconception mis:bsl-fading-cosine (A Bessel function is a cosine that fades)
Far from the centre it is, by @eq:bsl-large, with a phase that depends on the order. Near the centre it is not. $J_0$ is flat at $x = 0$, and its first zero is at $2.4048$, not at $\pi/2$. The gaps between its zeros start at $3.115$ and only slowly grow toward $\pi$ (@sec:bsl-functions). Those first zeros set the low notes of a drum, which is where the cosine fails.
:::

::: misconception mis:bsl-strike-hard (How hard a drum is struck decides which modes ring)
In the small motions of @eq:bsl-membrane every mode grows in proportion to the strike, so a harder strike makes every mode louder by the same factor. Where the strike falls decides the mix: a strike on a nodal line leaves that mode silent, by @eq:bsl-strike. What the stick is made of matters too, since a hard stick that touches briefly feeds the high modes more than a soft one (@sec:bsl-drum).
:::

::: misconception mis:bsl-ball-breathing (The lowest note of the air in a ball is its breathing in and out)
For the mode that breathes, with $\ell = 0$, the wall condition $j_0' = 0$ reads $\tan x = x$, and its first root is $4.4934$. For the air sloshing from one side to the other, with $\ell = 1$, the first root is only $2.0816$. So the sloshing mode is the lowest, and the breathing one lies more than an octave above it, as the ring of a basketball shows (@sec:bsl-spherical).
:::

::: misconception mis:bsl-airy-star (The disc that a telescope shows is the star)
Nearly every star is far too small to show any size. The disc is the Airy pattern of the opening, with its first dark ring at $1.22\,\lambda/D$ (@sec:bsl-airy). A wider mirror makes the disc smaller and shows finer detail. On the ground the air blurs it further, to about \qty{1}{″} on a good night.
:::

::: misconception mis:bsl-magnify (More magnification shows more detail)
A lens or a mirror cannot put detail into the image finer than its Airy disc. Magnifying beyond the point where the eye can see that disc makes it bigger and dimmer, and shows nothing new. Astronomers call this empty magnification. The detail is set by $D$ and $\lambda$ (@sec:bsl-airy).
:::
