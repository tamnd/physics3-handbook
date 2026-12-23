---
title: The microscope
---

A magnifier stops at about 20 times, but a microscope reaches 1000 times with two lenses in a row. The first lens makes a large real image, and the second looks at that image as a magnifier.

## Objective and eyepiece

The objective is a lens of short focal length $f_\mathrm{o}$, and the object sits a little outside its focal point $F_\mathrm{o}$ (@fig:opi-microscope). The objective makes a real, inverted and enlarged image $I_1$ inside the tube. The eyepiece, a lens of focal length $f_\mathrm{e}$, serves as a magnifier for that image. The distance $L$ from the focal point $F'_\mathrm{o}$ behind the objective to the focal point $F_\mathrm{e}$ in front of the eyepiece is the tube length. Many microscopes have $L = \qty{160}{mm}$.

::: figure fig:opi-microscope {fig=e3-04-microscope width=1}
A compound microscope, not to scale. The object $O$ lies a little outside the focal point $F_\mathrm{o}$ of the objective. The objective makes a real, inverted image $I_1$ at the distance $L$ behind its focal point $F'_\mathrm{o}$. $I_1$ lies at the focal point $F_\mathrm{e}$ of the eyepiece. The eyepiece sends the rays from each point of $I_1$ out parallel, so the relaxed eye sees the final image at infinity.
:::

The image $I_1$ lies at $F_\mathrm{e}$, so the final image is at infinity, and $I_1$ is the distance $s_\mathrm{i} = f_\mathrm{o} + L$ behind the objective. The thin lens equation then gives $s_\mathrm{o} = f_\mathrm{o}(f_\mathrm{o} + L)/L$, so the objective has the lateral magnification
$$ m_\mathrm{o} = -\frac{s_\mathrm{i}}{s_\mathrm{o}} = -\frac{L}{f_\mathrm{o}} . $$
The eyepiece then gives the angular magnification $d_\mathrm{np}/f_\mathrm{e}$ of @eq:opi-magnifier for the image $I_1$, and the angular magnification of the microscope is the product
$$ M_\mathrm{A} = m_\mathrm{o}\,\frac{d_\mathrm{np}}{f_\mathrm{e}} = -\frac{L}{f_\mathrm{o}}\,\frac{d_\mathrm{np}}{f_\mathrm{e}} . $$ {#eq:opi-microscope}
The minus sign says that the image is upside down. An objective marked $40\times$ has $|m_\mathrm{o}| = 40$, and an eyepiece marked $10\times$ has $d_\mathrm{np}/f_\mathrm{e} = 10$.

::: example ex:opi-microscope (A microscope of 4 mm and 25 mm)
A microscope has an objective with $f_\mathrm{o} = \qty{4.0}{mm}$, an eyepiece with $f_\mathrm{e} = \qty{25}{mm}$ and the tube length $L = \qty{160}{mm}$. Find its angular magnification, the distance of the object from the objective and the distance between the lenses.

*Estimate.* The objective gives $160/4 = 40$ times and the eyepiece $250/25 = 10$ times, so the microscope gives about 400 times.

*Solution.* $m_\mathrm{o} = -160/4.0 = -40$, and @eq:opi-microscope gives $M_\mathrm{A} = -40 \times 10 = -400$, and the image $I_1$ lies $4.0 + 160 = \qty{164}{mm}$ behind the objective. The object sits at $s_\mathrm{o} = 4.0 \times 164/160 = \qty{4.10}{mm}$, only \qty{0.10}{mm} outside $F_\mathrm{o}$. The lenses are $f_\mathrm{o} + L + f_\mathrm{e} = \qty{189}{mm}$ apart.

*Check.* $m_\mathrm{o} = -s_\mathrm{i}/s_\mathrm{o} = -164/4.10 = -40$. A cell \qty{10}{\micro m} across then covers the same angle as an object \qty{4}{mm} across at \qty{25}{cm}.
:::

The object must sit within a fraction of a millimetre of the right place. A fine screw therefore moves the tube by hundredths of a millimetre.

## The numerical aperture

Does a large magnification show more detail on its own? It does not, because a microscope must also take in a wide cone of rays from each point of the object. The cone brings the light and carries the fine detail. Let $\alpha$ be the half-angle of the cone that enters the objective, and $n$ the index of the medium between the object and the lens. The numerical aperture is
$$ \mathrm{NA} = n \sin\alpha , $$ {#eq:opi-na}
the same quantity as for a fibre in @sec:rfr-fibres. A dry objective marked $40\times$ often has $\mathrm{NA} = 0.65$, which takes in a cone of half-angle $40.5^\circ$ in air.

In air $n = 1$, so the numerical aperture is less than 1. Total internal reflection makes the limit worse, because a thin cover glass, with $n = 1.52$, lies on the object. A ray that meets its top surface at more than $41.1^\circ$ from the normal cannot leave into the air (@sec:rfr-tir). A drop of oil with nearly the index of the glass removes this surface, so the rays go straight on into the objective. An oil immersion objective reaches $\mathrm{NA} = 1.25$ or more. In oil of index 1.515 this is a cone of half-angle $55.6^\circ$. Later in this chapter the numerical aperture also sets the finest detail that a microscope shows.

::: check chk:opi-microscope
1. An objective marked $10\times$ is used with an eyepiece marked $15\times$. Find the angular magnification.
2. An objective with $f_\mathrm{o} = \qty{8.0}{mm}$ is in a microscope with $L = \qty{160}{mm}$. Find $m_\mathrm{o}$ and the distance of the object from the objective.
3. Why must the object sit a little outside the focal point of the objective, and not inside it?
4. Find the numerical aperture of an objective that takes in a cone of half-angle $60^\circ$ in oil of index 1.515.
:::
