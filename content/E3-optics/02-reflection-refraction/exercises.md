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

## Total internal reflection

::: exercise exr:rfr-critical-angles {level=1 kind=computation}
Find the critical angle for light that goes (a) from ice, with $n = 1.31$, into air; (b) from glass, with $n = 1.52$, into water. (c) Find it for light that goes from diamond, with $n = 2.42$, into water. (d) Use (c) to explain why a diamond under water sparkles less than in air.
:::

::: exercise exr:rfr-pool-lamp {level=2 kind=context}
A small lamp lies on the bottom of a still pool \qty{2.0}{m} deep. (a) Light leaves the surface only inside a circle above the lamp. Find its radius. (b) A round mat floats with its centre above the lamp. What is its smallest diameter if it hides the lamp from every eye in the air? (c) The pool is filled to \qty{3.0}{m}. Find the new radius of the circle. (d) Compare the circle with the window of @fig:rfr-window, and explain why the two have the same size at the same depth.
:::

::: exercise exr:rfr-prism-water {level=2 kind=context}
A glass prism with angles of $45^\circ$, $90^\circ$ and $45^\circ$, and $n = 1.52$, turns a beam by $90^\circ$ as in @fig:rfr-tir-prism. (a) Show that the beam is totally reflected at the long face in air. (b) A drop of water, with $n = 1.333$, now covers the long face where the beam meets it (@fig:rfr-exr-prism-water). Find the critical angle at the face, and the angle at which light goes on into the water. (c) Find the least index of a liquid on the face that lets light out at this point. (d) A finger pressed on the face leaves bright and dark lines in the reflected beam. Use (c) to explain why.

::: figure fig:rfr-exr-prism-water {fig=e3-02-exr-prism-water width=0.6}
A reflecting prism with a drop of water on its long face. Where the drop covers the face, the beam is no longer totally reflected, and a part of it goes on into the water.
:::
:::

::: exercise exr:rfr-bent-jet {level=3 kind=derivation}
A rod of water or glass of radius $a$ and index $n$ is bent into an arc. Its axis has the radius $R$ about the centre $O$ of the bend (@fig:rfr-exr-bend). A ray runs parallel to the axis where the bend starts, at the distance $r_0$ from $O$, with $R - a \le r_0 \le R + a$. (a) Show that the ray meets the outer surface at the angle $\theta$ from its normal with $\sin\theta = r_0/(R + a)$. (b) Which ray meets the outer surface at the smallest angle? (c) Show that all these rays are totally reflected if $R/a \ge (n + 1)/(n - 1)$. (d) Find the least $R$ for a jet of water \qty{4.0}{mm} across, and for a glass rod with $n = 1.52$ of the same size.

::: figure fig:rfr-exr-bend {fig=e3-02-exr-bend width=0.6}
A rod of radius $a$ bent about the centre $O$, with its axis at the radius $R$. A ray that runs parallel to the axis at the distance $r_0$ from $O$ meets the outer surface at the angle $\theta$ from the normal. The normal points to $O$.
:::
:::

## Optical fibres

::: exercise exr:rfr-plastic-fibre {level=2 kind=computation}
A plastic fibre for short links has a core with $n_1 = 1.49$ and a cladding with $n_2 = 1.40$. (a) Find its numerical aperture and its acceptance angle in air. (b) Find the acceptance angle when the end of the fibre is in water. (c) Find the spread of a short pulse after \qty{50}{m} of this fibre. About how many pulses can it carry in each second? (d) Compare the spread with that of the glass fibre of @ex:rfr-fibre-1km over the same length. Why does a large numerical aperture cost speed?
:::

::: exercise exr:rfr-fibre-loss {level=1 kind=computation}
A link \qty{80}{km} long uses a fibre that loses 0.20 dB in each kilometre, and two connectors that lose 0.5 dB each. (a) Find the total loss in decibels. (b) What fraction of the power arrives? (c) The laser sends \qty{2.0}{mW}, and the receiver needs at least \qty{1.0}{\micro W}. Does the link work? (d) Find the greatest length of fibre for which it works.
:::

## The lab

::: exercise exr:rfr-lab-data {level=2 kind=data}
Use the simulated readings of the table in @sec:rfr-tank-lab. (a) Find the mean of the eight ratios $\sin\theta_1/\sin\theta_2$, their standard deviation, and the standard error of the mean. (b) Let $\theta_2$ be read $0.5^\circ$ too large. Find the change of the ratio for the row at $10^\circ$ and for the row at $80^\circ$. (c) Explain why the slope of the straight line through the origin is a better way to find $n$ than the plain mean. (d) Use the fitted slope to predict the critical angle, and compare it with the reading of $48.5^\circ \pm 0.5^\circ$.
:::
