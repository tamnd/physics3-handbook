---
title: The magnifier
---

How large an object looks depends on the size of its image on the retina, not on the size of the object. A magnifier makes that image larger, because it lets the eye come closer to the object.

## The angle at the eye

An object of height $h$ at the distance $s$ covers the angle $\theta = h/s$ at the eye, for small angles. By @eq:opi-retina its image on the retina is \qty{16.7}{mm} $\times\,\theta$ tall. To see more detail, you bring the object closer, but how close can it come? The eye cannot focus closer than its near point, so the largest angle that the eye can give a small object without help is
$$ \theta_0 = \frac{h}{d_\mathrm{np}} . $$
An ant \qty{2.0}{mm} long at \qty{25}{cm} covers \qty{8.0}{mrad}.

A converging lens in front of the eye lets the object come closer, and the eye still sees it sharp. Put the object at the focal point $F$ of the lens (@fig:opi-magnifier). The rays from each point of the object then leave the lens parallel, like the rays from a far object. The ray through the centre of the lens goes straight on. So the rays from the top of the object leave at the angle $\theta = h/f$, wherever the eye is behind the lens.

::: figure fig:opi-magnifier {fig=e3-04-magnifier width=1}
(a) Without a lens, an object of height $h$ at the near point, \qty{25}{cm} from the eye, covers the angle $\theta_0 = h/d_\mathrm{np}$. (b) With a converging lens, the object sits at the focal point $F$. The rays from the top of the object leave parallel, at the angle $\theta = h/f$, and the relaxed eye sees them sharp. Here $f = \qty{100}{mm}$, so $\theta$ is 2.5 times $\theta_0$. The two panels are drawn at different scales.
:::

The **angular magnification** of an instrument is the angle at the eye with the instrument, divided by the largest angle without it:
$$ M_\mathrm{A} = \frac{\theta}{\theta_0} . $$ {#eq:opi-angular}
For a magnifier with the image at infinity, $\theta = h/f$ and $\theta_0 = h/d_\mathrm{np}$, so
$$ M_\mathrm{A} = \frac{d_\mathrm{np}}{f} . $$ {#eq:opi-magnifier}
The lateral magnification of Chapter 3 says little here, because the lens makes a virtual image at infinity and none on a screen.

## The image at the near point

The eye gets a little more if the object moves inside $F$. The lens then makes a virtual image closer than infinity, and the eye accommodates. The largest angle comes with the image at the near point, $s_\mathrm{i} = -d_\mathrm{np}$, and the lens close to the eye. The thin lens equation gives $1/s_\mathrm{o} = 1/f + 1/d_\mathrm{np}$, and the angle at the eye is $\theta = h/s_\mathrm{o}$, so the division by $\theta_0$ gives
$$ M_\mathrm{A} = 1 + \frac{d_\mathrm{np}}{f} . $$ {#eq:opi-magnifier-near}

::: example ex:opi-magnifier (A magnifier of 100 mm)
A magnifying glass has $f = \qty{100}{mm}$. Find its angular magnification with the image at infinity and with the image at the near point. Where must the object be in each case?

*Estimate.* $d_\mathrm{np}/f = 250/100$, so the magnifier gives a little more than 2.

*Solution.* With the image at infinity, the object sits at $F$, \qty{100}{mm} from the lens. @eq:opi-magnifier gives $M_\mathrm{A} = 250/100 = 2.5$. With the image at the near point, $1/s_\mathrm{o} = 1/100 + 1/250$, so the object sits at $s_\mathrm{o} = \qty{71.4}{mm}$. @eq:opi-magnifier-near gives $M_\mathrm{A} = 3.5$.

*Check.* The angle at the eye is $h/s_\mathrm{o}$. For the ant \qty{2.0}{mm} long, it is $2.0/71.4 = \qty{28.0}{mrad}$, against \qty{8.0}{mrad} at the near point, and the ratio is 3.5.
:::

A lens of \qty{5}{mm} would give 50 times, but a lens with so short a focal length is small and strongly curved. Its aberrations grow and the eye must almost touch it, so simple magnifiers stop at about 10 to 20 times. A loupe for watchmakers that is marked $10\times$ has $f = \qty{25}{mm}$. For more, a microscope first makes a large real image, and a magnifier then looks at that image.

::: check chk:opi-magnifier
1. A lens of $+20\ \mathrm{D}$ serves as a magnifier with the image at infinity. Find $f$ and $M_\mathrm{A}$.
2. The same lens makes the image at the near point. Find $M_\mathrm{A}$ and the distance of the object from the lens.
3. A magnifier with the image at infinity makes no real image. Why does the object still look larger through it?
4. Why does the angular magnification use the near point and not the distance of the object?
:::
