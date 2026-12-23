---
title: Notes
---

## History

::: note {for=history}
John von Neumann and G. I. Taylor found the flow behind a strong blast front in 1941, and Leonid Sedov found it in 1946, each without the others [@kamm2007]. Taylor's two papers on the blast wave and on the Trinity test appeared only in 1950 [@taylor1950a; @taylor1950b]. Sedov's solution has a closed form. Kamm and Timmes describe how to compute it fast and without numerical trouble [@kamm2007].
:::

::: note {for=history}
The yield of the Trinity test was measured again 75 years later. Selby and colleagues measured the products of fission in trinitite, the glass that the fireball made from the sand of the desert. They found 24.8 kt with an uncertainty of 2 kt, higher than the value of 21 kt that the Department of Energy gave before [@selby2021].
:::

::: note {for=history}
Richard Lucas, a chemist in Germany, published the law of the rising column in 1918 [@lucas1918]. Edward Washburn found it again in 1921 in the United States [@washburn1921]. The law carries both names. Its form for paper and soil came later, from measurements.
:::

::: note {for=history}
Laurence Tanner measured drops of silicone oil on glass in 1979 and found the exponent 1/10 [@tanner1979]. Pierre-Gilles de Gennes explained the law of the moving edge in a review of 1985 on wetting [@degennes1985]. Gottfried Guderley solved the shock that runs into a point in 1942 [@guderley1942]. His exponent is the standard example of an exponent that the dimensions cannot give.
:::

## Uses today

Codes that compute the flow of a gas are tested on the blast wave, because its exact solution is known. Kamm and Timmes give a standard test with $\gamma = 1.4$ and the density $\qty{1}{g/cm^3}$. An energy of 0.851072 erg puts the front at 1 cm after 1 s [@kamm2007]. That energy is the $\alpha$ of @eq:ssm-alpha. The square root of the time of diffusion is a rule of thumb in many trades. It tells a cook how much longer a thick roast needs, and an engineer how long carbon takes to go a millimetre into hot steel. The law of Lucas and Washburn gives the time that a test strip or a paper for chromatography needs to wet. The inward shock of Guderley is a model for the shock that compresses a pellet of fuel in a laser fusion test.

## Where it goes

Chapter 11 uses the scales of a problem to make estimates, and Chapter 12 checks answers by their limits, as @sec:ssm-limits did for the window. B1 solves the diffusion of heat with walls, where a scale comes in. In Math 3.0, math3:N2 gives partial derivatives, math3:N1 the Gaussian and its integral, and math3:N4 changes of variables in differential equations.

## Other books

Barenblatt [@barenblatt2003] treats self-similar solutions, the blast wave and the cases where the dimensions do not fix the exponent, for students of applied mathematics. Kamm and Timmes [@kamm2007] give Sedov's solution in full, with the jump conditions at the front. De Gennes [@degennes1985] treats the rise and the spreading of liquids, with the law of the moving edge.
