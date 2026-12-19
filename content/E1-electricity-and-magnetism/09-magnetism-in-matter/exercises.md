---
title: Exercises
---

::: exercise exr:mmt-coil-moment {level=1 kind=computation}
A flat coil of 50 turns and radius $\qty{2.0}{cm}$ carries $\qty{0.30}{A}$. Find its moment, and the field on its axis at $\qty{20}{cm}$ from its centre. Compare the field with the field of the Earth, about $\qty{50}{\mu T}$.
:::

::: exercise exr:mmt-nickel {level=1 kind=computation}
Nickel has the density $\qty{8908}{kg/m^3}$, the molar mass $\qty{58.69}{g/mol}$ and the saturation magnetization $\qty{4.85e5}{A/m}$ at room temperature [@kittel2005]. Find the moment of one nickel atom in the metal, in Bohr magnetons. Compare it with the value for iron in @est:mmt-iron-atom.
:::

::: exercise exr:mmt-toroid {level=1 kind=computation}
A ring of iron with the mean radius $\qty{5.0}{cm}$ carries a coil of 300 turns with the current $\qty{0.20}{A}$, @fig:mmt-exr-toroid. Take $\mu_r = 1500$. Find $H$, $B$ and $M$ in the iron. What would $B$ be with no iron?
:::

::: figure fig:mmt-exr-toroid {fig=e1-09-exr-toroid width=0.5}
An iron ring of mean radius $r$ with a coil wound evenly round all of it. The dashed circle is the path for Ampère's law. Only some of the turns are drawn.
:::

::: exercise exr:mmt-salt-cold {level=1 kind=computation}
A paramagnetic salt has $\chi_m = 3.0 \times 10^{-4}$ at $\qty{300}{K}$. Find $\chi_m$ in liquid nitrogen, at $\qty{77}{K}$, if the salt follows Curie's law. Is Curie's law still a good guide at $\qty{2}{K}$ in a field of $\qty{5}{T}$? (See @exr:mmt-two-state.)
:::

::: exercise exr:mmt-which-pole {level=1 kind=context}
A strip of bismuth hangs on a thread between the poles of a strong electromagnet, near one pole. You reverse the current in the coil, so that the poles swap. Does the strip now move the other way? Explain with @eq:mmt-force-linear.
:::

::: exercise exr:mmt-orientation {level=2 kind=derivation}
Moments of size $m$ point in all directions with equal chance. Show that the mean of $\cos^2\theta$, where $\theta$ is the angle to the field, is $1/3$. Use the band of the sphere between $\theta$ and $\theta + \mathrm{d}\theta$ in @fig:mmt-exr-orientation, whose area is a fraction $\tfrac12\sin\theta\,\mathrm{d}\theta$ of the sphere. Then use the result to explain the factor $1/3$ in @eq:mmt-curie: in a weak field each direction has its chance multiplied by $1 + mB\cos\theta/(k_\mathrm{B}T)$.
:::

::: figure fig:mmt-exr-orientation {fig=e1-09-exr-orientation width=0.5}
The directions of a moment as the points of a sphere, with $\mathbf{B}$ along the axis. The tinted band holds the directions between $\theta$ and $\theta + \mathrm{d}\theta$. It is drawn wider than $\mathrm{d}\theta$ would make it.
:::

::: exercise exr:mmt-liquid-oxygen {level=2 kind=computation}
Liquid oxygen has $\chi_m = 3.9 \times 10^{-3}$ and the density $\qty{1141}{kg/m^3}$. A stream of it is poured between the poles of an electromagnet, @fig:mmt-exr-lox. Find the value of $B\,|\mathrm{d}B/\mathrm{d}z|$ at which the magnetic force on the liquid equals its weight. Compare it with the value for water in @ex:mmt-frog, and explain why a magnet of a school laboratory can hold liquid oxygen but not water.
:::

::: figure fig:mmt-exr-lox {fig=e1-09-exr-lox width=0.5}
Liquid oxygen poured between the poles of an electromagnet. Part of the stream stays in the gap, where the field is strong. A sketch, not to scale.
:::

::: exercise exr:mmt-two-state {level=3 kind=computation}
In the two-state model of @der:mmt-curie, take moments of one Bohr magneton. (a) Find $x = mB/(k_\mathrm{B}T)$ and $\tanh x$ at $\qty{5}{T}$ and $\qty{300}{K}$, and at $\qty{5}{T}$ and $\qty{2}{K}$. (b) By how much does Curie's law, which uses $\tanh x \approx x$, overstate the magnetization at $\qty{2}{K}$? (c) @fig:mmt-exr-two-state shows $\tanh x$ and $x$. Explain from the graph why the magnetization of a paramagnet saturates in a strong field at a low temperature.
:::

::: figure fig:mmt-exr-two-state {fig=e1-09-exr-two-state width=0.6}
The mean moment along the field in the two-state model, $\tanh x$, and Curie's law, the dashed line $x$. The dots are at $x = 1.68$.
:::
