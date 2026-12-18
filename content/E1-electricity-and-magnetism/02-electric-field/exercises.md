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

## Charges in a field

::: exercise exr:efl-electron-proton {level=1 kind=computation}
An electron and a proton start at rest in a uniform field of $1.0 \times 10^3\ \mathrm{N/C}$. (a) Find the acceleration of each. (b) How long does each take to move 1.0 cm? (c) Show that the ratio of the two times is $\sqrt{m_p/m_e}$.
:::

::: exercise exr:efl-crt-design {level=1 kind=computation}
In the tube of @ex:efl-crt, what field between the plates puts the spot 3.0 cm from the axis? Which other change to the tube would give the same result with the old field?
:::

::: exercise exr:efl-inkjet {level=2 kind=context}
A continuous ink-jet printer makes drops of ink 60 µm across, with the density of water, that fly at 20 m/s. A drop gets the charge $1.5 \times 10^{-13}\ \mathrm{C}$ and passes between plates 1.0 cm long with the field $1.0 \times 10^6\ \mathrm{N/C}$ between them. The paper is 1.0 cm beyond the plates (@fig:efl-exr-inkjet). (a) How many extra electrons, or missing electrons, does the drop carry? (b) How far from its straight path does the drop land? (c) How far does the drop fall under gravity on its way to the paper? Does gravity matter?
:::

::: figure fig:efl-exr-inkjet {fig=e1-02-exr-inkjet width=0.8}
Charged ink drops bend between two plates and land on the paper (@exr:efl-inkjet). Not to scale.
:::

::: exercise exr:efl-thomson {level=2 kind=data}
The file `data/E1/thomson1897/extract/electric.csv` holds Thomson's table for the electric method [@thomson1897]. The plates were $l = 5\ \mathrm{cm}$ long. For each run the table gives the angle $\theta$ in radians, the magnetic field $H$ in gauss and the electric field $F$ in his units:

| Gas | air | air | air | hydrogen | carbon dioxide | air | air |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\theta$ | 8/110 | 9.5/110 | 13/110 | 9/110 | 11/110 | 6/110 | 7/110 |
| $H$ (gauss) | 5.5 | 5.4 | 6.6 | 6.3 | 6.9 | 5.0 | 3.6 |
| $F$ ($10^{10}$ units) | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.8 | 1.0 |

One gauss gives $B = 10^{-4}\ \mathrm{T}$, and one unit of $F$ is $10^{-6}\ \mathrm{N/C}$. (a) Find $v$ and $m/e$ in SI units for each run with $v = E/B$ and @eq:efl-thomson. (b) Find the mean of $m/e$, the standard deviation and the standard error of the mean. (c) Compare the mean with the modern value $5.686 \times 10^{-12}\ \mathrm{kg/C}$. Is the difference explained by the scatter, or is it a systematic error?
:::

## A dipole in a field

::: exercise exr:efl-dipole-flip {level=1 kind=computation}
A molecule has the dipole moment $p = 5.0 \times 10^{-30}\ \mathrm{C\,m}$. (a) Find the torque on it and its energy when it is at $45^\circ$ to a field of $2.0 \times 10^6\ \mathrm{N/C}$. (b) What work turns it from along the field to against it? (c) In what field is this work equal to $k_B T = 4.1 \times 10^{-21}\ \mathrm{J}$? Can a field in air reach this value?
:::

::: exercise exr:efl-dipole-oscillation {level=3 kind=derivation}
Two small balls of mass $m$, with the charges $+q$ and $-q$, sit at the ends of a light rod of length $d$. The rod lies on a smooth horizontal table and turns about a pin through its middle, in a uniform horizontal field $\mathbf{E}$ (@fig:efl-exr-dipole-oscillation). (a) Show that after a small turn from the line of $\mathbf{E}$, the angle obeys $\ddot\theta = -\omega^2\theta$, with $\omega^2 = pE/I$, and find $I$. (b) Find the period for $m = 1.0\ \mathrm{g}$, $q = 10\ \mathrm{nC}$, $d = 10\ \mathrm{cm}$ and $E = 1.0 \times 10^5\ \mathrm{N/C}$. (c) How could you use the period to measure an unknown field?
:::

::: figure fig:efl-exr-dipole-oscillation {fig=e1-02-exr-dipole-oscillation width=0.5}
A dumbbell with the charges $\pm q$ turns about its middle in a uniform field (@exr:efl-dipole-oscillation).
:::

## The lab

::: exercise exr:efl-can-result {level=2 kind=data}
Use the result of @lab:efl-can-meter: your own readings, or the simulated ones of @sec:efl-field-meter-lab. (a) From the reading $\theta = 20^\circ$ at $r = 20\ \mathrm{cm}$ and @eq:efl-can-meter, find the field at the can. (b) The fit showed that the field falls as $1/r^2$, as the field of a point charge does. Find the charge on the balloon, and the number of extra electrons on it. (c) Compare the charge with the charge of $0.33\ \mu\mathrm{C}$ that the balloon lab of Chapter 1 found.
:::
