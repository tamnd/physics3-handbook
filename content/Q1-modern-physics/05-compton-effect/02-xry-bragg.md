---
title: "Bragg's law"
---

A grating for visible light has lines about a micrometre apart, close to the wavelength of the light. X-rays have wavelengths thousands of times shorter, and no one can rule lines that close. A crystal does not need to be ruled: its atoms sit in rows and planes a few tenths of a nanometre apart. This section shows how the planes of a crystal reflect X-rays only at some angles, and how the Braggs turned the reflection into a spectrometer for X-rays.

## Laue's spots

In 1912 Max Laue at Munich asked whether the atoms of a crystal could act as a grating for X-rays, if X-rays are waves with a wavelength near the spacing of the atoms. Walter Friedrich and Paul Knipping sent a narrow beam of X-rays through a crystal of copper sulfate and then of zinc blende, with a photographic plate behind it [@friedrich1913]. Besides the spot of the direct beam, the plate showed a pattern of smaller spots, @fig:xry-laue. A crystal of zinc blende with its cube axis along the beam gave a pattern with the fourfold symmetry of the cube. Laue explained the spots as the interference of the waves that the atoms scatter. The spots showed two things at once: X-rays are waves, and the atoms of a crystal sit on a regular lattice.

::: figure fig:xry-laue {fig=q1-05-laue width=1 alt="A scheme in a horizontal line. On the left a box labelled X-ray tube sends a beam to the right through two small holes in two blocks labelled lead. The beam passes through a small block labelled crystal and goes on to a flat plate on the right, labelled photographic plate. Several thin lines leave the crystal at small angles to the beam and end on the plate. On the right of the scheme, a front view of the plate shows a large central dot labelled direct beam and smaller dots around it in a pattern with fourfold symmetry."}
The arrangement of Friedrich, Knipping and Laue (1912), a scheme not to scale. A narrow beam goes through the crystal. Besides the direct beam, the plate records spots in the directions where the waves scattered by the atoms add. The front view on the right shows the kind of pattern that a cubic crystal gives with its cube axis along the beam.
:::

The pattern of Laue is hard to read, because a crystal has many lattice directions and the tube sends a continuum of wavelengths. William Lawrence Bragg, a student at Cambridge, found a simpler picture in the same year: each spot is a reflection of the beam from one family of planes of atoms in the crystal.

## Reflection from planes

Think of the crystal as a stack of parallel planes of atoms, a distance $d$ apart, @fig:xry-bragg-planes. A parallel beam of X-rays with the wavelength $\lambda$ falls on the planes at the glancing angle $\theta$, the angle between the ray and the plane. Each atom scatters a small part of the wave in all directions. In the direction of the mirror reflection, the waves from all the atoms of one plane arrive in phase, because the paths of the incident and the reflected ray have the same total length for every atom of the plane. One plane acts as a weak mirror.

The mirror reflections from different planes do not have the same path. A ray that reflects from the second plane goes farther than a ray that reflects from the first plane. In @fig:xry-bragg-planes the extra path is the two short segments on either side of the lower atom, each of length $d\sin\theta$, so the path difference is $2d\sin\theta$. The waves from all the planes add when this is a whole number of wavelengths.

::: figure fig:xry-bragg-planes {fig=q1-05-bragg-planes width=1 interactive=bragg-planes alt="Three horizontal rows of dots, one above the other, labelled planes of atoms; the distance between two rows is marked d. Two parallel rays come down from the upper left at the angle theta to the rows. The first reflects from a dot of the top row, the second from the dot below it in the second row, and both go up to the upper right at the same angle theta. Two dashed lines from the top dot meet the second ray at right angles before and after the reflection, and the two short segments of the second ray between the dashed lines and the lower dot are each labelled d sin theta."}
Two rays reflected from neighbouring planes of a crystal. The lower ray goes the extra path $2d\sin\theta$, the two marked segments. The waves from all the planes add in phase when this path is a whole number of wavelengths.
:::

::: theorem thm:xry-bragg (Bragg's condition) {lean="none: the geometry of the path difference is a target of the Lean list of Q1 that is not written yet"}
Let a parallel beam of X-rays of one wavelength $\lambda$ fall on a family of parallel planes of atoms, equally spaced at the distance $d$, at the glancing angle $\theta$ measured from the planes. Then the mirror reflections from all the planes are in phase if and only if
$$
2d\sin\theta = n\lambda, \qquad n = 1, 2, 3, \ldots
$$ {#eq:xry-bragg}
The reflected beam leaves at the same glancing angle on the other side, so it is turned through the angle $2\theta$ from the direction of the incident beam. A reflection of order $n$ exists only if $n\lambda \leq 2d$.
:::

The proof is the geometry of @fig:xry-bragg-planes: the dashed lines are wave fronts, and the extra path of the lower ray is two sides of right triangles with the hypotenuse $d$ and the angle $\theta$, so $2d\sin\theta$. Waves add in phase when their paths differ by a whole number of wavelengths. The order $n$ is a whole number because a path difference of $n\lambda$ gives the same phase for every whole $n$, and $\sin\theta \leq 1$ gives the bound $n\lambda \leq 2d$. This is **Bragg's law**.

The law has its conditions. The planes must be flat, parallel and equally spaced over many planes, which a good crystal gives. The beam must be parallel and, for a single angle, of one wavelength; a continuum is reflected at each angle with the wavelengths that obey the law there. The angle $\theta$ is measured from the planes, not from the normal as in optics, @fig:xry-bragg-angle. The law gives the angles of the reflections but not their strength, which depends on the kinds of atoms in the planes.

::: figure fig:xry-bragg-angle {fig=q1-05-bragg-angle width=0.8 alt="A horizontal line labelled plane, with a dashed vertical line labelled normal above it. A ray comes down from the upper left to the point where the normal meets the plane, and a reflected ray goes up to the upper right. The angle between the incoming ray and the plane is labelled theta, and the angle between the reflected ray and the plane is labelled theta. A dotted line continues the incoming ray straight on below the plane, and the angle between this dotted line and the reflected ray is labelled 2 theta. The angle between the incoming ray and the normal is labelled 90 degrees minus theta."}
The angles of a Bragg reflection. The glancing angle $\theta$ is measured from the plane, and the reflected beam is turned through $2\theta$ from the direction of the incident beam. The angle from the normal, used for mirrors in optics, is $90° - \theta$.
:::

Why is the reflection sharp? With two planes, the reflected intensity would change slowly with the angle, as with two slits. A crystal has thousands of planes in the path of the beam. As with a grating of many lines (@eq:cri-grating), the waves of many planes add only when the condition holds almost exactly. A small change of the angle makes the waves of planes far apart in the stack differ by half a wavelength, and they cancel in pairs. So the crystal reflects at the angles of @eq:xry-bragg and almost nowhere else. A mirror reflects visible light at every angle; a crystal reflects one X-ray wavelength at a few angles only.

The bound $n\lambda \leq 2d$ explains why visible light has no Bragg reflections. With $d = \qty{0.28}{nm}$ and $\lambda = \qty{500}{nm}$, the first order would need $\sin\theta = 900$. A crystal is a grating for X-rays and for nothing longer than $2d$.

## The spacing of rock salt

To measure a wavelength with @eq:xry-bragg, you need $d$. Rock salt, NaCl, gives it from its density. The ions of sodium and chlorine alternate on a cubic lattice, @fig:xry-nacl. The cube with the side $a$ in the figure contains four ions of each kind, four formula units NaCl, and the planes parallel to a face of the cube are the distance $d = a/2$ apart. W. L. Bragg found this structure in 1913 from the reflections of rock salt and of potassium chloride [@bragg1913a].

::: figure fig:xry-nacl {fig=q1-05-nacl width=0.6 alt="A drawing of a cube with three by three by three balls at the corners, the middles of the edges, the centres of the faces and the centre. Large balls and small balls alternate along each edge, labelled Cl minus and Na plus. The edge of the cube is labelled a. Three horizontal layers of balls are visible, and the vertical distance between two neighbouring layers is labelled d equal to a over 2."}
The cubic cell of rock salt. Ions of sodium (small) and chlorine (large) alternate along every edge. The cell with the side $a$ holds four formula units NaCl. The planes parallel to a face are $d = a/2$ apart.
:::

::: example ex:xry-nacl (The spacing of rock salt from its density)
Rock salt has the density $\rho = \qty{2.165}{g/cm^3}$ and the molar mass $M = \qty{58.44}{g/mol}$. Find $a$ and the spacing $d$ of the planes parallel to a face.

The cell holds four formula units, so its mass is $4M/N_\mathrm{A} = 4 \times \qty{58.44}{g/mol} / \qty{6.02214e23}{mol^{-1}} = \qty{3.8817e-22}{g}$. Its volume is the mass over the density, $a^3 = \qty{3.8817e-22}{g} / \qty{2.165}{g/cm^3} = \qty{1.7929e-22}{cm^3}$. The cube root is $a = \qty{5.6388e-8}{cm} = \qty{0.56388}{nm}$, and $d = a/2 = \qty{0.28194}{nm}$.

The answer needs the Avogadro constant, or the mass of an atom. The Braggs took the mass of a hydrogen atom as $\qty{1.64e-24}{g}$ [@bragg1913], 2.0 percent below the value of today. Since $a$ goes as the cube root of the mass, this error made their spacings 0.67 percent too small. The X-ray wavelengths of that time were only as good as the mass of the atom.
:::

::: example ex:xry-mo-angle (Molybdenum K-alpha on rock salt)
The K-alpha line of molybdenum, $\lambda = \qty{71.07}{pm}$, falls on the cube face of rock salt, $d = \qty{281.94}{pm}$. Find the glancing angle of the first and second orders, and the highest order.

In the first order, $\sin\theta = \lambda/(2d) = 71.07/563.88 = 0.12604$, so $\theta = \qty{7.241}{°}$, and the beam is turned through $2\theta = \qty{14.48}{°}$. In the second order, $\sin\theta = 0.25208$ and $\theta = \qty{14.60}{°}$. The highest order has $n \leq 2d/\lambda = 7.93$, so $n = 7$.

The two lines K-alpha 1 at $\qty{70.93}{pm}$ and K-alpha 2 at $\qty{71.36}{pm}$ have first-order angles $\qty{7.227}{°}$ and $\qty{7.271}{°}$, only $\qty{0.044}{°}$ apart. In the third order they are at $\qty{22.17}{°}$ and $\qty{22.31}{°}$, three times as far apart. A higher order separates close lines better, as with a grating.
:::

## The spectrometer of the Braggs

In 1913 William Henry Bragg at Leeds and his son built a spectrometer for X-rays, @fig:xry-spectrometer [@bragg1913]. A slit in a block of lead let out a narrow pencil of X-rays from the tube. A crystal on a turning table reflected it, and an ionization chamber on an arm that turned about the same axis caught the reflected rays. The X-rays ionized the gas in the chamber, and the current through the gas measured their intensity. When the crystal turns through $\theta$ from the beam, the chamber must turn through $2\theta$ to catch the reflection.

::: figure fig:xry-spectrometer {fig=q1-05-spectrometer width=1 alt="A view from above. On the left a box labelled X-ray tube sends a narrow beam to the right through a slit in a block labelled lead. At the centre a small rectangle labelled crystal stands on a circle labelled table, turned at the angle theta to the beam. The reflected beam goes to the upper right, through a second slit, into a long tube labelled ionization chamber on an arm that turns about the centre. The angle between the straight-on direction of the beam, drawn dotted, and the arm is labelled 2 theta. A scale of degrees runs along part of a large circle around the centre."}
The X-ray spectrometer of the Braggs (1913), a view from above, a scheme not to scale. The crystal turns through $\theta$, and the ionization chamber on its arm turns through $2\theta$. The current in the chamber measures the intensity of the reflected rays.
:::

The ionization chamber gave a number for the intensity at each setting, where the photographic plate of Laue gave only spots. The Braggs turned the crystal step by step and read the current, and so they recorded the spectrum of the tube, the intensity against the angle.

::: experiment xp:xry-bragg1913 (The rays of a platinum target in three orders, 1913)
The Braggs reflected the rays of a tube with a platinum target from the cube face of a crystal of rock salt [@bragg1913]. The current had three sharp peaks, which they called A, B and C, at the chamber settings $2\theta = \qty{27.3}{°}$, $\qty{23.1}{°}$ and $\qty{19.9}{°}$. A screen of aluminium absorbed the rays of a peak in the same way before and after the crystal, and the peaks did not depend on the kind of crystal, so the rays came from the tube, not from the crystal. They searched at larger angles and found the peaks again. The peak B appeared at

| Order $n$ | 1 | 2 | 3 |
| --- | --- | --- | --- |
| Chamber setting $2\theta$ | $\qty{23.1}{°}$ | $\qty{47.3}{°}$ | $\qty{73.3}{°}$ |
| $\sin\theta$ | 0.200 | 0.401 | 0.597 |

The sines are in the ratio 1 : 2 : 3, as @eq:xry-bragg says for one wavelength in three orders.
:::

The three sines give a test of @eq:xry-bragg and a value of the wavelength. A line through the origin fitted to $\sin\theta$ against $n$ has the slope $\lambda/(2d) = 0.1995$, @fig:xry-bragg-orders, and the three points lie within 0.002 of it. With the spacing of @ex:xry-nacl, the wavelength of B is $\lambda = 2d \times 0.1995 = \qty{112.5}{pm}$.

::: figure fig:xry-bragg-orders {fig=q1-05-bragg-orders width=0.8 alt="A plot of the sine of the glancing angle, from 0 to 0.7, against the order n from 0 to 3.5. Three dots at n equal to 1, 2 and 3, at 0.200, 0.401 and 0.597, lie on a straight line from the origin labelled slope 0.1995."}
The peak B of the Braggs (1913) in three orders: the sine of the glancing angle against the order. The line through the origin is the least-squares fit, with the slope $\lambda/(2d)$.
:::

The Braggs did not yet know the structure of rock salt when they wrote this paper. They took two guesses at the arrangement of the atoms and got $\lambda = \qty{0.178}{nm}$ or $\qty{0.089}{nm}$ for the peak B, a factor of two apart. Against the $\qty{112.5}{pm}$ of today, the first is 58 percent too long and the second 21 percent too short. The structure of @fig:xry-nacl, found later in 1913, gave the right spacing [@bragg1913a]. A wavelength from a crystal is only as good as the spacing of its planes.

The peaks are the L lines of platinum. With the modern $d$, the peak A gives $\lambda = 2d\sin(\qty{13.65}{°}) = \qty{133.1}{pm}$. The line L-alpha 1 of platinum in the NIST database is at $\qty{9442.39}{eV}$, which is $\qty{131.31}{pm}$, and it would put the chamber at $2\theta = \qty{26.93}{°}$ [@deslattes2003]. The peak of the Braggs was $\qty{0.37}{°}$ farther, about the width of their pencil of rays, which their slit made a third of a degree. The peaks B and C are the lines L-beta and L-gamma of platinum.

::: check chk:xry-bragg
1. A crystal has planes $\qty{0.200}{nm}$ apart. At what glancing angle does it reflect X-rays of $\qty{0.154}{nm}$ in the first order? Through what angle does the reflected beam turn?
2. A student measures the angle of a Bragg reflection from the normal of the planes and puts it in @eq:xry-bragg. Is her wavelength too long or too short?
3. Why does a crystal of rock salt not give Bragg reflections of red light?
:::
