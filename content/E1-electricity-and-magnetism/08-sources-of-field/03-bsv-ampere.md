---
title: Ampère's law
---

Walk once round a long wire with a current. Close to the wire the field is strong and the way round is short. Ten times farther out the field is ten times weaker, and the way round is ten times longer. So the field times the length of the way is the same for both walks. This is no accident of circles. It leads to a law for every closed curve, about the [line integral]{.idx} of $\mathbf{B}$ round it. The Biot-Savart law gives the field of any circuit, but the integral is often hard. With the new law you find some fields in a few lines, as with Gauss's law in Chapter 3. Gauss's law speaks about the flux through a closed surface, and for $\mathbf{B}$ this flux is always zero, as @sec:bsv-differential shows. That is why the new law speaks about a curve.

## Circulation

::: definition def:bsv-circulation (Circulation)
The **circulation** of a field $\mathbf{B}$ round a closed curve $C$ is the line integral
$$ \Gamma = \oint_C \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell} , $$ {#eq:bsv-circulation}
taken once round the curve in a chosen direction. The direction is part of the definition: the other direction gives $-\Gamma$.
:::

Cut the curve into small steps $\mathrm{d}\boldsymbol{\ell}$. Each step adds the part of $\mathbf{B}$ along the step, times its length. A field that runs along the curve gives a large circulation, and a field at right angles to the curve gives none. Math 3.0 computes line integrals of this kind in math3:N2, Chapter 12. In fluids, the [circulation]{.idx sub="in fluids"} of the velocity measures how much the fluid turns round the curve, and the name comes from there.

::: derivation der:bsv-ampere-wire (The circulation round a long wire)
A long straight wire carries the current $I$ out of the page. First take a circle of radius $r$ round the wire, counterclockwise. The field @eq:bsv-wire is along the circle at every point, with the constant size $\mu_0 I/(2\pi r)$, so
$$ \oint \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell} = \frac{\mu_0 I}{2\pi r}\,2\pi r = \mu_0 I . $$
The radius has gone. Now take any closed curve in the plane round the wire, as in @fig:bsv-amperian-wire (a). Use polar coordinates $(r, \phi)$ with the wire at the origin. A step $\mathrm{d}\boldsymbol{\ell}$ has a part $\mathrm{d}r$ along $\hat{\mathbf{r}}$ and a part $r\,\mathrm{d}\phi$ along $\hat{\boldsymbol{\phi}}$. The field has only a $\hat{\boldsymbol{\phi}}$ part, so
$$ \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell} = \frac{\mu_0 I}{2\pi r}\,r\,\mathrm{d}\phi = \frac{\mu_0 I}{2\pi}\,\mathrm{d}\phi . $$
Each step gives $\mu_0 I/(2\pi)$ times the angle that it turns round the wire. Once round the wire, the angles add to $2\pi$, and the circulation is $\mu_0 I$ again. For a curve that does not go round the wire, (b), the angle turns forward and back by the same amount and adds to zero. So the circulation is zero.
:::

::: figure fig:bsv-amperian-wire {fig=e1-08-amperian-wire width=1}
(a) A long wire with the current out of the page, a circle round it, and a closed curve of any shape round it. A step $\mathrm{d}\boldsymbol{\ell}$ of the curve is seen from the wire under the angle $\mathrm{d}\phi$, and only its part $r\,\mathrm{d}\phi$ along the field counts. (b) A curve that does not go round the wire: the steps on its near side and its far side are seen under the same angles, with opposite signs.
:::

This is the same trick as the solid angle in Chapter 3. There the flux of a point charge through a patch depended only on the solid angle of the patch. Here the circulation of the field of a wire along a step depends only on the plane angle of the step. A curve that is not in a plane gives the same result, because the part of a step along the wire does not count. Many wires make the sum of their fields, so their circulations add. This is the law of this section.

## The law

::: law law:bsv-ampere (Ampère's law) {evidence=xp:bsv-current-balance}
For steady currents, the circulation of the magnetic field round any closed curve $C$ is $\mu_0$ times the current through any surface bounded by $C$:
$$ \oint_C \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell} = \mu_0 I_\text{enc} . $$ {#eq:bsv-ampere}
The current $I_\text{enc}$ counts as positive when it flows in the direction of the thumb of the right hand whose fingers curl along $C$, and as negative in the other direction.
:::

This is **Ampère's law**. [Ampère]{.idx key="Ampère, André-Marie"} did not write the law in this form. It carries his name because it follows from his work on the forces between currents [@ampere1826]. Read it as you read Gauss's law. On the left is the total field, from all currents, inside the curve and outside it. On the right is only the current that passes through the curve. A current outside the curve changes the field on the curve, but not the circulation. @fig:bsv-enclosed shows four wires and one curve: only the wires that the curve goes round count, each with its sign.

::: figure fig:bsv-enclosed {fig=e1-08-enclosed width=0.9 interactive=ampere-loop}
Four long wires seen end on, with the currents $I_1 = \qty{2}{A}$ and $I_2 = \qty{3}{A}$ out of the page, $I_3 = \qty{1}{A}$ into the page and $I_4 = \qty{5}{A}$ out of the page, and a closed curve $C$, taken counterclockwise. The curve goes round the first three wires, so $I_\text{enc} = 2 + 3 - 1 = \qty{4}{A}$. The wire with $I_4$ changes the field on the curve but not the circulation. On the site you drag the curve, and the circulation, summed step by step, changes only when a wire crosses it.
:::

Two words of care. First, "steady" matters. The law in this form holds when no charge collects anywhere, so that every current flows in a closed circuit. A capacitor that charges breaks this, and Chapter 12 adds the missing term. Second, the surface can be any surface with the curve $C$ as its edge, a flat one or a curved one like a bag. For steady currents, all of them carry the same current, because the current that enters the space between two such surfaces must leave it.

## Using the law

Ampère's law is true for every curve, but it gives the field only when you can choose a curve on which $B$ is constant in size and runs along the curve, or is at right angles to it. Such a curve is an **Amperian loop**. Then $\oint \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell}$ is $B$ times the length of the parts along the field, and you solve for $B$. You need a symmetry to find the loop, as you needed one to find a Gaussian surface. The long wire is the first case: the symmetry says that $B$ goes round the wire with a size that depends only on $r$, the circle is the loop, and $B\,2\pi r = \mu_0 I$ gives @eq:bsv-wire in one line.

::: derivation der:bsv-thick-wire (The field inside and outside a thick wire)
A long straight wire of radius $a$ carries the current $I$, spread uniformly over its cross-section, so that the current density is $J = I/(\pi a^2)$. By symmetry, the field lines are circles round the axis, and $B$ depends only on $r$. Take a circle of radius $r$ as the loop. Outside the wire, $r \ge a$, the loop goes round the whole current, and $B = \mu_0 I/(2\pi r)$, as for a thin wire. Inside, $r < a$, the loop goes round only the current in the disc of radius $r$, $I_\text{enc} = I r^2/a^2$. So
$$ B\,2\pi r = \mu_0 I\,\frac{r^2}{a^2}, \qquad B = \frac{\mu_0 I r}{2\pi a^2} \quad (r < a) . $$ {#eq:bsv-thick-wire}
:::

The field grows linearly from zero on the axis to its largest value $\mu_0 I/(2\pi a)$ at the surface, and then falls as $1/r$, @fig:bsv-thick-wire. Compare the field of a charged ball in Chapter 3. It also grows linearly inside and falls outside, but as $1/r^2$.

::: figure fig:bsv-thick-wire {fig=e1-08-thick-wire width=1}
(a) A thick wire of radius $a$ in cross-section, with the current out of the page spread over it, and two Amperian loops: one inside, which goes round only the shaded part of the current, and one outside. (b) The field against $r/a$, in units of $\mu_0 I/(2\pi a)$: linear inside, $1/r$ outside, largest at the surface.
:::

::: example ex:bsv-thick-wire (A copper wire)
A copper wire of radius \qty{1.0}{mm} carries \qty{10}{A}. Find the field at its surface, and at half the radius.

*Solution.* At the surface, by @eq:bsv-wire with $r = a$,
$$ B = \frac{\mu_0 I}{2\pi a} = \frac{\const{mu_0} \times \qty{10}{A}}{2\pi \times \qty{1.0e-3}{m}} = \qty{2.0e-3}{T} . $$
At $r = a/2$, @eq:bsv-thick-wire gives half of this, $\qty{1.0}{mT}$.

*Check.* $\qty{2}{mT}$ is 40 times the field of the Earth, at the surface of an ordinary wire of a house. The field falls fast with distance: at \qty{5}{cm} it is $\qty{40}{\mu T}$, as in @ex:bsv-wire-compass.
:::

## The solenoid

A **solenoid** is a long coil, a wire wound in a helix on a cylinder. Let it have $n$ turns on each metre, and the current $I$. When the turns are close together, the current is like a sheet of current that goes round the cylinder. @fig:bsv-solenoid shows the field lines of a solenoid of finite length, computed from the Biot-Savart law with @eq:bsv-loop-axis and its off-axis form. Inside, far from the ends, the lines are straight, parallel and evenly spaced: the field is uniform. Outside, it is weak.

::: figure fig:bsv-solenoid {fig=e1-08-solenoid width=1}
(a) A solenoid of length $8R$ with 40 turns, cut along its axis, with field lines computed from the Biot-Savart law. Inside, the lines are nearly uniform. Outside, they spread over a large space, and the field is weak. (b) The middle of a long solenoid and a rectangular Amperian loop $abcd$, with the side $ab$ of length $h$ inside and the side $cd$ outside.
:::

::: derivation der:bsv-solenoid (The field inside a long solenoid)
Take a solenoid so long that we can treat it as infinite. By symmetry the field is along the axis, and its size depends only on the distance from the axis. First take a rectangular loop outside the solenoid, with two sides parallel to the axis at different distances. No current goes through it, and the two short sides are at right angles to the field, so the field is the same on the two long sides. The field outside is the same at every distance. Far away it must go to zero, so it is zero everywhere outside. Now take the loop $abcd$ of @fig:bsv-solenoid (b), with the side $ab$ of length $h$ inside. Only $ab$ adds to the circulation: $cd$ is outside, where $B = 0$, and $bc$ and $da$ are at right angles to $\mathbf{B}$ inside and have no field outside. The loop goes round $nh$ turns, each with the current $I$:
$$ B h = \mu_0 n h I, \qquad B = \mu_0 n I . $$ {#eq:bsv-solenoid}
The side $ab$ can be at any distance from the axis, so the field is the same at every point inside.
:::

The field inside a long [solenoid]{.idx sub="field inside"} depends on the turns per metre and on the current, and not on the radius. A thin solenoid and a wide solenoid with the same $n$ and $I$ have the same field. That answers the second question of @fig:bsv-predict. A wide solenoid has longer turns and needs more wire, but each turn is farther from the centre, and the two effects cancel. The field of a coil whose turns sit at one place, @eq:bsv-loop-centre, does fall with the radius. For the solenoid the length is fixed, not the place.

::: example ex:bsv-solenoid (A laboratory solenoid)
A solenoid has 1000 turns on each metre and carries \qty{2.0}{A}. Find the field inside.

*Solution.* By @eq:bsv-solenoid,
$$ B = \mu_0 n I = \const{mu_0} \times \qty{1000}{1/m} \times \qty{2.0}{A} = \qty{2.5e-3}{T} . $$

*Check.* 1000 turns on a metre means turns of wire about \qty{1}{mm} thick, side by side. A field of \qty{2.5}{mT} is about 50 times the field of the Earth. For a field of \qty{1}{T} the same solenoid would need \qty{800}{A}, and the wire would melt. Strong magnets use many layers of turns, iron (Chapter 9), or wires that [superconduct]{.idx key="superconducting magnet"}.
:::

A real solenoid has ends. @fig:bsv-solenoid-axis shows the field on the axis of a solenoid of length $L$ and radius $R$, as the sum of @eq:bsv-loop-axis over its turns. At the centre it is close to $\mu_0 n I$ when $L$ is a few times $R$. At each end it is half of that, because the solenoid looks infinite to one side only: the field at an end is half the field of a solenoid that goes on to both sides.

::: figure fig:bsv-solenoid-axis {fig=e1-08-solenoid-axis width=0.9 interactive=loop-solenoid}
The field on the axis of a solenoid of radius $R$ and length $L$, in units of $\mu_0 n I$, against $z/L$, for $L = R$, $L = 4R$ and $L = 20R$. The longer the solenoid, the flatter the field inside, and the nearer to $\mu_0 n I$. At the ends, $z = \pm L/2$, the field is close to one half. On the site a slider adds turns and stretches the coil from one loop to a long solenoid.
:::

## The toroid

A **toroid** is a solenoid bent into a ring, so that it has no ends: a wire wound with $N$ turns round a ring of any cross-section, @fig:bsv-toroid. By symmetry, the field lines are circles round the axis of the ring. Take a circle of radius $r$ about that axis as the loop. Inside the ring, the loop goes round all $N$ turns, each with the current $I$ through it in the same direction:
$$ B\,2\pi r = \mu_0 N I, \qquad B = \frac{\mu_0 N I}{2\pi r} . $$ {#eq:bsv-toroid}
A loop outside the ring, either in the hole or beyond the outer edge, has zero net current through it. In the hole no current passes, and beyond the outer edge every turn passes once up and once down. So the field outside a [toroid]{.idx sub="field outside"} is zero.

::: figure fig:bsv-toroid {fig=e1-08-toroid width=1}
(a) A toroid of $N$ turns seen from above, with an Amperian circle of radius $r$ inside the ring and two outside it. (b) The field against $r$: zero in the hole, $\mu_0 N I/(2\pi r)$ inside the ring from the inner radius $a$ to the outer radius $b$, and zero outside.
:::

The field of a toroid is not uniform: it falls as $1/r$ from the inner edge to the outer edge. When the ring is thin, $b - a \ll a$, the field is nearly uniform, and with $n = N/(2\pi r)$ turns per metre it is $\mu_0 n I$, the field of the solenoid. A toroid keeps all its field inside the ring, which makes it useful in transformers and in devices that must not disturb their neighbours.

## Where symmetry fails

Ampère's law holds for every steady current, but it gives the field only with a symmetry. @fig:bsv-symmetry-fails shows two cases where it fails. For a single circular loop, the circulation round a circle through the loop is $\mu_0 I$, but $B$ changes in size and direction along every curve you can draw, so you cannot take it out of the integral. For a short straight piece of wire, the law in the form @eq:bsv-ampere does not even apply, because the current of a piece of wire does not close, and different surfaces with the same edge carry different currents. In both cases you go back to the Biot-Savart law, @eq:bsv-finite-wire and @eq:bsv-loop-axis.

::: figure fig:bsv-symmetry-fails {fig=e1-08-symmetry-fails width=1}
(a) A loop of current, cut through its axis, with the field lines and a circular curve $C$ round one side of the wire. The circulation is $\mu_0 I$, but the field changes in size along $C$: the arrows show $\mathbf{B}$ at points of $C$. (b) A short piece of wire, with a flat surface and a bag-like surface on the same edge. The current passes through the flat one only, so @eq:bsv-ampere gives two answers. The law needs a closed circuit.
:::

::: check chk:bsv-ampere
1. A closed curve goes round a wire with \qty{5.0}{A} up and a wire with \qty{2.0}{A} down. What is the circulation of $\mathbf{B}$ round the curve?
2. The circulation of $\mathbf{B}$ round a curve is zero. Is $\mathbf{B}$ zero on the curve? Give an example.
3. You double the radius of a long solenoid and keep $n$ and $I$. What happens to the field inside?
4. Inside a thick wire with a uniform current, where is the field largest?
:::
