---
title: Conductors and Gauss's law
---

In 1836 Michael Faraday stood in a large box with metal walls while sparks jumped from its outside. His instruments in the box showed nothing. To explain this we need Gauss's law and one fact about metals: some of their electrons can move freely through the whole body (@sec:chg-conductors). Together they also tell us where the charge of a conductor sits, and what field it makes at its surface. In this section a conductor is always in [electrostatic equilibrium]{.idx}: its charges have stopped moving. In a metal this takes much less than a microsecond.

## The field inside is zero

Suppose that there is a field at a point inside the metal. The field pushes the free electrons at that point, so they move. Thus while there is a field inside, the charges are not at rest. When they come to rest, the field inside the metal is zero at every point:
$$ \mathbf{E} = 0 \quad \text{in the material of a conductor in equilibrium.} $$ {#eq:gau-conductor-zero}
The zero is a sum: the field from outside plus the field of the charges that moved. @fig:gau-conductor-sphere shows this for a metal sphere in a uniform field. Free electrons move against the field to the left side, and they leave the right side positive. They stop when the field of these surface charges cancels the field from outside at every point in the metal. The charges are still in the metal; only their fields cancel (@mis:gau-conductor-empty).

::: figure fig:gau-conductor-sphere {fig=e1-03-conductor-sphere width=1}
A metal sphere of radius $R$ in a uniform field $\mathbf{E}_0$. (a) The field lines, computed from the uniform field and the field of the surface charges. The lines end on the negative charge of the left half and start again on the positive charge of the right half. They meet the surface at right angles. Inside there is no field. (b) The charge per area on the sphere against the angle $\theta$ from the direction of $\mathbf{E}_0$. It is $\sigma = 3\varepsilon_0 E_0\cos\theta$.
:::

## The charge sits on the surface

::: derivation der:gau-conductor-charge (The charge of a conductor is on its surface)
Take a closed surface that lies fully in the material of a conductor, as the dashed surface $S$ of @fig:gau-conductor-surface (a). The field is zero at every point of $S$, so the flux through $S$ is zero. By Gauss's law the charge enclosed by $S$ is zero. This is true for every such surface, also for one as close to the outer surface of the metal as we like. So the material of a conductor carries no net charge, and all the charge of the conductor sits on its surface.
:::

In a metal, the "surface" is a layer about one atom thick. The conductor can still have charges inside, the electrons and the nuclei of its atoms, but in each small volume of the metal they cancel.

## The field at the surface

Immediately outside the surface, the field cannot have a part along the surface. That part would push the surface charges along the surface, and they are at rest. So the field immediately outside a conductor is normal to its surface, as the lines of @fig:gau-conductor-sphere show.

::: derivation der:gau-conductor-surface (The field at the surface of a conductor)
Take a small pillbox across the surface, with one end face of area $A$ in the air immediately outside and the other in the metal, @fig:gau-conductor-surface (b). In the metal the field is zero, so the face there has no flux. The side has none either, because it is short, and the field outside is along it. Only the outer face has a flux, $EA$, where $E$ is the normal part of the field. The pillbox encloses the charge $\sigma A$, so $EA = \sigma A/\varepsilon_0$:
$$ E = \frac{\sigma}{\varepsilon_0} . $$ {#eq:gau-conductor-surface}
The field points out of the surface where $\sigma$ is positive, and into it where $\sigma$ is negative.
:::

::: lean der:gau-conductor-surface
Lean checks the last step of this derivation for $\varepsilon_0 \ne 0$ and $A \ne 0$: from $EA = \sigma A/\varepsilon_0$ it shows @eq:gau-conductor-surface. The flux $EA$ through the pillbox is an assumption in Lean.
:::

Compare this with the field $\sigma/(2\varepsilon_0)$ of a charged plane, @eq:gau-plane. For the same charge per area, the field at a conductor is twice as large. A plane sends half of its flux to each side. A conductor has no field inside, so all the flux goes out. The other charges of the conductor add to the field of the near patch outside, and cancel it inside. We used this rule for the ground in @est:gau-earth-charge. @fig:gau-patch-rest splits the field at the surface into these two parts.

::: figure fig:gau-patch-rest {fig=e1-03-patch-rest width=1}
Why the field at a conductor is $\sigma/\varepsilon_0$. (a) A charged plane gives $\sigma/(2\varepsilon_0)$ on each side, pointing away from it. (b) Just above and just below the surface of a conductor, the near patch acts as a plane. The rest of the charges give $\sigma/(2\varepsilon_0)$ outward on both sides of the patch. The sum is $\sigma/\varepsilon_0$ outside and zero in the metal.
:::

The rule is local: the field at a point of the surface is fixed by the charge per area at that point. But it does not tell us how the charge spreads over the surface. That depends on the shape of the conductor, and it needs the full problem. @fig:gau-conductor-surface (a) shows the answer for a long bar with an oval cross section, from a program that finds the charges that make the field in the metal zero. The charge crowds at the sharp ends, where the surface curves most. There it is 2.3 times as dense as on the flat sides, and by @eq:gau-conductor-surface the field is 2.3 times as strong. This is why sparks jump from sharp points of metal, as Chapter 5 explains.

::: figure fig:gau-conductor-surface {fig=e1-03-conductor-surface width=1}
(a) The cut through a long charged metal bar. Each plus sign stands for the same charge, and one field line starts at each. The charge comes from a computer solution that makes the field in the metal zero. It crowds at the sharp ends, where it is 2.3 times as dense as on the flat sides. The dashed curve $S$ is a Gaussian surface in the metal. (b) A pillbox across the surface gives $E = \sigma/\varepsilon_0$.
:::

::: example ex:gau-sphere-in-field (The charge on a metal ball in a field)
A metal ball of radius $R = \qty{0.10}{m}$ with no net charge is in a uniform field $E_0 = \qty{1.0e4}{N/C}$. The field immediately outside, computed in @fig:gau-conductor-sphere, is normal to the surface and has the size $3E_0\cos\theta$. Find the largest charge per area on the ball, and the total charge on the half of the ball where the charge is positive.

*Estimate.* The field at the surface is a few times $10^4$ in N/C, so $\sigma = \varepsilon_0 E$ is about $10^{-11} \times 3 \times 10^4 = 3 \times 10^{-7}$ in C/m². Half the ball has an area of $2\pi R^2 = \qty{0.06}{m^2}$, so its charge is at most $2 \times 10^{-8}$ in C.

*Solution.* By @eq:gau-conductor-surface the charge per area is $\varepsilon_0$ times $3E_0\cos\theta$. It is largest where the field from outside leaves the ball, where $\cos\theta$ is 1:
$$ \sigma_\text{max} = 3\varepsilon_0 E_0 = \qty{2.66e-7}{C/m^2} . $$
For the total, add rings. The ring between $\theta$ and $\theta + \mathrm{d}\theta$ has the area $2\pi R^2\sin\theta\,\mathrm{d}\theta$, and the integral of $\cos\theta\sin\theta$ from 0 to $\pi/2$ is $1/2$. So
$$ Q_+ = 3\pi\varepsilon_0 E_0 R^2 = \qty{8.34e-9}{C} . $$
The other half carries $-Q_+$, and the net charge is zero.

*Check.* $Q_+$ is $\sigma_\text{max}$ times $\pi R^2$, the area of the shadow of the ball in the field. This is correct: $\cos\theta\,\mathrm{d}A$ is the shadow of the patch $\mathrm{d}A$. The answer is below the estimate, because $\cos\theta$ is less than 1 on most of the half.
:::

Air conducts when the field in it is larger than about $\qty{3e6}{N/C}$. Where $\cos\theta = \pm 1$, the field at the surface is $3E_0$, so the ball causes sparks in a field from outside of $\qty{1e6}{N/C}$, three times weaker than the field that air can hold with no ball.

## A cavity in a conductor

Now make a [hole]{.idx key="conductor!cavity in"} in the metal, with no charge in it. Take a Gaussian surface in the metal round the hole. The field on it is zero, so the wall of the hole carries no net charge. Gauss's law permits positive charge on one part of the wall and an equal negative charge on another part, with field lines across the hole from one to the other. But this cannot occur. The potential of Chapter 4 falls along a field line (@sec:pot-equipotentials), and the whole conductor has one potential, because the field in the metal is zero. So a field line cannot start and end on the same conductor. @fig:gau-empty-cavity shows such a line, with a path back through the metal. So in an empty hole in a conductor the field is zero, whatever charges are outside. Cavendish and then Williams, Faller and Hill used this result to test the law (@xp:gau-williams).

::: figure fig:gau-empty-cavity {fig=e1-03-empty-cavity width=1}
An empty hole in a conductor. (a) The field on the Gaussian surface $S$ in the metal is zero, so the wall of the hole has no net charge. Gauss's law still permits positive charge on one part of the wall and negative charge on another. (b) A field line across the hole from the positive to the negative charge, and a path back through the metal. The potential falls along the line and stays the same along the path, so the round trip cannot come back to the same potential. No such line exists.
:::

Now put a charge $q$ in the hole, @fig:gau-cavity. A Gaussian surface in the metal round the hole has zero flux, so it encloses zero charge: the wall of the hole carries $-q$. If the conductor has no net charge, its outer surface carries $+q$. The charge on the wall crowds on the side near $q$, and it changes when $q$ moves. The charge on the outer surface does not. The charge $q$ and the charge of the wall together give zero field everywhere in the metal and outside it. So the charge on the outer surface spreads as it would with no hole. If no other charges are near, it spreads evenly round a round conductor. Outside, the field is that of $+q$ spread over the outer surface, the same for every place of $q$ in the hole.

::: figure fig:gau-cavity {fig=e1-03-cavity width=0.8}
The cut through a long metal rod with a hole off its axis, and a long charged wire $q$ in the hole. The rod has no net charge. In the hole, 16 field lines run from the wire to the wall, where the negative charge crowds on the near side. The metal has no field. Outside, the positive charge spreads evenly round the rod, and 16 lines leave it as from a wire on the axis of the rod. The field in the hole is computed exactly with an image charge, a method of Chapter 5.
:::

## The Faraday cage

So a closed metal box is a [shield]{.idx key="shielding"}. The charges outside the box move charges on its outer surface, and these cancel the field of the outside charges in the metal and in the space inside. The box that [Faraday]{.idx key="Faraday, Michael"} built in 1836 was a cube with sides of 12 feet, about \qty{3.7}{m}, covered with copper wire and foil. He stood inside it with electroscopes. Large sparks jumped from its outer surface, and he found no sign of them inside. A closed metal box is now called a **Faraday cage**. The metal body of a car is one: when lightning hits a car, the current goes round the people inside, through the metal body to the ground.

A cage need not be solid metal. A box of wires has holes, and some field goes in through the holes. @fig:gau-faraday-cage shows a cage of long parallel wires in a field across them, computed with the charge on each wire that makes all the wires one conductor. With 12 wires of radius $0.02$ times the radius of the cage, the field at the centre is $0.19$ of the field outside. More wires and thicker wires shield better. [Chapman]{.idx key="Chapman, S. J."}, [Hewett]{.idx key="Hewett, D. P."} and [Trefethen]{.idx key="Trefethen, L. N."} studied such cages in detail [@chapman2015]. They showed that the shielding of a cage of wires improves with the number of wires much more slowly than some books say.

::: figure fig:gau-faraday-cage {fig=e1-03-faraday-cage width=1}
A cage of long parallel wires seen end on, in a uniform field $\mathbf{E}_0$ across them. The wires are joined and have no net charge; a computer finds the charge of each wire. (a) The field lines for 12 wires. Most lines end on the wires of the left half, and new lines start on the wires of the right half. A few pass through the cage. (b) The field at the centre, as a fraction of $E_0$, against the number $n$ of wires, for wires of radius $r_w$ equal to 0.005 and 0.02 times the radius of the cage. The dot is the cage of (a).
:::

The field of a radio wave changes direction millions or billions of times each second, but a metal box stops it too, if its holes are much smaller than the wavelength. Look at the door of a microwave oven: it has a metal mesh with holes of a few millimetres. Inside, the waves have a wavelength of \qty{12}{cm}, so the mesh keeps them in, and you can see through it.

## The ice pail

In 1843 Faraday lowered a charged metal ball on a silk thread into a metal [ice pail]{.idx key="ice-pail experiment"}. The pail stood on an insulator and had a wire to an electroscope [@faraday1843]. As the ball went in, the leaves of the electroscope opened. When the ball was well inside, the leaves stayed at the same angle wherever the ball hung, and they stayed there when the ball touched the bottom. Then the ball came out with no charge.

Gauss's law explains all of this. Take a Gaussian surface in the metal of the walls and the bottom, and close it across the mouth of the pail, @fig:gau-ice-pail (a). When the ball is well inside, the field at the mouth is small, so the flux through $S$ is nearly zero. Then $S$ encloses nearly zero charge: the inner wall carries $-q$. The pail has no net charge, so its outer wall carries $+q$, and the electroscope reads $q$. The reading does not depend on the place of the ball. When the ball touches the bottom, its charge $q$ and the charge $-q$ of the inner wall cancel. The outer charge stays, and so does the reading.

::: figure fig:gau-ice-pail {fig=e1-03-ice-pail width=1}
Faraday's ice pail. (a) A charged ball $q$ in a metal pail on an insulator, with a wire to an electroscope. The inner wall carries $-q$ and the outer wall $+q$. The dashed Gaussian surface $S$ runs in the metal and closes across the mouth. (b) The charge on the outside of a pail of radius $a$ and height $3a$, as a fraction of $q$, against the depth $d$ of the ball below the rim. It is computed with the charges on the pail that make it one conductor. At the rim the fraction is 0.84; one radius below the rim it is 0.98, and lower down it is 1.
:::

How far in is "well inside"? @fig:gau-ice-pail (b) gives the answer for a pail that is three times as high as its radius. At the rim, only 84 percent of $q$ shows on the outside, because some field lines from the ball go out through the mouth. One radius below the rim the fraction is 98 percent, and lower down it is 1. The pail thus measures the charge of a body without touching it, and without a model of the shape of the body. Instruments that measure the charge of a beam of particles today, called [Faraday cups]{.idx key="Faraday cup"}, use the same idea. @sec:gau-ice-pail-lab makes a pail from a tin.

::: check chk:gau-conductors
1. A metal ball carries the charge $Q$. Where is the charge? What is the field at its centre?
2. Immediately outside a conductor, the field is \qty{500}{N/C} and points into the surface. What is the charge per area there?
3. A neutral metal box contains a charge of \qty{+2}{nC}, which hangs on a thread and does not touch the walls. How much charge is on the inner surface of the box, and how much on the outer surface?
4. Why does a cage of wires shield less well than a closed metal box?
:::
