---
title: Misconceptions
---

The field of the Earth is the first field most people meet, and a bar magnet is the picture they keep of it. Several habits come from that picture, and a few more from formulas copied between books. Six common ones are below. Each comes with the section or the lab that answers it.

::: misconception mis:lgd-compass-pole (A compass points to the North Pole)
A compass needle turns along the horizontal part $H$ of the field at its own place. That direction is set by all the degrees of @eq:lgd-igrf, not by one pole. In Hanoi the model puts the declination at \qty{-1.73}{°}, so the needle points a little west of true north (@sec:lgd-compass-lab). The geomagnetic pole of the best dipole lies at \qty{80.79}{°} N, and the dip pole, where the needle stands upright, near \qty{85.7}{°} N, \qty{13}{°} away (@sec:lgd-earth). The needle points at neither. The pole that pulls its north end is also, as a magnet, a south pole.
:::

::: misconception mis:lgd-dipole-earth (The field of the Earth is the field of a bar magnet)
The dipole carries \qty{92.9}{\%} of the mean square field at the ground, but the rest is not small at a given place (@sec:lgd-earth). Over the sphere the dipole misses the whole model by \qty{8.4}{\mu T} as a root mean square. In Hanoi it gives \qty{31.5}{\mu T} where the model gives \qty{45.8}{\mu T}. A phone that reads to a microtesla sees the difference at once (@sec:lgd-compass-lab).
:::

::: misconception mis:lgd-series-everywhere (A multipole series holds at every point)
The series in powers of $1/r$ converges only outside the sphere through the farthest source. For a charge on the axis at $z = d$, it diverges for $r < d$, though the potential there is finite (@sec:lgd-multipoles). Inside, the powers $r^\ell$ take over. So the 195 coefficients of IGRF describe the field of the core above the ground. Carried down below the top of the core, the series no longer means anything.
:::

::: misconception mis:lgd-high-small (A term of higher degree is always smaller)
Distance ranks the terms, not the degree. At the ground the power of degree 13 is about 14 million times below that of the dipole. At the top of the core, the degrees from 2 to 13 all lie within a factor of 4 of each other (@sec:lgd-earth). A cloud of charges shows the same thing closer in. For a charge on the axis at $z = d$, the terms of the series in $1/r$ all have one size at $r = d$. Closer in, its high terms are the largest (@sec:lgd-multipoles).
:::

::: misconception mis:lgd-one-normalization (A spherical harmonic means the same function in every book)
The patterns are the same, but each field scales them its own way (@sec:lgd-harmonics). Geomagnetism uses the Schmidt functions, and $S_1^0 = \cos\theta$. Quantum mechanics uses $Y_1^0 = 0.489\cos\theta$, with a sign $(-1)^m$ besides. A coefficient taken from one table into a formula of the other is wrong by such a factor. Before using a table, check which functions it uses.
:::

::: misconception mis:lgd-fixed-plane (A satellite orbit keeps its plane fixed in space)
Round a perfect sphere it would. The bulge of the Earth pulls a tilted orbit toward the equator, and the plane precesses round the axis of spin (@sec:lgd-earth). The space station, at \qty{51.64}{°}, sees its plane turn west by about \qty{5}{°} a day. Only a polar orbit keeps its plane. Weather satellites use the turn: at \qty{98.60}{°} and \qty{800}{km} up, the plane follows the Sun round the year.
:::
