---
title: The magnetic field and the Lorentz force
---

People knew magnets more than two thousand years before they knew the electron. A piece of the mineral [magnetite]{.idx} pulls on iron. A needle of steel that touches it becomes a magnet too, and a magnet needle that can turn freely points north and south. This is the [compass]{.idx}, used at sea since about the twelfth century. This section starts from magnets and compasses, and then gives the definition of the magnetic field by its force on a moving charge.

## Magnets and compasses

Each magnet has two ends where its pull on iron is strongest, its poles. Hang a bar magnet from a thread and it turns until one end points north. That end is the north pole N of the magnet, and the other end is the south pole S. Bring two magnets near each other and you find the rule of the poles: two north poles push apart, two south poles push apart, and a north pole and a south pole pull together. This is like the rule for electric charges, but there is one large difference. You cannot get a single north pole. Break a bar magnet in two, and each half has a north pole and a south pole. Break the halves again, and the same happens, down to single atoms. Nobody has ever found a single magnetic pole, a magnetic monopole, although physicists have looked for it with great care. Chapter 8 writes this fact as a law.

A compass needle is a small magnet that can turn. Near a magnet it turns until its north end points away from the north pole of the magnet and toward its south pole. So the compass shows a direction at each point near the magnet. Iron filings show the same directions all at once: each filing becomes a small magnet, and it lines up like a small compass. @fig:mag-bar-magnet shows the pattern. It is like the pattern of the field lines of an electric dipole (@sec:efl-dipole), and that is not an accident. We call the thing that the compass shows the magnetic field, $\mathbf{B}$. At each point its direction is the direction in which the north end of a small compass needle points.

::: figure fig:mag-bar-magnet {fig=e1-07-bar-magnet width=1}
(a) Iron filings on a card above a bar magnet line up along short curves, drawn here as short strokes. (b) The field lines of the same magnet, computed. Outside the magnet they leave the north pole N and enter the south pole S. Inside, they go on from S back to N, so each line is a closed loop. The lines are close together near the poles, where the field is strong. Small compass needles show the direction of $\mathbf{B}$ at four points.
:::

Field lines of $\mathbf{B}$ follow the same rules as the lines of $\mathbf{E}$: the field is tangent to the line at each point, and the lines are close together where the field is strong. But a line of $\mathbf{E}$ starts on a positive charge and ends on a negative charge, and a line of $\mathbf{B}$ has no start and no end. With no single poles, there is nowhere for a line to end.

[Oersted's experiment]{.idx} showed that a current also makes a magnetic field. The needle in @fig:mag-opening turns, so the wire makes a field at the needle. Chapter 8 computes the fields of currents. Chapter 9 shows that the field of a bar magnet is of the same kind: its atoms hold small currents of the electrons, and the needle feels their sum. In this chapter we take the field as given, made by magnets or by currents, and ask what it does.

## The force on a moving charge

We defined the electric field by the force on a test charge at rest. Try the same with a magnet: put a charged balloon between the poles of a strong one. It is pulled a little toward the poles, as toward a wall, but by an electric force. The magnetic field does not push it, because a charge at rest feels no magnetic force. Now let the charge move. The beam of electrons in a [cathode-ray tube]{.idx} bends when a magnet comes near, so a moving charge does feel a force. Experiments with beams of charges give four facts about this force.

1. Its size is in proportion to the charge $q$ and to the speed $v$. A charge at rest feels no magnetic force.
2. It is zero when the charge moves along the field, in the direction of $\mathbf{B}$ or against it.
3. When the velocity makes the angle $\theta$ with the field, its size is in proportion to $\sin\theta$ (@fig:mag-force-angle). It is largest when the charge moves at a right angle to the field.
4. Its direction is at a right angle to the velocity and at a right angle to the field. It reverses when the charge changes sign.

::: figure fig:mag-force-angle {fig=e1-07-force-angle width=0.9}
The size of the magnetic force for one speed and seven directions. (a) A positive charge in a uniform field $\mathbf{B}$ toward the right, with velocities of the same size at the angles $\theta$ from $0^\circ$ to $180^\circ$ from $\mathbf{B}$, in steps of $30^\circ$. The circle with a cross at the tip of each velocity shows the force on the charge, into the page, and the size of the circle shows the size of the force. (b) $F/(|q|vB) = \sin\theta$, with the seven directions of (a) as dots. The force is zero along $\mathbf{B}$ and against it, and largest at a right angle to it.
:::

A product of two vectors with all these properties is the cross product (math3:A1, Chapter 1). Its size is $vB\sin\theta$, it is at a right angle to both factors, and it is zero for parallel vectors. So the force is $q$ times the cross product of $\mathbf{v}$ and $\mathbf{B}$, and this gives the definition of $\mathbf{B}$.

::: definition def:mag-field (Magnetic field)
The **magnetic field** $\mathbf{B}$ at a point is the vector for which a charge $q$ that moves through the point with the velocity $\mathbf{v}$ feels the force
$$ \mathbf{F} = q\,\mathbf{v}\times\mathbf{B} . $$ {#eq:mag-force}
Its size is
$$ F = |q|\,vB\sin\theta , $$ {#eq:mag-force-size}
where $\theta$ is the angle between $\mathbf{v}$ and $\mathbf{B}$.
:::

To measure $\mathbf{B}$ at a point, send test charges through the point in many directions. The direction in which the force is zero is the line of $\mathbf{B}$. A charge that moves at a right angle to that line feels the largest force, $F = |q|vB$, which gives $B$. The sign of the force on a positive charge then fixes which way along the line $\mathbf{B}$ points. This direction agrees with the direction of the north end of a compass needle.

The direction of $\mathbf{v}\times\mathbf{B}$ follows from the [right-hand rule]{.idx} (@fig:mag-right-hand), as for the torque $\mathbf{r}\times\mathbf{F}$ in @fig:torque-cross-product. Point the fingers of your right hand along $\mathbf{v}$, and bend them toward $\mathbf{B}$ through the smaller angle. The thumb then points along $\mathbf{v}\times\mathbf{B}$. This is the direction of the force on a positive charge. On a negative charge the force points the other way (@fig:mag-force-signs). In components, with $\mathbf{v} = (v_x, v_y, v_z)$ and $\mathbf{B} = (B_x, B_y, B_z)$,
$$ \mathbf{v}\times\mathbf{B} = (v_yB_z - v_zB_y,\ v_zB_x - v_xB_z,\ v_xB_y - v_yB_x) . $$

::: figure fig:mag-right-hand {fig=e1-07-right-hand width=0.8 interactive=lorentz-force-3d}
The force on a positive charge, in three dimensions. The velocity $\mathbf{v}$ and the field $\mathbf{B}$ make the angle $\theta$ and lie in the shaded plane. The force $\mathbf{F} = q\mathbf{v}\times\mathbf{B}$ stands at a right angle to that plane, on the side that the right-hand rule gives: fingers along $\mathbf{v}$, bent toward $\mathbf{B}$, thumb along $\mathbf{F}$.
:::

::: figure fig:mag-force-signs {fig=e1-07-force-signs width=0.9}
A uniform field points into the page (crosses). (a) A positive charge moves to the right and feels a force toward the top of the page. (b) A negative charge with the same velocity feels a force of the same size toward the bottom. (c) A charge that moves along the field feels no force, and (d) a charge at rest feels no force.
:::

## The tesla

From @eq:mag-force-size, the unit of $B$ is a newton per coulomb and per metre per second. This unit is the **tesla**, named after the engineer [Nikola Tesla]{.idx key="Tesla, Nikola"}:
$$ \qty{1}{T} = \qty{1}{N s/(C m)} = \qty{1}{N/(A m)} . $$ {#eq:mag-tesla}
The second form uses the ampere, $\qty{1}{A} = \qty{1}{C/s}$ (Chapter 6). A charge of one coulomb that moves at one metre per second at a right angle to a field of one tesla feels a force of one newton. An older unit, still common, is the gauss: $\qty{1}{G} = \qty{1e-4}{T}$.

One tesla is a strong field. The [field of the Earth]{.idx key="magnetic field!of the Earth"} at its surface is between $\qty{25}{\mu T}$ and $\qty{65}{\mu T}$, depending on the place. A magnet on a refrigerator has some millitesla at its surface, and a small [neodymium magnet]{.idx} about $\qty{0.5}{T}$. The magnet of a hospital scanner for [magnetic resonance imaging]{.idx} has $\qty{1.5}{T}$ or $\qty{3}{T}$. The strongest steady fields made in a laboratory are near $\qty{45}{T}$. Some neutron stars have $\qty{1e8}{T}$ and more. @fig:mag-field-ladder shows these fields on one scale.

::: figure fig:mag-field-ladder {fig=e1-07-field-ladder width=0.9}
Magnetic fields on a scale of powers of ten, in tesla. The values are typical sizes, not exact. From the bottom: the field of the human heart at the chest, the field of the Earth, and a refrigerator magnet and a neodymium magnet at their surfaces. Above them are a scanner for magnetic resonance imaging, the strongest steady field of a laboratory, and the fields of neutron stars.
:::

::: example ex:mag-proton-earth (A fast proton in the field of the Earth)
Near the equator the field of the Earth is about $\qty{30}{\mu T}$, horizontal and toward the north. A proton from the Sun moves toward the east with the speed $v = \qty{1.0e7}{m/s}$. Find the size and the direction of the magnetic force on it, and compare it with its weight.

Take $x$ to the east, $y$ to the north and $z$ up. The velocity is along $x$ and the field along $y$, so $\theta = 90^\circ$ and $\mathbf{v}\times\mathbf{B}$ points along $\hat{\mathbf{x}}\times\hat{\mathbf{y}} = \hat{\mathbf{z}}$, straight up. With $B = \qty{30}{\mu T}$ the size of the force is
$$ F = evB = \const[4]{e} \times \qty{1.0e7}{m/s} \times \qty{30e-6}{T} = \qty{4.8e-17}{N} . $$
The weight of the proton is $F_\mathrm{g} = m_\mathrm{p}g = \const[4]{m_p} \times \const{g} = \qty{1.64e-26}{N}$. The ratio is $F/F_\mathrm{g} = \qty{2.9e9}{}$. Next to the magnetic force on this proton, its weight plays no part.
:::

::: example ex:mag-electron-components (A force from components)
An electron moves with the velocity $v_x = \qty{2.0e6}{m/s}$ along $x$ through the field with the components $B_y = \qty{0.30}{T}$ and $B_z = \qty{0.40}{T}$. Find the force on it.

The charge is $-e$. With $v_y = v_z = 0$ and $B_x = 0$, the cross product is $\mathbf{v}\times\mathbf{B} = (0,\ -v_xB_z,\ v_xB_y)$. Multiply by $-e$:
$$ F_y = e v_x B_z = \qty{1.28e-13}{N} , \qquad F_z = -e v_x B_y = \qty{-9.6e-14}{N} . $$
The size of the force is $F = \sqrt{F_y^2 + F_z^2} = \qty{1.60e-13}{N}$. The size of the field is $\qty{0.50}{T}$, and $\mathbf{v}$ is at a right angle to it, so @eq:mag-force-size gives the same size: $e \times \qty{2.0e6}{m/s} \times \qty{0.50}{T} = \qty{1.60e-13}{N}$. The force has no $x$ component: it is at a right angle to $\mathbf{v}$. Check that it is at a right angle to $\mathbf{B}$ too: $F_yB_y + F_zB_z = 0$.
:::

## The magnetic force does no work

Can a magnet make a charge go faster? The magnetic force is always at a right angle to the velocity, and this one fact gives the answer.

::: derivation der:mag-no-work (The magnetic force does no work)
The power of a force $\mathbf{F}$ on a body with the velocity $\mathbf{v}$ is $P = \mathbf{F}\cdot\mathbf{v}$ (@eq:power-force-velocity). For the magnetic force,
$$ P = q\,(\mathbf{v}\times\mathbf{B})\cdot\mathbf{v} = 0 , $$ {#eq:mag-no-work}
because $\mathbf{v}\times\mathbf{B}$ is at a right angle to $\mathbf{v}$. With only a magnetic force, the work-energy theorem gives $\mathrm{d}K/\mathrm{d}t = P = 0$. So the kinetic energy $K = \tfrac12 mv^2$ stays constant, and so does the speed. The field changes the direction of the motion, never the speed.
:::

This holds for any magnetic field, uniform or not, and for any path. A magnetic field cannot speed up a charge or slow it down. To give a charge energy you need an electric field. The accelerators of @sec:mag-motion use a magnetic field to bend the path and an electric field to raise the speed.

## The Lorentz force

When a charge moves through an electric field and a magnetic field at the same place, the two forces add.

::: law law:mag-lorentz (The Lorentz force) {lean="none: an empirical law; the evidence is the motion of charged beams in electric and magnetic fields, as in the rest of this chapter"}
A charge $q$ with the velocity $\mathbf{v}$, at a point where the fields are $\mathbf{E}$ and $\mathbf{B}$, feels the **Lorentz force**
$$ \mathbf{F} = q\,(\mathbf{E} + \mathbf{v}\times\mathbf{B}) . $$ {#eq:mag-lorentz}
:::

[Hendrik Lorentz]{.idx key="Lorentz, Hendrik"} wrote the force in this form in 1895. Some books give the name only to the magnetic part. Together with the laws that give $\mathbf{E}$ and $\mathbf{B}$ from charges and currents, which the rest of this volume builds, @eq:mag-lorentz is the whole of classical electromagnetism. Only the electric part of the force does work on the charge.

::: check chk:mag-field
1. A proton moves north in a field that points straight up. Which way is the magnetic force on it? Which way is the force on an electron with the same velocity?
2. An electron moves through a region with no change in its velocity. Can you say that $\mathbf{B} = 0$ there? Can you say that $\mathbf{E} = 0$?
3. A charge moves in a magnetic field. Which of these can the field change: its speed, its direction, its kinetic energy, its momentum?
4. Show that $\qty{1}{N/(A m)}$ is the same unit as $\qty{1}{kg/(A s^2)}$.
:::
