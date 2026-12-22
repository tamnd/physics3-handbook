---
title: Exercises
---

## Reflection

::: exercise exr:rfr-mirror-walk {level=1 kind=computation}
A child \qty{1.60}{m} tall, with her eyes at \qty{1.50}{m}, stands in front of a mirror \qty{0.50}{m} tall. Its lower edge is \qty{1.00}{m} above the floor (@fig:rfr-exr-mirror). (a) Which heights of her body can she see in the mirror? (b) She walks back from \qty{1.0}{m} to \qty{3.0}{m}. Does she see more of herself? (c) How low must the lower edge hang for her to see her feet?

::: figure fig:rfr-exr-mirror {fig=e3-02-exr-mirror width=0.6}
A child in front of a wall mirror \qty{0.50}{m} tall, with its lower edge \qty{1.00}{m} above the floor. The ray from her knee reaches her eye by way of the lower edge of the mirror.
:::
:::

::: exercise exr:rfr-light-lever {level=1 kind=context}
A small mirror is fixed to the wire of a sensitive balance. A lamp throws a spot of light from it on to a scale \qty{1.00}{m} away (@fig:rfr-exr-lever). When a weight is added, the spot moves by \qty{12}{mm}. (a) By what angle did the mirror turn? (b) The scale can be read to \qty{0.5}{mm}. What is the smallest turn that can be measured? (c) Why does the lever use the reflected spot and not a pointer \qty{1}{m} long fixed to the wire?

::: figure fig:rfr-exr-lever {fig=e3-02-exr-lever width=0.7}
An optical lever. A mirror on a turning wire reflects a beam on to a scale \qty{1.00}{m} away. When the mirror turns by $\alpha$, the reflected beam turns by $2\alpha$ and the spot moves along the scale.
:::
:::

::: exercise exr:rfr-corner-proof {level=3 kind=derivation}
(a) Use @eq:rfr-reflection-vector to show that a mirror with the normal $\hat{\mathbf{x}}$ changes the direction $(u_x, u_y, u_z)$ to $(-u_x, u_y, u_z)$. (b) Show that two mirrors with the normals $\hat{\mathbf{x}}$ and $\hat{\mathbf{y}}$ send back parallel to itself every ray in the $xy$ plane that meets both. (c) Show that a corner cube sends every ray that meets all three mirrors back along $-\hat{\mathbf{u}}$, in whatever order it meets them. (d) Two mirrors meet at the angle $\beta$. Show that a ray in the plane normal to both mirrors is turned by $2\beta$ after one reflection at each mirror.
:::

## Snell's law

::: exercise exr:rfr-ptolemy-data {level=2 kind=data}
Use Ptolemy's table of @sec:rfr-snell. (a) For each row, find the index $n = \sin\theta_1/\sin\theta_2$. (b) Find the mean and the standard deviation of the eight values, and the mean of the four rows from $30^\circ$ to $60^\circ$. Which mean is nearer to 1.333? (c) Find the steps between the angles of refraction in his table, and the steps between the angles of Snell's law. Which list has steps that fall by the same amount each time? (d) What does this suggest about how the table was made?
:::

::: exercise exr:rfr-layers {level=1 kind=computation}
A ray of light meets the glass wall of an aquarium at $40^\circ$ from the normal (@fig:rfr-exr-layers). The glass has $n = 1.52$, and the water $n = 1.333$. (a) Find the angle of the ray in the glass and in the water. (b) Find the angle in the water if the wall were not there. (c) Explain why the glass does not change the direction in the water.

::: figure fig:rfr-exr-layers {fig=e3-02-exr-layers width=0.7}
A ray from the air through the glass wall of an aquarium into the water. The wall is drawn thicker than it is.
:::
:::

::: exercise exr:rfr-diver {level=2 kind=context}
A diver under the still water of a lake looks up at the setting Sun, whose rays reach the surface almost along it. (a) At what angle from the vertical does she see the Sun? (b) In what part of her view does she see the whole sky above the lake? (c) What does she see when she looks up at $60^\circ$ from the vertical? @sec:rfr-tir comes back to this view.
:::

## The quickest path

::: exercise exr:rfr-snell-from-time {level=2 kind=derivation}
A ray goes from the point $(0, a)$ in a material of index $n_1$ to the point $(D, -b)$ in a material of index $n_2$. It crosses the boundary $y = 0$ at $(x, 0)$. (a) Write its optical path $L_\mathrm{opt}(x)$. (b) Show that $\mathrm{d}L_\mathrm{opt}/\mathrm{d}x = 0$ gives Snell's law. (c) Show that $\mathrm{d}^2L_\mathrm{opt}/\mathrm{d}x^2 > 0$ for all $x$, so that the stationary path is the quickest one. (d) Do the same for reflection from the mirror $y = 0$, with both points above it.
:::

::: exercise exr:rfr-mirage-road {level=2 kind=estimation}
A driver whose eyes are \qty{1.2}{m} above a flat road sees "water" on the road, starting \qty{400}{m} ahead. The air at the height of her eyes is at \qty{20}{°C}, where the index of air is $1 + 2.73 \times 10^{-4}$. (a) Find the angle below the horizontal at which the mirage starts. (b) Find the difference of the index between the air at her eyes and at the road. (c) Estimate the temperature of the air at the road. Is the answer reasonable for a road in the sun? (d) Why does the mirage move away as the car comes closer?
:::

## Plates, depths and prisms

::: exercise exr:rfr-block {level=1 kind=computation}
A block of glass \qty{5.0}{cm} thick, with $n = 1.52$, lies on a page of print (@fig:rfr-exr-block). (a) Seen from straight above, how deep below the top of the block does the print seem? (b) By how much does the block seem to raise the print? (c) You look at the print through the block at $45^\circ$ instead. Find the sideways shift of the ray through the block.

::: figure fig:rfr-exr-block {fig=e3-02-exr-block width=0.6}
A block of glass on a page. Seen from above, the print seems to lie at the apparent depth $d'$, higher than the page.
:::
:::

::: exercise exr:rfr-thin-prism {level=2 kind=derivation}
(a) Take a thin prism, with a small apex angle $A$, and a ray near the normal of both faces. Show that the deviation is $\delta \approx (n - 1)A$, independent of the angle of incidence. (b) Find $\delta$ for a prism of $5^\circ$ with $n = 1.52$, and compare with the exact minimum deviation, $2.60^\circ$. (c) Opticians give the power of a thin prism in prism dioptres: the shift in centimetres of a spot \qty{1}{m} away. Find the power of this prism. Why do thin prisms in eyeglasses help a person whose two eyes do not point the same way?
:::

::: exercise exr:rfr-prism-index {level=2 kind=data}
A student measures the minimum deviation of a prism of an unknown glass on a spectrometer, with the yellow light of a sodium lamp. The apex angle is $60.0^\circ \pm 0.1^\circ$ and the minimum deviation is $46.0^\circ \pm 0.1^\circ$. (a) Find the index. (b) Find the change of $n$ when $\delta_\mathrm{m}$ changes by $0.1^\circ$, and when $A$ changes by $0.1^\circ$. (c) Combine the two to give the uncertainty of $n$. (d) To which kind of glass could the prism belong? Crown glass has $n \approx 1.52$, and dense flint glass has $n \approx 1.6$ to $1.7$.
:::
