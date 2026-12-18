---
title: Problems
---

Take $k = 8.99 \times 10^9\ \mathrm{N\,m^2/C^2}$, $e = 1.60 \times 10^{-19}\ \mathrm{C}$ and $g = 9.81\ \mathrm{m/s^2}$. Give each answer with the number of significant figures of the data.

## The field of point charges

::: exercise exr:efl-triangle {level=1 kind=computation}
Three charges sit on the corners of an equilateral triangle with sides of 10 cm, as @fig:efl-exr-triangle shows: $+2.0\ \mathrm{nC}$ at $A$ and at $B$, and $-2.0\ \mathrm{nC}$ at $C$. Find the size and the direction of the field at the centre $O$ of the triangle.
:::

::: figure fig:efl-exr-triangle {fig=e1-02-exr-triangle width=0.5}
Three charges on the corners of an equilateral triangle (@exr:efl-triangle).
:::

::: exercise exr:efl-null-point {level=2 kind=computation}
A charge $+4q$ is at $x = 0$ and a charge $-q$ at $x = 30\ \mathrm{cm}$. (a) Explain why the field cannot be zero at a point between the charges, or at a point off the $x$ axis. (b) Find the point where the field is zero.
:::

::: exercise exr:efl-electron-weight {level=1 kind=computation}
What field holds an electron at rest against its weight? Give its size and its direction, and compare it with the fair-weather field of about 100 N/C. What does the result tell you about gravity in the problems of this chapter?
:::

::: exercise exr:efl-balloon {level=1 kind=estimation}
You rub a balloon of radius 12 cm on your hair. Air breaks down when the field is about $3 \times 10^6\ \mathrm{N/C}$. Estimate the largest charge the balloon can hold before sparks jump from it, and the number of extra electrons on it. Treat the balloon as a point charge at its centre, as Chapter 3 justifies for a sphere.
:::

## Field lines

::: exercise exr:efl-read-map {level=1 kind=context}
@fig:efl-exr-read-map is a computed map of the field lines of two charges $A$ and $B$, drawn without their signs. (a) What are the signs of $A$ and $B$? (b) What is $q_A/q_B$? (c) On the line through the charges, where is the field zero? Give its distance from $B$ as a fraction of the distance $AB$.
:::

::: figure fig:efl-exr-read-map {fig=e1-02-exr-read-map width=0.8}
A computed field-line map of two charges $A$ and $B$, with the signs hidden (@exr:efl-read-map).
:::

## Dipoles

::: exercise exr:efl-water {level=1 kind=computation}
A water molecule has the dipole moment $p = 6.2 \times 10^{-30}\ \mathrm{C\,m}$. Use the far-field formulas to find its field 0.50 nm from its centre, on its axis and on its bisector. Is the distance large enough for the far-field formulas? Compare it with the distance $p/e$.
:::

::: exercise exr:efl-quadrupole {level=2 kind=derivation}
Put $+q$ at $z = d$, $-2q$ at $z = 0$ and $+q$ at $z = -d$. The net charge is zero, and so is the dipole moment, since the arrangement is two dipoles back to back. Show that far away on the $z$ axis, at $z \gg d$, the field is $E_z \approx 6kqd^2/z^4$. How does this field fall compared with the field of a point charge and of a dipole?
:::

## Continuous charge

::: exercise exr:efl-semicircle {level=2 kind=computation}
A thin plastic rod bent into a half circle of radius 5.0 cm carries 10 nC, spread evenly (@fig:efl-exr-semicircle). Find the field at the centre $O$ of the circle. Use the symmetry to find its direction first.
:::

::: figure fig:efl-exr-semicircle {fig=e1-02-exr-semicircle width=0.5}
A half circle of charge $Q$ and radius $R$, with its centre $O$ (@exr:efl-semicircle).
:::

::: exercise exr:efl-rod-axis {level=2 kind=computation}
A rod of length $L$ carries the charge $Q$, spread evenly. The point P is on the line of the rod, at the distance $a$ beyond one end (@fig:efl-exr-rod-axis). (a) Show that the field at P is $E = kQ/[a(a + L)]$. (b) Check the result for $a \gg L$. (c) Find $E$ for $L = 20\ \mathrm{cm}$, $Q = 10\ \mathrm{nC}$ and $a = 5.0\ \mathrm{cm}$, and compare it with the field of a point charge $Q$ at the middle of the rod.
:::

::: figure fig:efl-exr-rod-axis {fig=e1-02-exr-rod-axis width=0.8}
A charged rod of length $L$ and a point P on its line, at the distance $a$ beyond its end (@exr:efl-rod-axis).
:::

::: exercise exr:efl-ring-max {level=2 kind=derivation}
Show that the field @eq:efl-ring on the axis of a ring is largest at $z = R/\sqrt2$, and that its largest value is $2kQ/(3\sqrt3\,R^2)$.
:::

::: exercise exr:efl-rod-off-bisector {level=3 kind=derivation}
A straight rod with the line density $\lambda$ lies on the $y$ axis from $y_1$ to $y_2$. The point P is at $(x, 0)$ with $x > 0$, and $\theta_1$, $\theta_2$ are the angles from P to the two ends, measured from the $x$ axis, positive upward. Show that the field at P has the parts
$$ E_x = \frac{k\lambda}{x}\left(\sin\theta_2 - \sin\theta_1\right) , \qquad E_y = \frac{k\lambda}{x}\left(\cos\theta_2 - \cos\theta_1\right) . $$
Check that the result gives @eq:efl-rod on the bisector, and $2k\lambda/x$ for an infinite line.
:::
