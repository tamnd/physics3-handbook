---
title: The eye
---

Every instrument in this chapter sends its light into an eye at the end, so the eye comes first. It is a camera filled with liquid, with a lens that changes its own power.

## The optics of the eye

@fig:opi-eye shows a section of the eye. Light enters through the cornea, a clear dome at the front, and passes through the pupil, the round hole in the coloured iris. It then crosses the crystalline lens and makes a real image on the retina, a layer of cells at the back that respond to light. The eye is about \qty{24}{mm} long, and the liquids inside it have an index of about 1.336 [@atchison2000].

::: figure fig:opi-eye {fig=e3-04-eye width=1}
(a) A section of a right eye, seen from above. It shows the cornea, the iris and its pupil, the crystalline lens, the ciliary muscle, the retina, the fovea and the optic nerve. Parallel rays from a far point meet on the retina. (b) The reduced eye: one spherical surface of radius \qty{5.56}{mm} with a liquid of index $4/3$ behind it. Parallel rays meet \qty{22.2}{mm} behind the surface. The ray aimed at the centre of curvature $N$ goes straight on. So a far object that covers the angle $\theta$ makes an image \qty{16.7}{mm} $\times\,\theta$ tall.
:::

Which part of the eye bends the light most? Most of the bending happens at the front of the cornea, where the index jumps from 1.00 in air to 1.376. The cornea as a whole has a power of about $+43\ \mathrm{D}$. The lens sits in a liquid of 1.336, close to its own index of about 1.41, so it adds only about $+20\ \mathrm{D}$. With the gap between them, the whole eye has about $+60\ \mathrm{D}$, the value of Chapter 3 [@atchison2000].

For many purposes the reduced eye can stand for the whole eye. It is one spherical surface of radius $R = \qty{5.56}{mm}$, with a liquid of index $n = 4/3$ behind it [@atchison2000]. Its power is $(n - 1)/R = 0.333/\qty{5.56}{mm}$, or $+60\ \mathrm{D}$. By @eq:lns-surface-focus, parallel rays meet $nR/(n - 1) = \qty{22.2}{mm}$ behind the surface, so the retina of the reduced eye lies there.

The ray aimed at the centre of curvature $N$ meets the surface along the normal, so it does not bend. $N$ lies $22.2 - 5.56 = \qty{16.7}{mm}$ in front of the retina. So a far object that covers the small angle $\theta$ makes an image of the height
$$ h' = \qty{16.7}{mm} \times \theta $$ {#eq:opi-retina}
on the retina. The Sun, \qty{9.3}{mrad} wide, gives an image \qty{0.16}{mm} across, the value of Chapter 1. The image is upside down, as in every camera with one lens.

## Accommodation

A relaxed normal eye brings parallel rays to a focus on the retina, so it sees far objects sharp. The rays from a book at \qty{25}{cm} spread out as they enter the eye, and they would meet behind the retina. The distance from the lens to the retina cannot change, so the eye changes its power instead. When the ciliary muscle around the lens tightens, the fibres that hold the lens go slack, and the lens bulges by its own elasticity. This change of the power of the eye is **accommodation** (@fig:opi-accommodation).

::: figure fig:opi-accommodation {fig=e3-04-accommodation width=1}
(a) A relaxed eye brings the parallel rays from a far object to a focus on the retina. (b) The rays from a point \qty{25}{cm} away, not to scale. A relaxed eye would bring them to a focus behind the retina (dashed). The lens bulges and its power grows by $4.0\ \mathrm{D}$, so the rays meet on the retina.
:::

How much power does a near object need? In the reduced eye the image distance stays at \qty{22.2}{mm}. With $n_1 = 1$ and $n_2 = 4/3$, @eq:lns-surface gives the power that brings an object at $s_\mathrm{o}$ to a focus on the retina:
$$ P = 60\ \mathrm{D} + \frac{1}{s_\mathrm{o}} . $$
An object at \qty{0.25}{m} needs $4.0\ \mathrm{D}$ more than a far one, and an object at \qty{0.10}{m} needs $10\ \mathrm{D}$ more.

The **near point** is the closest point that the eye can bring to a sharp focus, with all its accommodation. The largest extra power, the amplitude of accommodation, falls with age as the lens grows stiff. It is about $10\ \mathrm{D}$ at the age of 20, with the near point at \qty{10}{cm}. It falls to about $4\ \mathrm{D}$ at 45, with the near point at \qty{25}{cm}, and to about $1\ \mathrm{D}$ at 60 [@atchison2000]. This loss is presbyopia, and it is why people of about 45 begin to hold a book at arm's length. Opticians and this chapter use the standard near point
$$ d_\mathrm{np} = \qty{25}{cm} , $$ {#eq:opi-near-point}
the distance at which most people read comfortably. The farthest point that the relaxed eye brings to a focus is its far point, which lies at infinity for a normal eye.

## Defects and glasses

A short-sighted, or myopic, eye has too much power for its length, often because the eyeball is too long. Parallel rays meet in front of the retina and spread again into a blur (@fig:opi-myopia). The far point lies at a finite distance, and only the objects inside it look sharp. A diverging lens corrects the eye. It makes the parallel rays from a far object spread as if they came from the far point, so the relaxed eye can focus them.

::: figure fig:opi-myopia {fig=e3-04-myopia width=1}
(a) A short-sighted eye with its far point $\mathrm{FP}$ at \qty{0.50}{m}, not to scale. Parallel rays from a far object meet in front of the retina and spread again into a blur. (b) A diverging lens of $-2.0\ \mathrm{D}$ makes the parallel rays spread as if they came from FP. The relaxed eye then focuses them on the retina.
:::

::: example ex:opi-myopia (Glasses for a far point of 0.50 m)
A short-sighted eye sees sharp only up to \qty{0.50}{m}. Find the power of a contact lens, and of glasses \qty{12}{mm} in front of the eye, that let it see far objects sharp.

*Estimate.* The lens must make parallel rays look as if they came from about \qty{0.5}{m}, so $f \approx -\qty{0.5}{m}$ and $P \approx -2\ \mathrm{D}$.

*Solution.* A contact lens sits on the cornea, so its distances are those from the eye. Parallel rays must leave it as if they came from the far point, \qty{0.50}{m} in front. That point is the focal point $F'$ of a diverging lens, so $f = -\qty{0.50}{m}$ and $P = -2.0\ \mathrm{D}$. Glasses \qty{12}{mm} in front of the eye have the far point $0.500 - 0.012 = \qty{0.488}{m}$ in front of them, so $f = -\qty{0.488}{m}$ and $P = -2.05\ \mathrm{D}$.

*Check.* An eye with a far point at \qty{0.50}{m} has $1/0.50 = 2.0\ \mathrm{D}$ too much power for far objects. The contact lens takes these $2.0\ \mathrm{D}$ away, because the powers of thin lenses in contact add (@eq:lns-contact).
:::

A long-sighted, or hyperopic, eye has too little power for its length, so a relaxed eye brings parallel rays to a focus behind the retina. A young eye can make up the difference with accommodation, but then less is left for near objects, and the near point moves out. A converging lens helps, for example for a near point of \qty{1.0}{m} and a book at \qty{0.25}{m}. The lens must make a virtual image of the page at \qty{1.0}{m}, with $s_\mathrm{i} = -\qty{1.0}{m}$. The thin lens equation gives $P = 1/0.25 - 1/1.0 = +3.0\ \mathrm{D}$. Reading glasses for presbyopia work in the same way.

A cornea that is curved more in one direction than in the other gives astigmatism. Lines in one direction look sharp and lines at a right angle to them look blurred. A lens with a cylindrical face, curved in one direction only, corrects it.

::: check chk:opi-eye
1. A letter covers 5 arcminutes, or \qty{1.45}{mrad}, at the eye. Find the height of its image on the retina of the reduced eye.
2. How much power must a normal eye add to see an object at \qty{0.50}{m} sharp?
3. An eye with its far point at infinity has its near point at \qty{0.40}{m}. Find its amplitude of accommodation.
4. Does a short-sighted eye need a converging or a diverging lens? Explain with the place of the image.
5. An eye has its far point at \qty{2.0}{m}. Find the power of a contact lens that corrects it.
:::
