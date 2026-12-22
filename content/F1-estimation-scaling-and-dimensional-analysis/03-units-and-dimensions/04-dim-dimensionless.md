---
title: Dimensionless quantities and dimensional constants
---

A **dimensionless quantity** has the dimension $\mathsf{L}^{0}\mathsf{M}^{0}\mathsf{T}^{0}$: its column is all zeros. Its number is the same in every system of units, because no unit is there to change. Such quantities are common, and they are not empty of meaning.

## Ratios, strains and counts

A ratio of two quantities of one kind is dimensionless. The refractive index of glass is a ratio of two speeds, and the efficiency of a motor a ratio of two powers. A strain is the change of a length divided by the length. A rubber band of 10.0 cm that is pulled to 12.5 cm has the strain $(12.5 - 10.0)/10.0 = 0.25$, in centimetres, inches or any other unit. A count, as the number of atoms in a grain of sand, is dimensionless too.

## Angles

An angle in radians is the length of an arc divided by the radius of its circle, $\theta = s/r$ (@fig:dim-radian-strain). A length divided by a length is a pure number, so the radian is a name for 1 [@bipm2019]. An arc of 3.0 cm on a circle of radius 2.0 cm makes the angle 1.5 rad. The solid angle in steradians is an area on a sphere divided by the square of the radius, and the whole sphere is $4\pi$ sr. The name rad or sr is kept as a reminder of what the number measures.

::: figure fig:dim-radian-strain {fig=f1-03-radian-strain width=1}
Two dimensionless quantities. (a) The angle of one radian: the arc $s$ has the same length as the radius $r$. (b) The strain of a rubber band pulled from 10.0 cm to 12.5 cm, the stretch divided by the first length.
:::

The degree is a pure number too, $1° = \pi/180$, but it is not the natural unit of calculus. The rule $\mathrm{d}(\sin\theta)/\mathrm{d}\theta = \cos\theta$ holds only for $\theta$ in radians. Near zero, $\sin\theta \approx \theta$ only for $\theta$ in radians: the sine of 1° is $0.01745$, which is 1° written in radians, and not 1. Physics writes angles in radians whenever it takes a derivative or a series.

## Constants with a dimension

Some constants have a dimension. The speed of light $c$ is a length per time, and the constant of gravitation $G$ has the dimension $\mathsf{M}^{-1}\mathsf{L}^{3}\mathsf{T}^{-2}$ (@ex:dim-gravitation). The number of such a constant depends on the units: $c = \const{c}$, which is about 186 282 miles per second. A dimensionless constant has the same number in all units. Examples are $2\pi$ and the fine-structure constant $\alpha = \const[6]{alpha}$.

A rule fitted to data has constants too, and they carry the units of the data. The rule $d = v + v^{2}/20$ of the opening holds only with $d$ in feet and $v$ in miles per hour. The 1 is 1 ft/mph, and the 20 is 20 mph²/ft. Each is a quantity of physics with a dimension, hidden in a number. @sec:dim-stopping-lab finds what they are.

::: check chk:dim-dimensionless
1. A steel wire of 2.000 m stretches by 1.0 mm. Find its strain.
2. An arc of 5.0 cm lies on a circle of radius 4.0 cm. Find the angle in radians and in degrees.
3. Does the speed of light have the same number in every system of units? Does $\alpha$?
:::
