---
title: Misconceptions
---

A Green's function is often met first as a formula with a delta in it, and a formula invites habits that the physics does not support. Six common ones are below. Each comes with the section or the lab that answers it.

::: misconception mis:grn-no-meaning (A Green's function is a trick of the mathematics with no meaning of its own)
Every Green's function of this chapter is something you can measure. On the cord it is the shape under one bag, which the lab photographs (@sec:grn-cord-lab). For the car it is the ring after a kick, and for the rod it is the warmth that a touch of the iron leaves behind (@sec:grn-oscillator, @sec:grn-heat-wave). A delta is a load that is short or small beside everything else in the problem, a bag, a kick or a pop.
:::

::: misconception mis:grn-not-reciprocal (A load at A moves B by a different amount from what a load at B moves A)
The two shapes differ: one tent has its corner at A, the other at B. The two numbers agree, because the cord has the same kind of condition at both ends and $G(x, x') = G(x', x)$ (@sec:grn-construction). The lab measures both and finds the same \qty{12.3}{mm} (@sec:grn-cord-lab). Reciprocity fails in time, where both conditions sit at the start, and on a wire that is drawn along its length.
:::

::: misconception mis:grn-before-push (A causal Green's function can respond a little before the push)
The causal Green's function @eq:grn-causal is zero for every $t < t'$, by its construction: the system is at rest until the force acts. A smooth force that starts slowly can look as if the answer comes first, but each small piece of the force starts a ring only after itself (@sec:grn-oscillator).
:::

::: misconception mis:grn-image-real (An image charge is a real charge behind the sheet)
Behind the grounded sheet there is metal, and the potential there is zero. The image is a charge that, if it were there, would make the potential zero on the sheet. Above the sheet the field is the field of the two, and the real charge sits on the surface of the sheet, spread as @eq:grn-surface-charge (@sec:grn-poisson). The echo of a pop from a wall is the same idea for sound (@exr:grn-pop-wall).
:::

::: misconception mis:grn-heat-delay (Heat from a point reaches a distance after a delay)
The heat kernel @eq:grn-heat is not zero anywhere after the touch, so a sensor starts to warm at once. The rise is far too small to see at first, and the warmest moment comes after $x^2/(2D)$, but that is a peak, not an arrival. There is no front (@sec:grn-heat-wave). A delay with nothing before it belongs to waves, whose Green's functions are zero outside the light cone.
:::

::: misconception mis:grn-one-for-all (One Green's function serves every boundary)
A Green's function belongs to one equation with one set of conditions. The tent is zero at both posts. A free end gives another shape (@exr:grn-free-end), a grounded sheet needs an image that free space does not (@sec:grn-poisson), and posts send back the flick that an endless cord carries away (@exr:grn-flick). What carries over is the method: two solutions and a jump, or a sum of modes.
:::
