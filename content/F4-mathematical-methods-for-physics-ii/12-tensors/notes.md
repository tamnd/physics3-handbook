---
title: Notes
---

## History

::: note {for=history}
Euler worked out the turning of a rigid body in his book of 1765 [@euler1765]. He named the moment of inertia, and he showed that every body, however irregular, has three axes at right angles through its centre of mass about which it can spin freely, with the angular momentum along the spin. These are the principal axes of @sec:tns-inertia. Euler wrote the moments about any other axis from the three products and moments in a fixed frame, the nine numbers of the inertia tensor, long before anyone called such a table a tensor.
:::

::: note {for=history}
Cauchy found the stress tensor. In 1822 he told the Academy of Sciences in Paris that the force on a small plane through a loaded body depends on the tilt of the plane through six numbers at the point, and in 1827 he printed the proof with the small tetrahedron, the wedge of @sec:tns-stress [@cauchy1827]. In the same paper he found the three principal directions, on which the force is a pure push or pull. Otto Mohr, an engineer of railways and bridges, drew the normal stress and the shear on all planes through a point as a circle in 1882 [@mohr1882], and designers used his circle for a century before computers.
:::

::: note {for=history}
The word tensor comes from the Latin for stretch, and Woldemar Voigt gave it its present sense in the 1890s, for the tables of numbers that describe crystals under strain. Ricci and his student Levi-Civita built the calculus of such tables, with indices that change by fixed rules when the coordinates change, and set it out in 1900 [@ricci1900]. Einstein learned it from his friend Marcel Grossmann and wrote general relativity in it. In 1916 he agreed to leave out the sign of summation over an index that appears twice in a term [@einstein1916], the convention of @sec:tns-index, and is said to have called it, as a joke, a great discovery in mathematics.
:::

## Where it goes

The rule of @sec:tns-rotations carries over to tensors with more indices, one factor of $\mathsf{R}$ for each. Strain, the stretch of a solid, is a symmetric tensor like stress, and Hooke's law links the two by a tensor of rank 4, which for an isotropic solid has only two numbers. The conductivity of a crystal, the permittivity of a material in which light splits in two, and the quadrupole moment of a charge or of a nucleus are tensors of rank 2. The momentum flux of @sec:tns-rotations, with the pressure and the friction of a fluid added, is the stress of a moving fluid, which enters the equations of flow. In relativity, space and time join, and the energy and momentum of matter and light become one symmetric tensor in four dimensions; Maxwell's stress tensor carries the momentum of the electric and magnetic fields.

## Data

The phone of the opening and of @ex:tns-phone is \qty{147.6}{mm} by \qty{71.6}{mm} by \qty{7.8}{mm} and \qty{171}{g}, the size of a common phone of the 2020s. Its battery, screen and frame do not spread its mass evenly, so its real moments differ from those of a uniform box by a few per cent; time your own phone to see how much. The latitude of Hanoi is $21.0^\circ$ north, the radius of the Earth \qty{6371}{km}, and its angular velocity \qty{7.292e-5}{rad/s}, once in a sidereal day. The density of air, \qty{1.20}{kg/m^3}, is that near sea level at \qty{20}{°C}. Small aircraft have crosswind limits of about \qty{6}{m/s} to \qty{9}{m/s}, given in their manuals. Beech has a density of about \qty{680}{kg/m^3}, though it varies with the wood. A concrete of the strength \qty{30}{MPa} is a common grade for buildings; it breaks at about a tenth of that in a pull. The can of @ex:tns-can is a usual drink can of \qty{330}{ml}; its wall is \qty{0.10}{mm} thick on the side, thicker at the ends, and the pressure of the gas is \qty{200}{kPa} to \qty{400}{kPa} above the air, more when warm. The bolt of @ex:tns-bolt is a bolt of grade 8.8, with a proof stress near \qty{600}{MPa}. Soft copper breaks at about \qty{220}{MPa}, and the pipe of @exr:tns-pipe is a common size of copper pipe for water.

## Other books

Boas [@boas2006, Chapter 10] introduces Cartesian tensors through rotations, with the inertia tensor and the alternating symbol. Riley, Hobson and Bence [@riley2006, Chapter 26] give the rules of index notation, the test for a tensor and the stress and strain tensors. Arfken, Weber and Harris [@arfken2013, Chapter 4] treat tensors in general coordinates as well. Feynman [@feynman1964, Chapter 31] gives a short tour of tensors in physics, from the polarizability of a crystal to the inertia tensor and the stress tensor. Landau and Lifshitz [@landau1976] and Morin [@morin2008] treat the rigid body with the inertia tensor, and Kleppner and Kolenkow [@kleppner2014] treat the angular momentum of a body that turns off its axis. Kundu, Cohen and Dowling [@kundu2016, Chapter 2] use Cartesian tensors for the stress in a fluid. math3:A2 and math3:A1 give the algebra behind the tensors.
