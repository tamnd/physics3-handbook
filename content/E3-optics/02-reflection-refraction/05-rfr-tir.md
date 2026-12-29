---
title: Total internal reflection
---

The light in the jet of @fig:rfr-opening meets the surface of the water again and again. None of it leaves, although the water is clear. Snell's law explains this trap. So far a ray went from air into water, from the lower index to the higher. Now we follow it the other way, out of the water.

## The critical angle

A ray that leaves water for air bends away from the normal. In Snell's law, $n_1\sin\theta_1 = n_2\sin\theta_2$ with $n_1 > n_2$, the angle $\theta_2$ is always larger than $\theta_1$. As $\theta_1$ grows, $\theta_2$ reaches $90^\circ$ first, and the ray that leaves runs along the surface (@fig:rfr-critical). This happens at the **critical angle** $\theta_\mathrm{c}$, where $\sin\theta_2 = 1$:
$$ \sin\theta_\mathrm{c} = \frac{n_2}{n_1} . $$ {#eq:rfr-critical}

::: figure fig:rfr-critical {fig=e3-02-critical width=0.8}
Rays from a lamp under water meet the surface at three angles. Ray 1 meets it below the critical angle: it leaves and bends away from the normal, and a small part is reflected. Ray 2 meets it at the critical angle $\theta_\mathrm{c}$, and the ray that leaves runs along the surface. Ray 3 meets it beyond $\theta_\mathrm{c}$, and all of its light is reflected back into the water.
:::

Beyond the critical angle, Snell's law asks for $\sin\theta_2 > 1$, and no angle has such a sine. No refracted ray exists, and all the light goes back into the water. This is **total internal reflection**, "internal" because the light stays in the material of higher index. A ray that goes into the material of higher index never meets this limit: then $n_2/n_1$ is larger than 1, and @eq:rfr-critical has no solution. So a critical angle exists only for $n_1 > n_2$.

The change at $\theta_\mathrm{c}$ is not a sudden jump of brightness. Below the critical angle the surface reflects a part of the light. This part grows as $\theta_1$ comes near $\theta_\mathrm{c}$, and the ray that leaves grows weaker. At $\theta_\mathrm{c}$ the reflected part reaches all of the light. Chapter 6 finds these parts from the fields of the wave. It also shows that the field reaches a short way into the air, without carrying energy away.

::: example ex:rfr-critical (The critical angles of water and of diamond)
Find the critical angle for light that goes from water, with $n = 1.333$, into air, and for light that goes from diamond, with $n = 2.42$, into air.

*Estimate.* For water, $\sin\theta_\mathrm{c} = 3/4$, a little less than $\sin 50^\circ = 0.766$. So $\theta_\mathrm{c}$ is a little less than $50^\circ$. Diamond has almost twice the index of water, so its sine is close to half of $3/4$, and its angle is near $25^\circ$.

*Solution.* For water, $\sin\theta_\mathrm{c} = 1/1.333 = 0.7502$, so $\theta_\mathrm{c} = 48.6^\circ$. For diamond, $\sin\theta_\mathrm{c} = 1/2.42 = 0.4132$, so $\theta_\mathrm{c} = 24.4^\circ$.

*Check.* Put the angle back into Snell's law: $1.333 \times \sin 48.6^\circ = 1.333 \times 0.7501 = 1.000 = \sin 90^\circ$. The higher index gives the smaller angle, as @eq:rfr-critical says. For crown glass, with $n = 1.52$, the same steps give $41.1^\circ$, between the two.
:::

## The cone of light under water

What does a diver see of the sky when she looks up from under still water? Reverse the rays of @fig:rfr-critical. A ray from the sky can meet the surface at any angle up to $90^\circ$. In the water it goes on at less than $\theta_\mathrm{c}$. So the light of the whole sky reaches her eye from inside a cone of half-angle $48.6^\circ$ about the vertical (@fig:rfr-window). The edge of the cone carries the light that grazes the surface. So near the edge she sees the trees and the houses on the shore, squeezed and bent. This bright circle is called Snell's window.

::: figure fig:rfr-window {fig=e3-02-window width=0.8}
Snell's window. The rays from the whole sky reach the eye of a diver at the depth $h$ through a circle of the surface of radius $h\tan\theta_\mathrm{c}$. They come from inside a cone of half-angle $\theta_\mathrm{c} = 48.6^\circ$. Outside the cone, the eye sees light from the water reflected by the surface.
:::

Outside the cone no light from the air arrives. There the surface acts as a mirror by total internal reflection. In it the diver sees the bottom of the lake or the dark water below her. The window moves with her eye. At the depth $h$ its radius on the surface is $h\tan\theta_\mathrm{c} = 1.13\,h$, so at \qty{2.0}{m} the window is a circle \qty{4.5}{m} across. @exr:rfr-diver finds the direction of the setting Sun in this view.

## Prisms that reflect

Why do binoculars use prisms and not mirrors? Total internal reflection makes a better mirror than a metal coating. A silvered mirror absorbs a few percent of the light at each reflection, and its coating tarnishes. Inside glass, a ray beyond the critical angle loses nothing at the surface. A prism of glass with angles of $45^\circ$, $90^\circ$ and $45^\circ$ uses this (@fig:rfr-tir-prism). A ray enters one short face along its normal and goes on without bending. It meets the long face at $45^\circ$. For glass with $n = 1.52$ the critical angle is $41.1^\circ$, so the ray is totally reflected. It leaves through the other short face, turned by $90^\circ$.

::: figure fig:rfr-tir-prism {fig=e3-02-tir-prism width=0.9}
(a) A prism with angles of $45^\circ$, $90^\circ$ and $45^\circ$ turns a ray by $90^\circ$ by one total internal reflection. (b) The same prism, turned, sends a ray back parallel to itself after two total reflections, like the two mirrors of @fig:rfr-corner. Many binoculars use two prisms of this kind.
:::

Turn the prism so that the ray enters through the long face. Now it meets each short face at $45^\circ$ and is reflected twice, as by the two mirrors at a right angle of @sec:rfr-reflection. The ray goes back parallel to itself, displaced sideways. Many binoculars use a pair of such prisms. The pair turns the image the right way up, and it folds the long path between the lenses into a short case.

The prism works only if the critical angle is less than $45^\circ$. Then $\sin 45^\circ > 1/n$, so $n > \sqrt{2} = 1.414$. Glass and clear plastics pass this test. A hollow prism filled with water, with $\theta_\mathrm{c} = 48.6^\circ$, would let the light out of its long face. @exr:rfr-prism-water puts water against the long face of a glass prism.

## The diamond

Why does a diamond sparkle more than a piece of glass? The answer is its small critical angle, $24.4^\circ$. A cut diamond has a flat top, the table, and below it a cone of flat faces, the pavilion (@fig:rfr-diamond). Light enters through the top and meets a face of the pavilion. In the figure, this face makes $40^\circ$ with the horizontal, so a ray that enters straight down meets it at $40^\circ$ from its normal. This is far beyond $24.4^\circ$, and the ray is totally reflected. It crosses to the face on the other side and meets it at $60^\circ$, where it is totally reflected again. The ray now goes up at $20^\circ$ from the vertical and meets the top within the critical angle, so it leaves. The light that enters at the top leaves at the top, and the stone shines.

::: figure fig:rfr-diamond {fig=e3-02-diamond width=0.9}
A section through a cut stone whose back faces make $40^\circ$ with the horizontal. (a) In diamond, a ray that enters straight down is totally reflected at both back faces, and it leaves through the top. (b) In glass of the same shape, with $\theta_\mathrm{c} = 41.1^\circ$, the ray meets the first back face inside the critical angle. Most of its light leaves through the back.
:::

A copy in glass of the same shape does not shine in this way. With $n = 1.52$ its critical angle is $41.1^\circ$. So the ray meets the first back face at $40^\circ$, inside the critical angle, and most of the light leaves through the back. Diamond also spreads white light into its colours more strongly than glass does. The faces of the cut send these colours out of the top as flashes. Chapter 13 explains why the index depends on the colour (@sec:lim-dispersion).

## The jet of water

The jet of @fig:rfr-opening is a curved rod of water. The light enters it along its axis and meets its surface at angles close to $90^\circ$ from the normal, far beyond $48.6^\circ$. So each reflection is total, and the ray goes on along the jet. Where the jet bends, the rays meet its surface at smaller angles. If the jet bends too sharply, the angle falls below $\theta_\mathrm{c}$ and light escapes on the outside of the bend. How sharply can the jet bend before the light escapes? @exr:rfr-bent-jet answers this for a rod of radius $a$. It keeps all the rays that start along its axis if it bends with a radius larger than $a(n + 1)/(n - 1)$. For water this is $7.0\,a$. A jet \qty{4}{mm} across keeps the light while it bends with a radius larger than about \qty{14}{mm}, and a falling jet bends far less sharply. At the bottom the jet breaks into drops. Their curved surfaces let the light out, and the water in the sink shines red.

The same trap carries light in a thin rod of glass, bent as you like, if its surface is clean. A drop of water or a fingerprint on the surface raises the index outside, and the light leaks there. @sec:rfr-fibres shows how an optical fibre keeps its reflecting surface clean inside the glass.

::: check chk:rfr-tir
1. Find the critical angle for light that goes from glass with $n = 1.52$ into water with $n = 1.333$.
2. Can light that goes from air into water be totally reflected? Give the reason.
3. A diver \qty{3.0}{m} under still water looks up. Find the radius of her window to the sky on the surface.
4. Why must the glass of a reflecting prism of $45^\circ$ have $n > 1.414$?
5. Why does a glass copy of a diamond, cut in the same way, sparkle less?
:::
