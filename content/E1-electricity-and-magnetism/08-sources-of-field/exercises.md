---
title: Exercises
---

::: exercise exr:bsv-wire-distance {level=1 kind=computation}
A long straight wire carries \qty{15}{A}. At what distance from the wire is its field equal to \qty{50}{\micro T}, about the field of the Earth? At what distance is it one percent of that?
:::

::: exercise exr:bsv-solenoid-design {level=1 kind=computation}
You wind 1200 turns on a tube \qty{30}{cm} long and \qty{4.0}{cm} across. What current gives a field of \qty{10}{mT} near the middle? How much wire do you need?
:::

::: exercise exr:bsv-toroid {level=1 kind=computation}
A toroid has 500 turns on a ring with the inner radius \qty{10}{cm} and the outer radius \qty{12}{cm}, and carries \qty{2.0}{A}. Find the field at the inner edge and at the outer edge of the ring, inside the turns. By what percentage does the field change across the ring?
:::

::: exercise exr:bsv-curl-check {level=1 kind=computation}
In a region the magnetic field is $\mathbf{B} = c\,(0, x, 0)$ with $c = \qty{1.0}{T/m}$. Find the current density that makes it. Find the divergence of $\mathbf{B}$ too.
:::

::: exercise exr:bsv-not-a-field {level=1 kind=context}
Which of these fields can be a magnetic field? For each one that can, find the current density that it needs. Here $c$ is a constant. (a) $c\,(x, -y, 0)$. (b) $c\,(x, y, 0)$. (c) $c\,(-y, x, 0)$. (d) $c\,(y, 0, z)$.
:::

::: exercise exr:bsv-hairpin {level=2 kind=derivation}
A long wire is bent into a hairpin: two long straight parallel parts joined by a half circle of radius $R$, @fig:bsv-exr-hairpin. It carries the current $I$. (a) Show that the field at the centre C of the half circle is $\frac{\mu_0 I}{4R}\left(1 + \frac{2}{\pi}\right)$, and give its direction. (b) Take $R = \qty{2.0}{cm}$ and $I = \qty{5.0}{A}$.
:::

::: figure fig:bsv-exr-hairpin {fig=e1-08-exr-hairpin width=0.6}
A hairpin of wire: two long straight parts and a half circle of radius $R$ round the point C.
:::

::: exercise exr:bsv-square-loop {level=2 kind=computation}
A square loop of side $a = \qty{10}{cm}$ carries \qty{1.0}{A}, @fig:bsv-exr-square-loop. Use @eq:bsv-finite-wire for each side to find the field at the centre. Compare it with the field at the centre of a circular loop that just fits inside the square, and of one that just goes round it.
:::

::: figure fig:bsv-exr-square-loop {fig=e1-08-exr-square-loop width=0.55}
A square loop of side $a$, with the circle inside it and the circle round it.
:::

::: exercise exr:bsv-two-wires {level=2 kind=computation}
Two long parallel wires are \qty{10}{cm} apart and carry \qty{10}{A} each in opposite directions, @fig:bsv-exr-two-wires. Find the size and direction of the field at the point M halfway between them, and at the point P that is \qty{10}{cm} from both wires.
:::

::: figure fig:bsv-exr-two-wires {fig=e1-08-exr-two-wires width=0.6}
Two wires seen end on, with opposite currents, the midpoint M and the point P at the corner of an equal-sided triangle.
:::

::: exercise exr:bsv-ampere-balance {level=2 kind=computation}
In a simple version of the old definition of the ampere, two straight wires \qty{0.50}{m} long are held parallel, \qty{1.0}{cm} apart, and carry the same current. A balance shows that they pull on each other with \qty{0.50}{mN}. Find the current. Treat the wires as long, and say whether that makes your answer too large or too small.
:::

::: exercise exr:bsv-coax {level=2 kind=derivation}
A coaxial cable has an inner wire of radius $a = \qty{0.50}{mm}$ that carries the current $I = \qty{2.0}{A}$, spread evenly, and a thin outer tube of radius $b = \qty{3.0}{mm}$ that carries the same current back, @fig:bsv-exr-coax. Use Ampère's law to find the field at all distances $r$ from the axis. Draw $B$ against $r$, and find it at $r = \qty{2.0}{mm}$ and $r = \qty{5.0}{mm}$.
:::

::: figure fig:bsv-exr-coax {fig=e1-08-exr-coax width=0.55}
A coaxial cable in cross-section: an inner wire with the current out of the page and an outer tube with the current into the page.
:::

::: exercise exr:bsv-sheet {level=2 kind=derivation}
A large flat sheet in the plane $z = 0$ carries a current along $+x$, with the current $K$ on each metre of width, @fig:bsv-exr-sheet. (a) Use symmetry and a rectangular Amperian loop to show that $B = \mu_0 K/2$ on each side, parallel to the sheet and opposite on the two sides. (b) A second sheet at $z = d$ carries the current $K$ along $-x$. Find the field between the sheets and outside them. (c) How is this pair of sheets like a solenoid?
:::

::: figure fig:bsv-exr-sheet {fig=e1-08-exr-sheet width=0.6}
A sheet of current seen edge on, with the current out of the page, and a rectangular loop that crosses it.
:::

::: exercise exr:bsv-earth-dipole {level=2 kind=estimation}
At the magnetic poles the field of the Earth is about \qty{60}{\micro T}. Treat the Earth as a magnetic dipole at its centre and use @eq:bsv-dipole-axis to find its moment. If the field came from one loop of current at the edge of the core, of radius \qty{3500}{km}, how large would the current be?
:::

::: exercise exr:bsv-cable {level=2 kind=estimation}
A cable of a lamp has two wires \qty{5}{mm} apart, which carry \qty{10}{A} to the lamp and back. Estimate the field at \qty{5}{cm} from the cable, in the plane of the two wires. Compare it with the field of one wire with \qty{10}{A} at the same distance. Why do cables carry the current there and back side by side?
:::

::: exercise exr:bsv-loop-axis-max {level=3 kind=derivation}
The field on the axis of a loop, @eq:bsv-loop-axis, is largest at the centre and falls to both sides. (a) Show that it changes fastest with $z$ at $z = \pm R/2$. (b) At these two points the second derivative $\mathrm{d}^2B_z/\mathrm{d}z^2$ is zero. Two equal coaxial loops a distance $R$ apart carry the same current in the same direction. Explain with (b) why their total field is very flat near the midpoint. (c) Expand the total field about the midpoint to the order $z^4$ and estimate how far from the midpoint it stays within one percent of its value there.
:::
