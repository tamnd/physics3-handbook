---
title: The method of images
---

A charged balloon is pulled toward a metal door, though nobody charged the door. As a model, take a charge $q$ at the height $a$ above a large flat sheet of metal joined to the ground. If $q > 0$, it pulls electrons into the part of the sheet below it; if $q < 0$, it pushes them away. These induced charges change the field above the sheet. What is the field, and how is the [induced charge]{.idx} spread out? The induced charges move until the sheet has one potential, and we do not know in advance where they go. But [uniqueness]{.idx key="uniqueness theorem"} gives a short way to the answer.

## The image charge

Remove the sheet, and put a second charge $-q$ at the depth $a$ below the place of the sheet: the mirror image of $q$. On the plane midway between $q$ and $-q$, each point is at the same distance from both charges, so their potentials cancel there. The pair gives $V = 0$ on the plane and $V \to 0$ far away, the same conditions as the grounded sheet with the charge $q$. By uniqueness (@sec:cap-conductors), the field of the pair above the plane is the field of $q$ and the sheet. This is the **method of images**: replace a conductor with imagined charges that give the conductor's surface its potential.

::: derivation der:cap-image (The potential of a charge above a grounded plane)
Put the plane at $z = 0$ and the charge $q$ at $(0, 0, a)$, with the image $-q$ at $(0, 0, -a)$. For $z \geq 0$,
$$ V(x, y, z) = kq\left(\frac{1}{\sqrt{x^2 + y^2 + (z - a)^2}} - \frac{1}{\sqrt{x^2 + y^2 + (z + a)^2}}\right) . $$ {#eq:cap-image}
At $z = 0$ the two roots are equal, so $V = 0$ on the whole plane. Far from the charge both terms go to zero. Below the plane, in the metal, the field is zero; the image is only a way to compute the field above. @fig:cap-image-lines shows the field lines of the charge and its image.
:::

::: lean der:cap-image
Lean checks this derivation for any real $k$, $q$ and $a$. For the potential @eq:cap-image, it shows that $V = 0$ at each point of the plane $z = 0$. It also shows that $V$ tends to $0$ on each line parallel to the $z$ axis as $z$ tends to infinity. That the image gives the field above the plane is not in Lean.
:::

::: figure fig:cap-image-lines {fig=e1-05-image-lines width=0.8 interactive=images-drag}
The field lines of a positive charge at the height $a$ above a grounded metal plane. All the lines end on the plane, at right angles to it. They are the lines of the charge and its image, drawn dashed below the plane, where the real field is zero.
:::

## The induced charge

The field immediately above the plane points straight down, into the plane. The charge $q$ and its image each give a part $kqa/(r^2 + a^2)^{3/2}$ down at the distance $r$ from the foot of the charge, so $E = 2kqa/(r^2 + a^2)^{3/2}$ into the plane. By @eq:cap-surface-field, with $\hat{\mathbf{n}}$ up, the surface density is $\sigma = -\varepsilon_0 E$:
$$ \sigma(r) = -\frac{qa}{2\pi\,(r^2 + a^2)^{3/2}} . $$ {#eq:cap-induced}
The density is largest under the charge and falls as $1/r^3$ far away (@fig:cap-induced). Integrate over rings of radius $r$ and area $2\pi r\,\mathrm{d}r$:
$$ \int_0^\infty \sigma\, 2\pi r\,\mathrm{d}r = -qa \int_0^\infty \frac{r\,\mathrm{d}r}{(r^2 + a^2)^{3/2}} = -qa\cdot\frac{1}{a} = -q . $$ {#eq:cap-induced-total}
The total induced charge is $-q$, the [image charge]{.idx}. Half of it is within $r = \sqrt{3}\,a$ of the foot.

::: figure fig:cap-induced {fig=e1-05-induced width=0.8}
The induced surface density of @eq:cap-induced against the distance $r$ from the foot of the charge, in units of the density under the charge, $q/(2\pi a^2)$. The dashed curve is the part of the induced charge inside the radius $r$. It reaches one half at $r = \sqrt{3}\,a$, where the density has fallen to one eighth.
:::

## The force on the charge

The induced charge pulls on $q$. Above the plane the field is the field of the pair, so the force is the force of the image, at the distance $2a$:
$$ F = \frac{kq^2}{(2a)^2} , $$ {#eq:cap-image-force}
toward the plane, for either sign of $q$. So the door pulls the balloon, whatever the sign of its charge.

::: example ex:cap-image-electron (The image force on an electron near a metal)
An electron is \qty{1.0}{nm} from the flat surface of a metal. Find the force on it, and the work needed to pull it far away.

With $a = \qty{1.0e-9}{m}$, @eq:cap-image-force gives $F = ke^2/(4a^2) = \qty{5.8e-11}{N}$, toward the metal. As the electron moves out, the image moves away too, so the force at the distance $x$ is $ke^2/(4x^2)$. The work against it from $a$ to far away is
$$ W = \int_a^\infty \frac{ke^2}{4x^2}\,\mathrm{d}x = \frac{ke^2}{4a} = \qty{5.8e-20}{J} = \qty{0.36}{eV} . $$
The energy needed to pull an electron out of a metal, the [work function]{.idx}, is \qty{4.55}{eV} for tungsten and \qty{4.65}{eV} for copper [@michaelson1977]. At \qty{0.1}{nm}, the size of an atom, the image term is ten times larger, \qty{3.6}{eV}. So the [image force]{.idx} gives a large part of the work function, but the model of a smooth flat metal fails at the scale of atoms.
:::

::: check chk:cap-images
1. A charge of \qty{+5.0}{nC} is \qty{2.0}{cm} above a grounded metal plane. Find the force on it.
2. For the charge of question 1, find the surface density at the foot of the charge.
3. For the charge of question 1, what part of the induced charge is within \qty{2.0}{cm} of the foot of the charge?
4. What is the total charge induced on the plane by a charge $-q$ above it?
:::
