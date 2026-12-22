---
title: Snell's law
---

A mirror sends light back. But a ray that meets water or glass is only partly reflected, and the rest goes on into the new material. That part changes its direction at the boundary. This bending is **refraction**. It breaks the straw of @fig:rfr-opening, and it lets a lens make an image. How much does a ray bend? We find the rule first from measurements and then from the waves.

## Ptolemy's table

The first careful measurements of the bending are almost two thousand years old. In the second century Ptolemy of Alexandria put a bronze disc with a scale of degrees upright in a bowl, half under the water. He moved a marker on the lower half until it lined up with the centre of the disc and a marker on the upper half. His book on optics gives the angles of refraction from air into water, from air into glass and from water into glass. The angles of incidence go from $10^\circ$ to $80^\circ$ [@smith1996].

The table gives his values for air into water, and the values of the law of this section with $n = 1.333$.

| $\theta_1$ (degrees) | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ptolemy, $\theta_2$ (degrees) | 8 | 15.5 | 22.5 | 29 | 35 | 40.5 | 45.5 | 50 |
| Snell's law, $\theta_2$ (degrees) | 7.49 | 14.87 | 22.03 | 28.83 | 35.08 | 40.52 | 44.83 | 47.63 |

Up to $60^\circ$, Ptolemy's angles are within $0.7^\circ$ of the law (@fig:rfr-ptolemy). At $80^\circ$ his angle is $2.4^\circ$ too large. Why? His numbers have a pattern that real measurements do not have. They grow by $8$, $7.5$, $7$, $6.5$, $6$, $5.5$, $5$ and $4.5$ degrees: each step is half a degree less than the step before. Ptolemy seems to have measured some angles and filled in the others with this rule. A rule of this kind fits well at small angles and badly at large ones, where the true curve bends over.

::: figure fig:rfr-ptolemy {fig=e3-02-ptolemy width=0.75}
The angle of refraction $\theta_2$ from air into water against the angle of incidence $\theta_1$: Ptolemy's table (points) [@smith1996] and Snell's law with $n = 1.333$ (curve). The dashed line is $\theta_2 = \theta_1$, the path of a ray that does not bend. Ptolemy's values follow the law up to $60^\circ$ and lie above it at larger angles.
:::

Ptolemy found no simple law in his angles, and neither did the Arabic and European scholars who followed him for centuries. The law that works is a law of the sines. Ibn Sahl used it for lenses in Baghdad around 984. Willebrord Snell found it again in Leiden in 1621 but did not publish it, and Descartes published it in 1637.

## The law of refraction

::: definition def:rfr-snells-law (Snell's law)
**Snell's law**: a ray that crosses from index $n_1$ into index $n_2$ stays in the plane of the incident ray and the normal. Its angles from the normal obey
$$ n_1 \sin\theta_1 = n_2 \sin\theta_2 . $$ {#eq:rfr-snell}
:::

Which way does the ray bend? Into a material of higher index, $\sin\theta_2 = (n_1/n_2)\sin\theta_1$ is smaller than $\sin\theta_1$, so the ray bends towards the normal. Into a lower index it bends away from the normal. A ray along the normal does not bend at all. The law also works backwards: a ray that comes back along the refracted ray leaves along the incident ray. Every ray path in this chapter can be reversed in this way.

::: example ex:rfr-water-45 (Into water at 45 degrees)
A ray of sunlight meets the still surface of a pond at $45^\circ$ from the normal. At what angle does it go on in the water? By how much does it bend?

*Estimate.* The index of water is about $4/3$, so the sine of the angle falls by a quarter, from $0.71$ to about $0.53$. That is a little over $30^\circ$.

*Solution.* By @eq:rfr-snell with $n_1 = 1.000$ and $n_2 = 1.333$,
$$ \sin\theta_2 = \frac{\sin 45^\circ}{1.333} = \frac{0.7071}{1.333} = 0.5305 , $$
so $\theta_2 = 32.0^\circ$. The ray bends towards the normal by $45^\circ - 32.0^\circ = 13.0^\circ$.

*Check.* The angle is less than $45^\circ$, as it must be for a ray into a denser material. For a small angle the law gives $\theta_2 \approx \theta_1/n$, here $45/1.333 = 34^\circ$. At $45^\circ$ the sine is already less than the angle, so the true angle is a little smaller.
:::

What if the light crosses more than one boundary, such as the glass of an aquarium and then the water? Snell's law holds at each flat boundary, so the product $n\sin\theta$ is the same in each layer. So the angle in the water depends only on the angle in the air and on the index of the water. The glass between them does not enter. You use this in @exr:rfr-layers.

## Huygens' wavefronts

Why sines? The answer comes from the wave of Chapter 1, by an argument that Huygens gave in 1690 [@huygens1690]. Each point of a wavefront sends out a small wavelet, and the new wavefront is the surface that touches all the wavelets. M2 used this construction for the spread of a wave through a gap.

Let a plane wavefront $AB$ meet the boundary at the angle $\theta_1$, with its end $A$ on the boundary (@fig:rfr-huygens). The end $B$ still has the distance $BD = v_1 t$ to go in the first material, where $v_1 = c/n_1$. In the same time $t$ the wavelet from $A$ grows to the radius $AE = v_2 t$ in the second material. The new wavefront is the line from $D$ that touches this wavelet at $E$. The two right triangles $ABD$ and $AED$ share the side $AD$, so
$$ \sin\theta_1 = \frac{v_1 t}{AD} , \qquad \sin\theta_2 = \frac{v_2 t}{AD} , \qquad \frac{\sin\theta_1}{v_1} = \frac{\sin\theta_2}{v_2} . $$ {#eq:rfr-huygens}
With $v = c/n$ this is Snell's law. So the ray bends because the wave is slower on one side of the boundary. The index that sets the speed in Chapter 1 also sets the bending.

::: figure fig:rfr-huygens {fig=e3-02-huygens width=0.85 interactive=rfr-snell}
Huygens' construction at a boundary from air into water. The end $B$ of the wavefront $AB$ goes the distance $BD$ to the boundary. In the same time the wavelet from $A$ grows to the radius $AE = BD/n$. The new wavefront $DE$ touches the wavelet, and the rays (arrows) are normal to the wavefronts. The angle $\theta_1$ between the wavefront and the boundary equals the angle between the ray and the normal. In the moving figure, drag the incident ray. The wavefronts and the refracted ray follow, and for a ray from the water side the refracted ray reaches the surface at the critical angle.
:::

The same picture also tells what happens to the wavelength. The crests in the second material are $\lambda/n$ apart, as Chapter 1 found (@eq:lit-lambda-n). Along the boundary the crests on the two sides must meet at the same points. So the distance between crests along the boundary is the same on both sides:
$$ \frac{\lambda}{\sin\theta_1} = \frac{\lambda/n}{\sin\theta_2} . $$
This is the law once more, seen in another way. The frequency stays the same, the waves get shorter, and the direction changes so that they still fit the crests along the boundary.

Newton gave another reason for the bending. In his particle picture, the water pulls on the particles of light, so light should be faster in water. Foucault's measurement of 1850 found it slower (@sec:lit-waves), as the waves require.

## The bent straw

Now we can explain the broken straw. Each point of the straw under water sends rays in all directions. The rays that reach the eye leave the water at a slant and bend away from the normal at the surface (@fig:rfr-straw). The eye draws them back in straight lines, and they seem to come from a point above the true one. Every point of the straw under the water seems raised in this way, and the deeper points are raised more. So the straw seems to bend upward at the surface. How much? @sec:rfr-plates-prisms gives the answer.

::: figure fig:rfr-straw {fig=e3-02-straw width=0.7}
Why a straw looks bent. Rays from the tip $T$ of the straw bend away from the normal where they leave the water. Drawn back (dashed lines), they seem to come from $T'$, higher than $T$. The eye sees the part of the straw under water along the line from the surface to $T'$.
:::

::: check chk:rfr-snell
1. A ray goes from water ($n = 1.333$) into glass ($n = 1.52$) at $30^\circ$. Find the angle in the glass. Does it bend towards the normal or away from it?
2. A ray goes from glass into air at $30^\circ$. Find the angle in the air.
3. Light of \qty{600}{nm} goes into water. What is its wavelength in the water, and what is the distance between its crests along the surface if it arrives at $60^\circ$?
4. Ptolemy's angle for $50^\circ$ is $35^\circ$. What index does this row give?
5. Light goes from air into a slab of glass and out again into air. Compare the direction of the ray that leaves with the direction of the ray that arrives.
:::
