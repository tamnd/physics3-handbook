---
title: Misconceptions
---

Six wrong ideas about vectors and complex numbers are common, also among students who can do the sums of this chapter. Each one below comes with the evidence against it.

::: misconception mis:vec-list-of-numbers (A vector is a list of numbers)
A list such as $(3, 4)$ is a vector only together with a choice of axes. Turn the axes, and the list changes, but the arrow, its length and its direction stay the same (@sec:vec-adding). A force does not change when you choose other axes to describe it. In @lab:vec-phone-vectors the phone reads five different lists for one vector $-\mathbf{g}$, because its axes turn with it, and all five have the same length. The price, the mass and the volume of a parcel also make a list of three numbers. But no turn of the axes changes them, so that list is not a vector.
:::

::: misconception mis:vec-length-of-sum (The length of a sum is the sum of the lengths)
Two pulls of \qty{30}{N} on one ring give \qty{60}{N} only when the ropes are parallel. At $120^\circ$ they give \qty{30}{N}, and at $180^\circ$ nothing (@fig:vec-predict, @eq:vec-triangle, @sec:vec-adding). @fig:vec-misc-length plots the size of the sum against the angle. The lengths add only for arrows in one direction; in every other case the sum is shorter. The two pulls of @ex:vec-third-rope, \qty{40}{N} and \qty{30}{N}, add to \qty{36.1}{N}, not to \qty{70}{N}.
:::

::: figure fig:vec-misc-length {fig=f3-01-misc-length width=0.8}
The size of the sum of two pulls of \qty{30}{N} against the angle between them. It is \qty{60}{N} only at $0^\circ$, \qty{30}{N} at $120^\circ$ and zero at $180^\circ$. The dashed line is the sum of the sizes, \qty{60}{N}.
:::

::: misconception mis:vec-dot-is-vector (The dot product of two vectors is a vector)
The dot product is a number with no direction: $ab\cos\theta$ (@eq:vec-dot). The work of a force, $\mathbf{F} \cdot \mathbf{d}$, is an energy, which has no direction; the work in @ex:vec-work-sledge is \qty{433}{J}, not \qty{433}{J} to the east. The product that gives a vector is the cross product, a different rule with a different meaning (@sec:vec-cross-product). Torque and work have the same unit, the newton metre, but a torque is a vector and work is a number.
:::

::: misconception mis:vec-cross-in-plane (The cross product of two vectors lies in their plane)
The cross product is at a right angle to both factors, so it is at a right angle to their plane (@sec:vec-cross-product, @fig:vec-cross-parallelogram). The torque of a pull on a spanner in the plane of the page points out of the page, along the axis of the nut, and not along the handle or the pull (@ex:vec-spanner). The magnetic force $q\mathbf{v} \times \mathbf{B}$ is at a right angle to both the velocity and the field. This is why it can bend the path of a moving charge into a circle (@fig:vec-magnetic-force).
:::

::: misconception mis:vec-cross-commutes (The order of a cross product does not matter)
For numbers, $ab = ba$. For the cross product, $\mathbf{b} \times \mathbf{a} = -\,\mathbf{a} \times \mathbf{b}$: the two products have the same length and point in opposite directions (@sec:vec-cross-product). With the right-hand rule, curl from $\mathbf{a}$ to $\mathbf{b}$, then from $\mathbf{b}$ to $\mathbf{a}$: the thumb turns over. In physics the order has a meaning. The torque is $\mathbf{r} \times \mathbf{F}$, and $\mathbf{F} \times \mathbf{r}$ would turn every spanner the wrong way.
:::

::: misconception mis:vec-drop-imaginary (The imaginary part is not physics, so it can be dropped at any step)
In the complex representation, the real part carries the physics (@eq:vec-complex-representation). But the imaginary part carries the phase while you compute, and it can be dropped only at the end of a linear computation: sums, real factors and time derivatives (@sec:vec-oscillations). In a product, wait until the end to drop it, and the result is wrong. Take a current $I_0\cos\omega t$ through a resistor $R$, with the voltage $RI_0\cos\omega t$. The real power is $RI_0^2\cos^2\omega t$, with the mean $\tfrac12 RI_0^2$. The product of the complex forms, $RI_0^2 e^{2i\omega t}$, has the real part $RI_0^2\cos 2\omega t$, with the mean zero. Take the real parts first, then multiply.
:::
